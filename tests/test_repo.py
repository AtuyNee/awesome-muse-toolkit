import json
import py_compile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ["context_budget", "internet_reach", "skill_inventory", "active_learning", "retro_web1_anime_ux", "phone_app_operation", "guide_capture"]
WRAPPERS = ["ctx", "lp-fetch", "reach", "skill-inventory", "method-registry", "qre", "guidecap"]
CREDITED = [
    "mksglu/context-mode",
    "lightpanda-io/browser",
    "Panniantong/Agent-Reach",
    "zhenbai123/muse-skill-manager",
    "shuo4476-ship-it/muse-active-learning",
    "BurntSushi/ripgrep",
    "sharkdp/fd",
    "ast-grep/ast-grep",
    "XAMPPRocky/tokei",
    "sharkdp/hyperfine",
    "yt-dlp/yt-dlp",
    "JuliusBrussee/caveman",
    "westpoint-io/mimik",
]


class RepoTest(unittest.TestCase):
    def test_skills_have_metadata(self):
        for skill in SKILLS:
            folder = ROOT / "skills" / skill
            self.assertTrue((folder / "SKILL.md").is_file(), skill)
            yaml = (folder / "skill.yaml").read_text()
            self.assertIn(f'name: "{skill}"', yaml)
            self.assertIn("description:", yaml)

    def test_wrappers_compile_and_are_executable(self):
        for wrapper in WRAPPERS:
            path = ROOT / "tools" / "bin" / wrapper
            self.assertTrue(path.is_file(), wrapper)
            self.assertTrue(path.stat().st_mode & 0o111, wrapper)
            py_compile.compile(path, doraise=True)
        py_compile.compile(ROOT / "tools" / "install-cli-tools.py", doraise=True)
        py_compile.compile(ROOT / "scripts" / "maintainer" / "sync-from-muse.py", doraise=True)

    def test_manifest_matches_indexed_items(self):
        manifest = json.loads((ROOT / "toolkit.json").read_text())
        self.assertEqual(manifest["skills"], SKILLS)
        self.assertEqual(manifest["wrappers"], WRAPPERS)
        self.assertEqual(manifest["installer"], "install-cli-tools.py")

    def test_credits_cover_upstream_projects(self):
        credits = (ROOT / "CREDITS.md").read_text()
        readme = (ROOT / "README.md").read_text()
        for project in CREDITED:
            self.assertIn(project, credits)
            self.assertIn(project, readme)

    def test_example_registry_is_valid_jsonl(self):
        lines = (ROOT / "examples" / "method-registry.jsonl").read_text().splitlines()
        self.assertTrue(lines)
        for line in lines:
            row = json.loads(line)
            self.assertIn("evidence", row)
            self.assertIn("limits", row)

    def test_no_vendored_binaries_or_local_state(self):
        forbidden_suffixes = {".db", ".sqlite", ".pem", ".key", ".p12", ".pfx"}
        for path in ROOT.rglob("*"):
            if ".git" in path.parts:
                continue
            if path.is_file():
                self.assertNotIn(path.suffix, forbidden_suffixes, str(path))
                self.assertLess(path.stat().st_size, 1_000_000, str(path))


if __name__ == "__main__":
    unittest.main()
