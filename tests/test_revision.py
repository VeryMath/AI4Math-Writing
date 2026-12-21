import json
from pathlib import Path
import runpy
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"


class RevisionTests(unittest.TestCase):
    def test_responses_match_revision_only(self):
        reply = SKILLS / "rebuttal-writing"
        table = json.loads((reply/"examples/reply.json").read_text(encoding="utf-8"))
        review = (SKILLS/"math-paper-review/examples/report.md").read_text(encoding="utf-8")
        for key in table["comments"]:
            self.assertIn(f"## {key}.", review)
        check = runpy.run_path(str(reply/"scripts/check.py"))["check"]
        revised = (reply/"examples/revised.md").read_text(encoding="utf-8")
        self.assertEqual(check(table, revised), [])
        old = (SKILLS/"math-paper-review/examples/note.md").read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            check(table, old)
