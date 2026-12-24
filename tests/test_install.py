import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.pack = self.project / ".agents/skills"

    def install(self, *args, code=0):
        p = subprocess.run([sys.executable, str(ROOT / "tools/install.py"), str(self.project), *args],
                           capture_output=True, text=True, timeout=10)
        self.assertEqual(code, p.returncode, p.stderr)
        return p.stdout

    def test_preview_and_reinstall(self):
        self.install()
        self.assertFalse(self.pack.exists())
        self.install("--apply")
        self.assertEqual(len(list(self.pack.glob("*/SKILL.md"))), 12)
        self.assertTrue((self.pack / "agentic-dev/LICENSE.pstack").is_file())
        self.assertEqual(self.install("--apply").count("unchanged"), 12)
        self.assertTrue((self.pack / "ad-research/agents/openai.yaml").is_file())
        self.assertNotIn("../../../", (self.pack / "ad-tools/SKILL.md").read_text())

    def test_portable_copy(self):
        self.install("--layout", "portable")
        self.assertEqual(list(self.project.iterdir()), [])
        self.install("--layout", "portable", "--apply")
        dest = self.project / "skills"
        self.assertFalse(self.pack.exists())
        self.assertFalse(list(dest.rglob("*.yaml")))
        self.assertTrue((dest / "agentic-dev/LICENSE.pstack").is_file())
        self.assertEqual(len(list(dest.glob("*/SKILL.md"))), 12)
        self.assertEqual(self.install("--layout", "portable", "--apply").count("unchanged"), 12)
        for page in dest.rglob("*.md"):
            for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text()):
                if link.startswith("https://"):
                    continue
                path = (page.parent / link.split("#")[0]).resolve()
                self.assertTrue(path.is_relative_to(dest) and path.is_file(), (page, link))
        proc = subprocess.run([sys.executable, "-B", str(dest / "ad-verify/scripts/explore.py"),
                               "generate", "--depth", "1"], capture_output=True, check=True)
        self.assertEqual(len(proc.stdout.splitlines()), 4)

    def test_conflict_before_any_copy(self):
        other = self.pack / "agentic-dev"
        other.mkdir(parents=True)
        (other / "SKILL.md").write_text("mine")
        self.install("--apply", code=2)
        self.assertEqual(list(self.pack.iterdir()), [other])
        self.assertEqual((other / "SKILL.md").read_text(), "mine")

    def test_symlink_destination(self):
        dest = self.project / "outside"
        dest.mkdir()
        try:
            (self.project / ".agents").symlink_to(dest, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.install("--apply", code=2)
        self.assertEqual(list(dest.iterdir()), [])
