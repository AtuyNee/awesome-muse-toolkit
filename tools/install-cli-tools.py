#!/usr/bin/env python3
"""Install/update Muse's persistent CLI optimization tools.

Binaries and packages live under ~/workspace/tools so they survive VM
replacement. The installer verifies published digests/integrity when available
and records provenance in ~/workspace/tools/manifest.json.
"""

from __future__ import annotations

import argparse
import base64
import fcntl
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path.home() / "workspace" / "tools"
BIN_DIR = ROOT / "bin"
MANIFEST = ROOT / "manifest.json"
LOCK_FILE = ROOT / ".install-cli-tools.lock"
MAX_ARCHIVE_BYTES = 100 * 1024 * 1024
MAX_BINARY_BYTES = 100 * 1024 * 1024

TOOLS = {
    "rg": {
        "repo": "BurntSushi/ripgrep",
        "asset_patterns": [r"^ripgrep-.*-x86_64-unknown-linux-musl\.tar\.gz$"],
        "binary_names": ["rg"],
        "purpose": "Fast recursive text/code search respecting ignore files.",
    },
    "fd": {
        "repo": "sharkdp/fd",
        "asset_patterns": [r"^fd-.*-x86_64-unknown-linux-musl\.tar\.gz$"],
        "binary_names": ["fd"],
        "purpose": "Fast file/directory discovery respecting ignore files.",
    },
    "ast-grep": {
        "repo": "ast-grep/ast-grep",
        # The musl build is dynamically linked against musl and does not run
        # on this glibc VM; use the official GNU build instead.
        "asset_patterns": [r"^app-x86_64-unknown-linux-gnu\.zip$"],
        "binary_names": ["ast-grep", "sg"],
        "purpose": "Structural code search, linting, and rewriting by AST pattern.",
        "strip": True,
    },
    "tokei": {
        "repo": "XAMPPRocky/tokei",
        # Upstream GitHub releases currently ship no binary assets. Use the
        # conda-forge linux-64 package and extract only bin/tokei.
        "source": "conda-forge",
        "conda_package": "tokei",
        "binary_names": ["tokei"],
        "purpose": "Fast code statistics by language, including JSON output.",
    },
    "hyperfine": {
        "repo": "sharkdp/hyperfine",
        "asset_patterns": [r"^hyperfine-.*-x86_64-unknown-linux-musl\.tar\.gz$"],
        "binary_names": ["hyperfine"],
        "purpose": "Repeatable command benchmarking with warmup and statistics.",
    },
    "lightpanda": {
        "repo": "lightpanda-io/browser",
        "asset_patterns": [r"^lightpanda-x86_64-linux$"],
        "binary_names": ["lightpanda"],
        "raw_binary": True,
        "version_args": ["version"],
        "version_env": {
            "LIGHTPANDA_DISABLE_TELEMETRY": "true",
            "LIGHTPANDA_DISABLE_CORE_DUMP": "1",
        },
        "purpose": "Fast headless browser for public JS pages, Markdown/structured extraction, CDP and MCP.",
    },
    "yt-dlp": {
        "repo": "yt-dlp/yt-dlp",
        "asset_patterns": [r"^yt-dlp$"],
        "binary_names": ["yt-dlp"],
        "raw_binary": True,
        "purpose": "Public video metadata, search, and subtitle extraction for YouTube/Bilibili and similar sites.",
    },
    "context-mode": {
        "repo": "mksglu/context-mode",
        "source": "npm-package",
        "npm_package": "context-mode",
        "install_dir": "context-mode/package",
        "entrypoint": "cli.mjs",
        "purpose": "Local MCP engine that keeps large tool output in a SQLite FTS5 index and returns only needed parts.",
    },
}


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "Muse-cli-tool-installer",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def download(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Muse-cli-tool-installer"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read(MAX_ARCHIVE_BYTES + 1)
    if len(data) > MAX_ARCHIVE_BYTES:
        raise ValueError(f"archive exceeds {MAX_ARCHIVE_BYTES} bytes: {url}")
    return data


def select_asset(release: dict, patterns: list[str]) -> dict:
    assets = release.get("assets", [])
    for pattern in patterns:
        regex = re.compile(pattern)
        for asset in assets:
            if regex.match(asset.get("name", "")):
                return asset
    names = ", ".join(asset.get("name", "?") for asset in assets)
    raise ValueError(f"no matching Linux x86_64 asset; available: {names}")


def extract_binary(archive: bytes, asset_name: str, binary_names: list[str]) -> bytes:
    candidates: list[tuple[int, str, bytes]] = []

    if "." not in asset_name:
        if len(archive) > MAX_BINARY_BYTES:
            raise ValueError(f"binary too large: {asset_name}")
        return archive
    if asset_name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(archive)) as zf:
            for info in zf.infolist():
                basename = Path(info.filename).name
                if basename in binary_names and not info.is_dir():
                    if info.file_size > MAX_BINARY_BYTES:
                        raise ValueError(f"binary too large in archive: {info.filename}")
                    candidates.append((binary_names.index(basename), info.filename, zf.read(info)))
    elif asset_name.endswith((".tar.gz", ".tgz")):
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tf:
            for member in tf.getmembers():
                basename = Path(member.name).name
                if basename in binary_names and member.isfile():
                    if member.size > MAX_BINARY_BYTES:
                        raise ValueError(f"binary too large in archive: {member.name}")
                    extracted = tf.extractfile(member)
                    if extracted is None:
                        continue
                    candidates.append((binary_names.index(basename), member.name, extracted.read()))
    elif asset_name.endswith(".conda"):
        # A .conda file is a zip containing pkg-*.tar.zst. Decompress that
        # payload with the system zstd, then read the tar in memory.
        with zipfile.ZipFile(io.BytesIO(archive)) as zf:
            payload_names = [
                name for name in zf.namelist() if Path(name).name.startswith("pkg-") and name.endswith(".tar.zst")
            ]
            if not payload_names:
                raise ValueError(f"pkg-*.tar.zst payload not found in {asset_name}")
            payload = zf.read(payload_names[0])
        decompressed = subprocess.run(
            ["zstd", "-dc"],
            input=payload,
            check=True,
            capture_output=True,
            timeout=30,
        ).stdout
        with tarfile.open(fileobj=io.BytesIO(decompressed), mode="r:") as tf:
            for member in tf.getmembers():
                basename = Path(member.name).name
                if basename in binary_names and member.isfile():
                    if member.size > MAX_BINARY_BYTES:
                        raise ValueError(f"binary too large in archive: {member.name}")
                    extracted = tf.extractfile(member)
                    if extracted is None:
                        continue
                    candidates.append((binary_names.index(basename), member.name, extracted.read()))
    else:
        raise ValueError(f"unsupported archive type: {asset_name}")

    if not candidates:
        raise ValueError(f"binary {binary_names} not found in {asset_name}")
    candidates.sort(key=lambda item: (item[0], len(item[1]), item[1]))
    return candidates[0][2]


