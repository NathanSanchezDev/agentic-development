"""Retrieval quality, read boundaries and trace exercise checks."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


book = load(ROOT / "tools/handbook.py")
traces = load(ROOT / "examples/traces/rank.py")


class Handbook(unittest.TestCase):
    def test_known_queries(self):
        for phrase, expected in [
            ("my agent gets stuck retrying tests", "skills/ad-build/references/repair-loop"),
            ("how to diagnose duplicate shipment", "examples/replay/README"),
            ("missing environment setup", "practices/feedback"),
            ("glossary domain terminology", "practices/domain"),
            ("reproducible demo", "practices/demonstration"),
            ("code review spec", "practices/review"),
            ("MCP trace performance", "practices/traces"),
            ("CLI MCP parity", "practices/interfaces"),
            ("context budget", "practices/discovery"),
            ("endless CI retries", "practices/pipeline"),
            ("skill retirement", "evaluations/README"),
            ("improve my instructions", "evaluations/improvement"),
            ("Lauren Tan", "docs/08-sources"),
            ("Philipp Schmid", "docs/12-harness-engineering"),
        ]:
            with self.subTest(phrase=phrase):
                self.assertEqual(book.search(phrase, 1)["results"][0]["id"], expected)
        self.assertEqual(book.search("qwertyMissing9999")["results"], [])

    def test_environment_routing(self):
        for phrase, key in [
            ("limited access internal organizations", "restricted-access"),
            ("air gapped environment", "restricted-access"),
            ("MSB3644", "framework-build"),
            ("Prism event aggregator duplicate", "prism-wpf"),
            ("Windows Forms designer", "winforms"),
            ("C# APIs", "csharp-api"),
            ("legacy ASP.NET web API 2", "csharp-api"),
            ("legacy applications MCP", "internal-tools"),
            ("Lauren Tan legacy practices", "lauren-tan"),
            ("Marcel de Vries", "talks"),
            ("environment profile", "profile"),
            ("legacy AI development", "README"),
        ]:
            with self.subTest(phrase=phrase):
                first = book.search(phrase, 1)["results"][0]
                self.assertEqual(first["id"], "environments/" + key)
                self.assertEqual(first["kind"], "environment")
        lab = book.search("winforms callbacks rebinding", 1)["results"][0]
        self.assertEqual(lab["id"], "examples/winforms-events/README")

    def test_limits(self):
        for phrase, limit in [("", 1), ("x" * 241, 1), ("CI", 11), ("CI", 0), ("CI", True)]:
            with self.assertRaises(ValueError):
                book.search(phrase, limit)
        for name in ["../README", "index.json", ".agents/skills/ad-eval/SKILL", "/etc/passwd"]:
            with self.assertRaises(ValueError):
                book.read_page(name)
        for offset in (-1, 100000, True):
            with self.assertRaises(ValueError):
                book.read_page("README", offset)

    def test_manifest_and_page_boundaries(self):
        catalog = book.catalog()
        self.assertEqual(sum(i["kind"] == "practice" for i in catalog.values()), 8)
        self.assertEqual(sum(i["kind"] == "skill" for i in catalog.values()), 12)
        for doc_id, record in catalog.items():
            self.assertEqual(record["path"], doc_id + ".md")
            self.assertFalse(record["path"].startswith(".agents/"))
            offset, chunks = 0, []
            while offset is not None:
                page = book.read_page(doc_id, offset)
                self.assertLessEqual(len(page["text"]), book.PAGE_SIZE)
                chunks.append(page["text"])
                offset = page["next_offset"]
            self.assertEqual("".join(chunks), book.document(record["path"]))

    def test_path_scope(self):
        for path in ("skills/../README.md", "other.md", "tools/check.py", "/etc/passwd"):
            with self.assertRaises(ValueError):
                book.document(path)
        with tempfile.TemporaryDirectory() as temp, patch.object(book, "ROOT", Path(temp)):
            try:
                (Path(temp) / "docs").symlink_to(ROOT / "docs", target_is_directory=True)
            except OSError:
                self.skipTest("no symlink support")
            with self.assertRaises(ValueError):
                book.document("docs/01-trust.md")


class TraceExercise(unittest.TestCase):
    def test_aggregate_vs_mean(self):
        rows = json.loads((ROOT / "examples/traces/operations.json").read_text())
        results = traces.rank(rows)
        self.assertEqual(results[0]["operation"], "load_receipt")
        self.assertEqual(results[0]["mean_ms"], 3)
        self.assertEqual(max(results, key=lambda r: r["mean_ms"])["operation"], "render_report")
        for invalid in [[], [rows[0]] * 2, [dict(rows[0], count=0)],
                        [dict(rows[0], total_ms=float("nan"))]]:
            with self.assertRaises(ValueError):
                traces.rank(invalid)
