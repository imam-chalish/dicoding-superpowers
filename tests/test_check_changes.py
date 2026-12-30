import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/dicoding-execution/scripts/check_changes.py"


class ChangeChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q")
        self.git("commit", "-qm", "base", "--allow-empty")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org", *args],
                       cwd=self.root, check=True)

    def check(self, *args):
        return subprocess.run([sys.executable, SCRIPT, "--base", "HEAD", *args], cwd=self.root,
                              capture_output=True, text=True)

    def unit(self, body):
        path = self.root / "app/tests/UnitTests/ExampleTest.php"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
        return path

    def test_lists_vitest_cases_in_source_order_for_review(self):
        path = self.root / "form.spec.js"
        path.write_text("it('rejects invalid input', () => {});\ntest('saves valid input', () => {});\n")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("form.spec.js", result.stdout)
        self.assertLess(result.stdout.index("1 it('rejects"), result.stdout.index("2 test('saves"))

    def test_ui_review_points_to_new_contracts_and_markup_even_before_staging(self):
        (self.root / "edit.hooks.ts").write_text("export type EditProps = { id: number }\n")
        (self.root / "edit.tsx").write_text(
            "import { Pencil } from 'lucide-react'\n"
            "type Props = { open: boolean }\n"
            'const a = <span className="max-h-[90dvh]">Edit</span>\n'
            'const b = <Box className={open ? "show" : "hide"} />\n')
        self.git("add", "edit.tsx")
        result = self.check()
        self.assertEqual(1, result.returncode)
        for target in ("UI-TYPE edit.hooks.ts:1", "UI-TYPE edit.tsx:2", "UI-ICON edit.tsx:1",
                       "UI-TEXT edit.tsx:3", "UI-STYLE edit.tsx:3", "UI-STYLE edit.tsx:4"):
            self.assertIn(target, result.stdout)

    def test_ui_locations_require_individual_evidence_or_a_fix(self):
        page = self.root / "dialog.tsx"
        page.write_text('const a = <Box className="max-h-[90vh]" />\n'
                        'const b = <span>Title</span>\n')
        evidence = ("--reason", "UI-TEXT dialog.tsx:2=Design system primitive implementing Typography")
        self.assertEqual(1, self.check().returncode)
        partial = self.check(*evidence)
        self.assertEqual(1, partial.returncode)
        self.assertIn("REVIEW UI-STYLE dialog.tsx:1", partial.stdout)
        self.assertIn("RETAINED UI-TEXT dialog.tsx:2", partial.stdout)
        page.write_text(page.read_text().replace("max-h-[90vh]", "max-h-screen"))
        self.assertEqual(0, self.check(*evidence).returncode)
        self.assertNotEqual(0, self.check(*evidence, *evidence).returncode)
        self.assertNotEqual(0, self.check("--reason", "UI-TEXT dialog.tsx:2= ").returncode)
        page.write_text("const b = <Typography>Title</Typography>\n")
        self.assertEqual(1, self.check(*evidence).returncode)
        self.assertEqual(0, self.check().returncode)

    def test_ui_review_skips_unchanged_lines_tests_and_local_hook_details(self):
        page = self.root / "page.tsx"
        page.write_text("const old = <p>Old</p>\n")
        self.git("add", ".")
        self.git("commit", "-qm", "existing page")
        page.write_text(page.read_text() + "import { PencilIcon } from 'lucide-react'\n"
                        'const a = <Typography as="p" className={cn(open && "show")}>New</Typography>\n'
                        'const b = <Typography className={styles.title}>{value ?? "default"}</Typography>\n')
        (self.root / "page.types.ts").write_text("export type PageProps = {}\n")
        (self.root / "page.hooks.ts").write_text("type PendingRequest = {}\n")
        (self.root / "page.test.tsx").write_text("const mock = <span>Fixture</span>\n")
        result = self.check()
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("BRANCH page.tsx:3,4", result.stdout)
        self.assertNotIn("UI-", result.stdout)

    def test_new_branches_have_current_line_numbers_across_languages(self):
        (self.root / "read.php").write_text(
            "<?php\nif ($old) return;\n$next = 1;\n")
        self.git("add", ".")
        self.git("commit", "-qm", "old guard")
        (self.root / "read.php").write_text(
            "<?php\nif ($old) return;\nif ($fresh) return;\n$next = $input ?? 1;\n")
        self.git("add", ".")
        (self.root / "page.js").write_text(
            "// if (comment)\nconst n = ok ? 1 : 0;\nif (n === 0) return;\n")
        self.unit("public function test_guard() { if ($skip) return; }")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("BRANCH read.php:3,4", result.stdout)
        self.assertIn("BRANCH page.js:2,3", result.stdout)
        self.assertNotIn("BRANCH app/tests", result.stdout)
        self.assertNotIn("WARNING", result.stdout)

    def test_declarations_do_not_count_as_fallbacks(self):
        (self.root / "reader.php").write_text(
            "<?php\nfunction read(?string $name): ?string {\n    return $name ?: 'unknown';\n}\n")
        (self.root / "view.ts").write_text(
            "export default function view(name?: string) {\n  return name ?? 'untitled';\n}\n")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("BRANCH reader.php:3", result.stdout)
        self.assertIn("BRANCH view.ts:2", result.stdout)

    def test_removed_empty_value_and_neighboring_hunks_retain_line_numbers(self):
        self.git("config", "diff.interHunkContext", "5")
        path = self.root / "label.test.js"
        path.write_text("test.each([\n  '',\n  'other',\n  'before',\n])('rejects %s', reject);\n")
        self.git("add", ".")
        self.git("commit", "-qm", "value cases")
        path.write_text("test.each([\n  'input',\n  'other',\n  'after',\n])('rejects %s', reject);\n")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("REMOVED label.test.js:2,4", result.stdout)

    def test_assertions_and_parameter_rows_are_visible_without_blocking(self):
        self.unit("""public function test_ready() {
    self::assertTrue($job->ready());
    $this->assertSame(5, $job->count());
}
""")
        (self.root / "view.test.js").write_text(
            "it.each([0, 1])('shows quantity', n => {\n  expect(view(n)).toBeVisible();\n});\n")
        result = self.check()
        self.assertIn("ASSERT app/tests/UnitTests/ExampleTest.php:2,3", result.stdout)
        self.assertIn("ASSERT view.test.js:2", result.stdout)
        self.assertIn("CASE view.test.js:1", result.stdout)
        self.assertEqual(0, result.returncode)

    def test_changed_provider_and_removed_assertion_show_previous_lines(self):
        path = self.unit("""public function test_name() {
    self::assertSame('A', $item->name());
    self::assertTrue($item->visible());
}
public static function data(): array {
    return [
        'empty' => [''],
        'short' => ['a'],
    ];
}
""")
        self.git("add", ".")
        self.git("commit", "-qm", "existing coverage")
        original = path.read_text()
        path.write_text(original.replace("    self::assertTrue($item->visible());\n", "")
                        .replace("'short' => ['a']", "'long' => ['abc']"))
        result = self.check()
        self.assertIn("REMOVED app/tests/UnitTests/ExampleTest.php:3,8", result.stdout)
        self.assertIn("CASE app/tests/UnitTests/ExampleTest.php:7", result.stdout)
        self.assertNotIn("ASSERT ", result.stdout)
        self.assertEqual(0, result.returncode)

    def test_previous_revision_exposes_test_added_and_removed_inside_pr(self):
        helper = self.root / "format.helpers.test.js"
        helper.write_text("it('shows zero', () => expect(format(0)).toBe('0'));\n")
        self.git("add", ".")
        self.git("commit", "-qm", "add boundary case")
        helper.unlink()
        (self.root / "view.test.js").write_text("it('renders', () => expect(view(1)).toBe('1'));\n")
        self.git("add", ".")
        self.git("commit", "-qm", "replace helper with page test")
        self.assertNotIn("REMOVED", self.check("--base", "HEAD~2").stdout)
        result = self.check("--base", "HEAD~2", "--previous", "HEAD~1")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("REMOVED format.helpers.test.js:1", result.stdout)
        self.assertIn("check_regression.py", result.stdout)
        self.assertIn("ASSERT view.test.js:1", result.stdout)
        self.assertNotIn("ASSERT format.helpers.test.js", result.stdout)
        self.assertNotEqual(0, self.check("--previous", "unknown-revision").returncode)

    def test_rejection_after_success_warns_with_both_methods(self):
        self.unit("""public function test_create_when_valid_then_saves_record() {}
public function test_create_when_duplicate_then_rejects_input() {}
""")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("WARNING", result.stdout)
        self.assertIn("ExampleTest.php:2", result.stdout)
        self.assertIn("test_create_when_duplicate_then_rejects_input", result.stdout)
        self.assertIn("test_create_when_valid_then_saves_record", result.stdout)

    def test_committed_inversion_is_checked_against_pr_parent(self):
        self.unit("""public function test_submit_when_ready_then_records_result() {}
public function test_submit_when_late_then_returns_error() {}
""")
        self.git("add", ".")
        self.git("commit", "-qm", "add tests")
        result = subprocess.run([sys.executable, SCRIPT, "--base", "HEAD^"], cwd=self.root,
                                capture_output=True, text=True)
        self.assertIn("WARNING", result.stdout)
        self.assertNotIn("WARNING", self.check().stdout)

    def test_negative_first_and_unrelated_operations_are_quiet(self):
        self.unit("""public function test_create_when_duplicate_then_rejects() {}
public function test_create_when_valid_then_saves() {}
public function test_delete_when_missing_then_rejects() {}
public function test_create_preview_when_invalid_then_fails() {}
""")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertNotIn("WARNING", result.stdout)

    def test_added_success_before_existing_exception_warns_even_when_staged(self):
        path = self.unit("""#[Test]
public function updateWhenMissingThenStops() { $this->expectException(Error::class); }
""")
        self.git("add", ".")
        self.git("commit", "-qm", "existing rejection")
        path.write_text("public function testUpdateWhenValidThenSucceeds() {}\n" + path.read_text())
        self.git("add", ".")
        self.assertIn("WARNING", self.check().stdout)

    def test_unrelated_change_does_not_report_an_old_inversion(self):
        path = self.unit("""public function test_create_success() {}
public function test_create_failure() {}
""")
        self.assertIn("WARNING", self.check().stdout)
        self.git("add", ".")
        self.git("commit", "-qm", "old ordering")
        path.write_text(path.read_text() + "public function test_delete_success() {}\n")
        self.assertNotIn("WARNING", self.check().stdout)

    def test_unresolved_cases_require_review(self):
        path = self.root / "app/tests/IntegrationTests/IndexTest.php"
        path.parent.mkdir(parents=True)
        path.write_text("public function test_index() {}\n")
        self.assertNotIn("WARNING", self.check().stdout)
        path.write_text(path.read_text() + "#[Test]\npublic function no_results() {}\n")
        self.git("add", ".")
        result = self.check()
        self.assertNotEqual(0, result.returncode)
        self.assertIn("REVIEW", result.stdout)
        self.assertIn("no_results", result.stdout)

    def integration(self, name, body):
        path = self.root / "app/tests/IntegrationTests" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
        return path.relative_to(self.root)

    def test_interrupted_repository_action_only_warns_before_save(self):
        self.unit("""public function test_save() {
    self::assertSame(1, $item->count());
    $this->repository->save($item);
}
public function test_publish() {
    $this->repository->save($item);
    self::assertTrue($item->published());
}
""")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("test_save: assertion before repository write", result.stdout)
        self.assertNotIn("test_publish:", result.stdout)

    def test_http_gateway_assertion_warns_but_setup_and_gateway_only_tests_do_not(self):
        self.integration("Orders.php", """public function test_edit() {
    $item = $this->app->make(OrderGateway::class)->find(1);
    self::assertSame(3, $item->count);
    $this->patch('/orders/1');
}
public function test_create() {
    $id = $this->orderGateway->insert($data);
    $this->post('/orders');
    self::assertTrue($response->successful());
}
""")
        self.integration("OrderGatewayTest.php", """public function test_find() {
    self::assertSame(2, $this->orderGateway->find(1)->count);
}
""")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("test_edit: Gateway result asserted", result.stdout)
        self.assertEqual(1, result.stdout.count("WARNING"))

    def test_single_provider_warning_handles_nested_arrays_and_ignores_multiple_rows(self):
        self.unit("""#[DataProvider('single')]
public function test_first($data) {}
public static function single(): array {
    return ['one' => [['a' => 1, 'b' => 2], 'a,b'],];
}
/** @dataProvider multiple */
public function test_second($data) {}
public static function multiple(): array { return [[1], [2]]; }
""")
        result = self.check()
        self.assertEqual(0, result.returncode)
        self.assertIn("single: single-case provider", result.stdout)
        self.assertEqual(1, result.stdout.count("WARNING"))
        self.git("add", ".")
        self.git("commit", "-qm", "existing provider")
        self.unit(self.root.joinpath("app/tests/UnitTests/ExampleTest.php").read_text() +
                  "public function test_other() {}\n")
        self.assertNotIn("WARNING", self.check().stdout)

    def test_distinct_endpoints_in_one_file_are_allowed(self):
        self.integration("Crud.php", """
public function test_index() { $this->get('/items'); }
public function test_create() { $this->post('/items'); }
public function test_edit() { $this->get('/items/1/edit'); }
""")
        self.assertEqual(0, self.check().returncode)

    def test_same_route_across_files_requires_targeted_reason(self):
        self.integration("A.php", "public function test_index() { $this->get('/items'); }")
        path = self.integration("B.php", "public function test_filter() { $this->getJson('/items?q=a'); }")
        self.assertNotEqual(0, self.check().returncode)
        key = f"{path}::test_filter"
        self.assertNotEqual(0, self.check("--reason", key + "=").returncode)
        result = self.check("--reason", key + "=Verifies SQL filtering with real collation")
        self.assertEqual(0, result.returncode)

    def test_repeated_helper_calls_in_one_case_need_review(self):
        self.integration("Options.php", """
public function test_pages() {
    $this->get($this->optionsUrl(1));
    $this->get($this->optionsUrl(2));
}
""")
        self.assertNotEqual(0, self.check().returncode)

    def test_existing_cases_only_supply_context_for_new_cases(self):
        path = self.integration("Index.php", """
public function test_index() { $this->get('/items'); }
public function test_empty() { $this->get('/items'); }
""")
        self.git("add", ".")
        self.git("commit", "-qm", "existing cases")
        file = self.root / path
        file.write_text("public function test_more() { $this->get('/items'); }\n" + file.read_text())
        result = self.check()
        self.assertNotEqual(0, result.returncode)
        self.assertIn("::test_more:", result.stdout)
        self.assertNotIn("::test_empty:", result.stdout)

    def test_provider_requires_review_even_for_single_method(self):
        self.integration("Index.php", """
#[DataProvider('cases')]
public function test_index() { $this->get('/items'); }
""")
        self.assertNotEqual(0, self.check().returncode)

    def test_untracked_page_test_propagates_compiler_status(self):
        compiler = self.root / "frontend/node_modules/.bin/tsc"
        compiler.parent.mkdir(parents=True)
        (self.root / "frontend/page.test.tsx").touch()
        compiler.write_text('#!/bin/sh\ntest "$1" = "--noEmit" || exit 1\nexit 2\n')
        compiler.chmod(0o755)
        self.assertEqual(2, self.check().returncode)


if __name__ == "__main__":
    unittest.main()