def load_manifest() -> dict:
    if not MANIFEST.exists():
        return {"schema": 1, "tools": {}}
    with MANIFEST.open(encoding="utf-8") as fh:
        data = json.load(fh)
    data.setdefault("schema", 1)
    data.setdefault("tools", {})
    return data


def save_manifest(manifest: dict) -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".manifest-", dir=ROOT)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=2, sort_keys=True)
            fh.write("\n")
        os.replace(tmp_name, MANIFEST)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


def fetch_package(command: str, spec: dict) -> dict:
    """Return archive bytes plus provenance for the configured source."""
    if spec.get("source") == "npm-package":
        package_name = spec["npm_package"]
        metadata = fetch_json(f"https://registry.npmjs.org/{package_name}/latest")
        dist = metadata.get("dist", {})
        asset_url = dist.get("tarball")
        if not asset_url:
            raise ValueError(f"npm tarball missing for {package_name}")
        archive = download(asset_url)
        archive_sha256 = hashlib.sha256(archive).hexdigest()
        integrity = dist.get("integrity") or ""
        digest_verified = False
        if integrity.startswith("sha512-"):
            actual = base64.b64encode(hashlib.sha512(archive).digest()).decode()
            expected = integrity.removeprefix("sha512-")
            if actual != expected:
                raise ValueError(f"npm integrity mismatch for {package_name}")
            digest_verified = True
        return {
            "archive": archive,
            "archive_sha256": archive_sha256,
            "digest_verified": digest_verified,
            "source": "npm-package",
            "release_tag": metadata.get("version"),
            "release_url": f"https://www.npmjs.com/package/{package_name}/v/{metadata.get('version')}",
            "asset": Path(asset_url).name,
            "asset_url": asset_url,
            "npm_integrity": integrity,
            "npm_license": metadata.get("license"),
            "npm_engines": metadata.get("engines"),
        }
    if spec.get("source") == "conda-forge":
        package = spec["conda_package"]
        metadata = fetch_json(f"https://api.anaconda.org/package/conda-forge/{package}")
        latest = metadata.get("latest_version")
        files = [
            item
            for item in metadata.get("files", [])
            if item.get("version") == latest
            and item.get("attrs", {}).get("subdir") == "linux-64"
            and item.get("basename", "").endswith(".conda")
        ]
        if not files:
            raise ValueError(f"no linux-64 conda-forge package for {package} {latest}")
        item = files[-1]
        asset_name = Path(item["basename"]).name
        asset_url = item["download_url"]
        if asset_url.startswith("//"):
            asset_url = "https:" + asset_url
        archive = download(asset_url)
        archive_sha256 = hashlib.sha256(archive).hexdigest()
        expected = (item.get("sha256") or "").lower()
        if expected and archive_sha256 != expected:
            raise ValueError(
                f"SHA-256 mismatch for {asset_name}: got {archive_sha256}, expected {expected}"
            )
        return {
            "archive": archive,
            "archive_sha256": archive_sha256,
            "digest_verified": bool(expected),
            "source": "conda-forge",
            "release_tag": latest,
            "release_url": f"https://anaconda.org/conda-forge/{package}",
            "asset": asset_name,
            "asset_url": asset_url,
        }

    release = fetch_json(f"https://api.github.com/repos/{spec['repo']}/releases/latest")
    asset = select_asset(release, spec["asset_patterns"])
    archive = download(asset["browser_download_url"])
    archive_sha256 = hashlib.sha256(archive).hexdigest()
    digest = asset.get("digest") or ""
    if digest.startswith("sha256:"):
        expected = digest.removeprefix("sha256:").lower()
        if archive_sha256 != expected:
            raise ValueError(
                f"SHA-256 mismatch for {asset['name']}: got {archive_sha256}, expected {expected}"
            )
        digest_verified = True
    else:
        digest_verified = False
    return {
        "archive": archive,
        "archive_sha256": archive_sha256,
        "digest_verified": digest_verified,
        "source": "github-release",
        "release_tag": release.get("tag_name"),
        "release_url": release.get("html_url"),
        "asset": asset["name"],
        "asset_url": asset["browser_download_url"],
    }


