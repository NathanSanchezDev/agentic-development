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
        self.assertEqual(len(list(self.pack.glob("*/SKILL.md"))), 9)
        self.assertTrue((self.pack / "agentic-dev/LICENSE.pstack").is_file())
        self.assertEqual(self.install("--apply").count("unchanged"), 9)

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
