import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1] / "skills"
PLANS = ROOT / "dicoding-writing-plans"
DESIGN = ROOT / "dicoding-design"


class FocusedReviewTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.doc = Path(folder.name) / "PR plan.md"
        self.doc.write_text("Keep the original owner on rename.", encoding="utf-8")
        self.path = self.doc.parent / ".reviews" / "PR plan.md.json"
        self.path.parent.mkdir()
        self.record = dict(stage="plan", sha256=hashlib.sha256(self.doc.read_bytes()).hexdigest(),
                           agent_id="sample-reviewer", model="test", effort="medium",
                           independent=True, evidence="Owner preserved, plan line 1", findings=[])

    def run_check(self, ok, action="validate", stage="plan"):
        result = subprocess.run([sys.executable, str(PLANS / "scripts/focused_review.py"),
                                 action, stage, str(self.doc)], capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        if not ok:
            self.assertIn("REVIEW PENDING", result.stderr)
        return result.stdout

    def save(self, **updates):
        self.path.write_text(json.dumps({**self.record, **updates}), encoding="utf-8")

    def test_standalone_installations_match(self):
        for file in ("scripts/focused_review.py", "references/focused-review.md"):
            self.assertEqual((PLANS / file).read_bytes(), (DESIGN / file).read_bytes())

    def test_prepare_does_not_approve(self):
        self.assertIn(self.record["sha256"], self.run_check(True, "prepare"))
        self.run_check(False)
        self.path.write_text("{")
        self.run_check(False)

    def test_document_and_stage(self):
        self.save()
        self.run_check(True)
        self.run_check(False, stage="roadmap")
        self.doc.write_text("Replace owner.")
        self.run_check(False)

    def test_review_evidence(self):
        for field in ("effort", "evidence", "agent_id", "model", "independent", "findings"):
            with self.subTest(field=field):
                self.save(**{field: None})
                self.run_check(False)

    def test_all_findings_require_resolution(self):
        item = dict(issue="Owner reset", source="Plan line 1", change="Preserve owner",
                    reason="Rename keeps owner", decision="fixed")
        self.save(findings=[item, dict(item, decision="pending")])
        self.run_check(False)
        self.save(findings=[dict(item, reason=" ")])
        self.run_check(False)
        self.save(findings=[item, dict(item, decision="declined")])
        self.run_check(True)
