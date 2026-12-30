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
        self.repo = Path(folder.name) / "app checkout"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("commit", "--allow-empty", "-qm", "Initial base")
        self.base = self.git("rev-parse", "main")
        self.doc = Path(folder.name) / "notes" / "PR plan.md"
        self.doc.parent.mkdir()
        self.doc.write_text("Keep the original owner on rename.", encoding="utf-8")
        self.path = self.doc.parent / ".reviews" / "PR plan.md.json"
        self.path.parent.mkdir()
        self.record = dict(
            workflow_version=3, stage="plan", sha256=hashlib.sha256(self.doc.read_bytes()).hexdigest(),
            base_commit=self.base, inputs={}, agent_id="sample-reviewer", model="test",
            effort="medium", independent=True, findings=[],
            before=dict(approach="Update the name through the existing editor.",
                        precedent="Editor.rename and edit_test.py line 15",
                        assumptions="Renaming never transfers ownership."),
            after=dict(revisions=[], comparison="The plan preserves ownership without another query.",
                       change_impact="A new naming rule would change Editor.rename only."),
        )

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.repo), "-c", "user.name=Reviewer",
             "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
             *args], text=True,
        ).strip()

    def run_check(self, ok, action="validate", stage="plan", base="main", extra=()):
        result = subprocess.run(
            [sys.executable, str(PLANS / "scripts/focused_review.py"), action, stage, str(self.doc),
             "--repo", str(self.repo), "--base", base, *extra], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        if not ok:
            self.assertIn("REVIEW PENDING", result.stderr)
            self.assertNotIn("PASS", result.stdout)
            return result.stderr
        return result.stdout

    def save(self, **updates):
        self.path.write_text(json.dumps({**self.record, **updates}), encoding="utf-8")

    def test_standalone_installations_match(self):
        for file in ("scripts/focused_review.py", "references/focused-review.md"):
            self.assertEqual((PLANS / file).read_bytes(), (DESIGN / file).read_bytes())

    def test_prepare_does_not_approve_or_replace_reports(self):
        self.assertIn(self.record["sha256"], self.run_check(True, "prepare"))
        self.assertFalse(self.path.exists())
        self.run_check(False)
        self.path.write_text("{")
        self.run_check(False)
        self.run_check(True, "prepare")
        self.assertEqual(self.path.read_text(), "{")

    def test_document_and_stage(self):
        for stage in ("design", "roadmap", "plan"):
            self.save(stage=stage)
            self.run_check(True, stage=stage)
        self.run_check(False, stage="roadmap")
        self.doc.write_text("Replace owner.")
        self.run_check(False)

    def test_legacy_report_cannot_pass_even_with_current_document(self):
        for key in ("workflow_version", "base_commit", "inputs", "before", "after"):
            del self.record[key]
        self.save(evidence="Owner preserved, plan line 1")
        self.assertIn("workflow", self.run_check(False))

    def test_version_and_review_metadata(self):
        for version in (1, 2, 4, "2", True, 2.0):
            with self.subTest(version=version):
                self.save(workflow_version=version)
                self.run_check(False)
        for field in ("effort", "agent_id", "model", "independent", "findings",
                      "before", "after", "inputs", "base_commit"):
            with self.subTest(field=field):
                self.save(**{field: None})
                self.run_check(False)

    def test_both_review_steps_need_evidence_even_without_findings(self):
        for step in ("before", "after"):
            self.save(**{step: "reviewed"})
            self.run_check(False)
            for key in self.record[step]:
                with self.subTest(step=step, key=key):
                    self.save(**{step: {**self.record[step], key: " "}})
                    self.run_check(False)

    def test_decision_revisions_must_be_explicit_even_when_none_changed(self):
        after = self.record["after"].copy()
        del after["revisions"]
        self.save(after=after)
        self.assertIn("revisions", self.run_check(False))
        for revisions in (None, "unchanged", [False], [{}]):
            self.save(after=dict(after, revisions=revisions))
            self.run_check(False)
        self.save(after=dict(after, revisions=[]))
        self.run_check(True)

    def test_each_reversal_requires_a_new_fact_and_its_consequence(self):
        revision = dict(initial="Read the file first", revised="Use the existing cache",
                        evidence="Cache.read checks the version on every call, cache.py:24",
                        impact="Updated files remain visible and cache hits skip a read")
        after = self.record["after"]
        for key in revision:
            with self.subTest(field=key):
                incomplete = dict(revision, **{key: " "})
                self.save(after=dict(after, revisions=[revision, incomplete]))
                self.assertIn(key, self.run_check(False))
        duplicate = dict(revision, revised=revision["initial"] + " ")
        self.save(after=dict(after, revisions=[duplicate]))
        self.run_check(False)
        self.save(after=dict(after, revisions=[revision]))
        self.run_check(True)

    def test_checks_selected_parent_even_when_head_differs(self):
        self.save()
        self.git("checkout", "-qb", "feature")
        self.git("commit", "--allow-empty", "-qm", "Child work")
        self.run_check(True)
        self.run_check(False, base="missing")
        self.git("branch", "-f", "main", "HEAD")
        self.assertIn("base", self.run_check(False))
        self.assertEqual(json.loads(self.path.read_text()), self.record)

    def test_prepared_inputs_follow_relative_paths_and_detect_changes(self):
        brief = self.doc.parent.parent / "Design brief.md"
        brief.write_text("Keep the owner.")
        sources = ["--input", str(brief)]
        output = self.run_check(True, "prepare", extra=sources)
        metadata = json.loads(output.splitlines()[0])
        self.assertEqual(metadata["base_commit"], self.base)
        self.assertEqual(metadata["inputs"], {
            "../Design brief.md": hashlib.sha256(brief.read_bytes()).hexdigest()
        })
        self.save(**metadata)
        self.run_check(True, extra=sources)
        self.assertIn("Design brief.md", self.run_check(False))
        spec = self.doc.parent / "spec.md"
        spec.write_text("Keep names unique.")
        self.assertIn("spec.md", self.run_check(False, extra=sources + ["--input", str(spec)]))
        brief.write_text("Replace the owner.")
        self.assertIn("Design brief.md", self.run_check(False, extra=sources))
        brief.unlink()
        self.run_check(False, extra=sources)
        self.run_check(False, "prepare", extra=sources)

    def test_invalid_inputs(self):
        for inputs in ([], {"": "digest"}, {"missing": None}, {"../": "digest"}):
            self.save(inputs=inputs)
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
