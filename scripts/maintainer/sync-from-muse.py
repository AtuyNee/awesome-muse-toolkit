#!/usr/bin/env python3
"""Maintainer-only: sync managed Muse skills/wrappers into this repository.

Visitors do not need this script. It exists so the daily Log resource Muse
batch can copy the current managed skills/wrappers from a Muse workspace into
the public index once per day, instead of pushing after every small change.
The manifest in toolkit.json is the source of truth for what belongs here.
"""

from __future__ import annotations

import argparse
import filecmp
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKSPACE = Path.home() / "workspace"
MANIFEST = ROOT / "toolkit.json"
IGNORED_NAMES = {".write-lock", "__pycache__"}


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text())


def iter_files(folder: Path):
    for path in sorted(folder.rglob("*")):
        if any(part in IGNORED_NAMES for part in path.parts):
            continue
        if path.is_file() and path.suffix != ".pyc":
            yield path


def same_file(src: Path, dst: Path) -> bool:
    return dst.is_file() and filecmp.cmp(src, dst, shallow=False)


def sync_file(src: Path, dst: Path, check: bool, changes: list[str]) -> None:
    if same_file(src, dst):
        return
    changes.append(str(dst.relative_to(ROOT)))
    if not check:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def sync_skill(name: str, check: bool, changes: list[str]) -> None:
    src_dir = WORKSPACE / "custom-skills" / name
    dst_dir = ROOT / "skills" / name
    if not src_dir.is_dir():
        raise FileNotFoundError(f"missing custom skill: {src_dir}")
    expected = set()
    for src in iter_files(src_dir):
        rel = src.relative_to(src_dir)
        expected.add(rel)
        sync_file(src, dst_dir / rel, check, changes)
    if dst_dir.is_dir():
        for dst in iter_files(dst_dir):
            rel = dst.relative_to(dst_dir)
            if rel not in expected:
                changes.append(f"remove {dst.relative_to(ROOT)}")
                if not check:
                    dst.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()

    manifest = load_manifest()
    changes: list[str] = []

    for skill in manifest.get("skills", []):
        sync_skill(skill, args.check, changes)

    for wrapper in manifest.get("wrappers", []):
        src = WORKSPACE / "tools" / "bin" / wrapper
        if not src.is_file():
            raise FileNotFoundError(f"missing wrapper: {src}")
        sync_file(src, ROOT / "tools" / "bin" / wrapper, args.check, changes)

    installer = manifest.get("installer")
    if installer:
        src = WORKSPACE / "tools" / installer
        if not src.is_file():
            raise FileNotFoundError(f"missing installer: {src}")
        sync_file(src, ROOT / "tools" / installer, args.check, changes)

    if changes:
        print("drift:" if args.check else "synced:")
        for change in changes:
            print(f"- {change}")
        return 1 if args.check else 0

    print("awesome-muse-toolkit is in sync")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"sync failed: {exc}", file=sys.stderr)
        raise SystemExit(2)