def install_npm_package(command: str, spec: dict, package: dict, manifest: dict) -> dict:
    install_dir = ROOT / spec["install_dir"]
    parent = install_dir.parent
    parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".package-staging-", dir=parent))
    backup: Path | None = None
    try:
        total = 0
        with tarfile.open(fileobj=io.BytesIO(package["archive"]), mode="r:gz") as tf:
            for member in tf.getmembers():
                name = member.name
                if not name.startswith("package/"):
                    raise ValueError(f"unexpected npm package path: {name}")
                relative = Path(name.removeprefix("package/"))
                if relative.is_absolute() or ".." in relative.parts:
                    raise ValueError(f"unsafe npm package path: {name}")
                if member.issym() or member.islnk() or member.isdev():
                    raise ValueError(f"unsupported npm package member: {name}")
                destination = staging / relative
                if member.isdir():
                    destination.mkdir(parents=True, exist_ok=True)
                    continue
                if not member.isfile():
                    continue
                total += member.size
                if total > 50 * 1024 * 1024:
                    raise ValueError("npm package unpacked size exceeds 50 MiB")
                destination.parent.mkdir(parents=True, exist_ok=True)
                extracted = tf.extractfile(member)
                if extracted is None:
                    raise ValueError(f"could not extract {name}")
                destination.write_bytes(extracted.read())
                destination.chmod(0o755 if member.mode & 0o111 else 0o644)

        package_json = json.loads((staging / "package.json").read_text(encoding="utf-8"))
        if package_json.get("name") != spec["npm_package"]:
            raise ValueError("npm package name mismatch")
        if package_json.get("version") != package["release_tag"]:
            raise ValueError("npm package version mismatch")
        entrypoint = staging / spec["entrypoint"]
        if not entrypoint.is_file():
            raise ValueError(f"entrypoint missing: {spec['entrypoint']}")
        version = subprocess.run(
            ["node", str(entrypoint), "--version"],
            check=True,
            capture_output=True,
            text=True,
            timeout=15,
            env={**os.environ, "CONTEXT_MODE_DATA_DIR": str(parent / "data")},
        )
        version_output = (version.stdout or version.stderr).strip().splitlines()[0]

        if install_dir.exists():
            backup = Path(tempfile.mkdtemp(prefix=".package-backup-", dir=parent))
            backup.rmdir()
            os.replace(install_dir, backup)
        try:
            os.replace(staging, install_dir)
        except Exception:
            if backup is not None and backup.exists() and not install_dir.exists():
                os.replace(backup, install_dir)
                backup = None
            raise
        if backup is not None:
            shutil.rmtree(backup)
            backup = None
    finally:
        if staging.exists():
            shutil.rmtree(staging)
        if backup is not None and backup.exists() and install_dir.exists():
            shutil.rmtree(backup)

    entrypoint = install_dir / spec["entrypoint"]
    binary = entrypoint.read_bytes()
    entry = {
        "command": command,
        "repo": spec["repo"],
        "source": package["source"],
        "purpose": spec["purpose"],
        "release_tag": package["release_tag"],
        "release_url": package["release_url"],
        "asset": package["asset"],
        "asset_url": package["asset_url"],
        "archive_sha256": package["archive_sha256"],
        "digest_verified": package["digest_verified"],
        "npm_integrity": package.get("npm_integrity"),
        "license": package.get("npm_license"),
        "engines": package.get("npm_engines"),
        "install_dir": str(install_dir),
        "binary_path": str(entrypoint),
        "binary_sha256": hashlib.sha256(binary).hexdigest(),
        "binary_size_bytes": len(binary),
        "binary_stripped_locally": False,
        "version_output": version_output,
        "installed_at": datetime.now(ZoneInfo("Asia/Jakarta")).isoformat(timespec="seconds"),
    }
    manifest["tools"][command] = entry
    save_manifest(manifest)
    return entry


