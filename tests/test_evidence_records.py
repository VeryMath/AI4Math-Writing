import json
from pathlib import Path
import runpy
import subprocess
import sys
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
PAPER = SKILLS / "paper-writing"
EXAMPLE = SKILLS / "research-compendium/examples/euler"
CHECKER = runpy.run_path(str(PAPER / "scripts/evidence.py"))
LEDGER = (PAPER / "examples/euler-evidence.json").read_bytes()


class EvidenceRecords(unittest.TestCase):
    def test_counterexample_matches_independent_execution(self):
        result = subprocess.run([sys.executable, "-I", EXAMPLE / "replay.py"], cwd=EXAMPLE,
                                check=True, capture_output=True)
        actual = json.loads(result.stdout)
        self.assertEqual(int(actual["value"]), int(actual["factor"]) ** 2)
        data = CHECKER["read"](LEDGER)
        row, = CHECKER["limits"](data, EXAMPLE)["claims"]
        self.assertEqual("report_refutation", row["ceiling"])
        self.assertIn(str(actual["value"]), row["limits"])

    def test_incomplete_material_stops_the_claim(self):
        row, = CHECKER["limits"](CHECKER["read"](LEDGER), PAPER)["claims"]
        self.assertEqual("withhold", row["ceiling"])
        self.assertIn("missing_source", row["flags"])

    def test_unrelated_manifest_has_no_review_status(self):
        with self.assertRaisesRegex(ValueError, "schema"):
            CHECKER["read"]((EXAMPLE / "manifest.json").read_bytes())