def install_one(command: str, manifest: dict) -> dict:
    spec = TOOLS[command]
    package = fetch_package(command, spec)
    if spec.get("source") == "npm-package":
        return install_npm_package(command, spec, package, manifest)
    binary = extract_binary(package["archive"], package["asset"], spec["binary_names"])

    BIN_DIR.mkdir(parents=True, exist_ok=True)
    target = BIN_DIR / command
    fd, tmp_name = tempfile.mkstemp(prefix=f".{command}-", dir=BIN_DIR)
    stripped = False
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(binary)
        os.chmod(tmp_name, 0o755)

        if spec.get("strip"):
            strip = subprocess.run(
                ["strip", "--strip-unneeded", tmp_name],
                capture_output=True,
                text=True,
                timeout=30,
            )
            stripped = strip.returncode == 0
            if stripped:
                binary = Path(tmp_name).read_bytes()

        # Test the candidate before replacing any working installed binary.
        version = subprocess.run(
            [tmp_name, *spec.get("version_args", ["--version"])],
            check=True,
            capture_output=True,
            text=True,
            timeout=15,
            env={**os.environ, **spec.get("version_env", {})},
        )
        version_output = (version.stdout or version.stderr).strip().splitlines()[0]
        os.replace(tmp_name, target)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)

    entry = {
        "command": command,
        "repo": spec["repo"],
        "source": package["source"],
        "purpose": spec["purpose"],
        "release_tag": package["release_tag"],
        "release_url": package["release_url"],
        "asset": package["asset"],
        "asset_url": package["asset_url"],
        "archive_sha256": package["archive_sha256"],
        "digest_verified": package["digest_verified"],
        "binary_path": str(target),
        "binary_sha256": hashlib.sha256(binary).hexdigest(),
        "binary_size_bytes": len(binary),
        "binary_stripped_locally": stripped,
        "version_output": version_output,
        "installed_at": datetime.now(ZoneInfo("Asia/Jakarta")).isoformat(timespec="seconds"),
    }
    manifest["tools"][command] = entry
    save_manifest(manifest)
    return entry

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "tools",
        nargs="*",
        choices=sorted(TOOLS),
        help="Tools to install/update; defaults to all.",
    )
    args = parser.parse_args()
    selected = args.tools or list(TOOLS)

    ROOT.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    with LOCK_FILE.open("a+") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        manifest = load_manifest()
        for command in selected:
            try:
                entry = install_one(command, manifest)
                verified = "digest-ok" if entry["digest_verified"] else "no-published-digest"
                print(
                    f"{command}: {entry['version_output']} "
                    f"({entry['release_tag']}, {verified}) -> {entry['binary_path']}"
                )
            except Exception as exc:  # keep going so one tool does not block the rest
                errors.append(f"{command}: {exc}")
                print(f"{command}: FAILED: {exc}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
