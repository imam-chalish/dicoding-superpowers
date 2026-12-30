"""List changed branches and test evidence, review PHPUnit coverage and check TypeScript."""
import argparse
from pathlib import Path
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def changed_files(start):
    tracked = git("diff", "--no-renames", "--name-only", "-z", start, "--")
    new = git("ls-files", "-z", "--others", "--exclude-standard")
    return sorted({Path(name) for name in (tracked + new).split("\0") if name})


REQUEST = re.compile(r"->(get|post|put|patch|delete)(?:Json)?\s*\(\s*([^\n]+)")
METHOD = re.compile(r"^[ \t]*(?:(?:public|protected|private|final|static)\s+)+function\s+(\w+)\s*\(", re.M)


def endpoint(path, verb, argument):
    # Resolve common URL forms only. Helper names are local to their class.
    literal = re.match(r"""(route\s*\(\s*)?(['"])(.+?)\2""", argument)
    if literal:
        target = literal[3].split("?")[0]
        target = re.sub(r"/(?:\d+|\{?\$\w+\}?)(?=/|$)", "/{id}", target)
        return f"{verb.upper()} {target}"
    helper = re.match(r"(?:self::|\$this->)(\w+)", argument)
    if helper:
        return f"{verb.upper()} {path}:{helper[1]}"
    return None


def changed_lines(start, path):
    if not git("ls-files", "--", str(path)):
        return None
    diff = git("diff", "--unified=0", start, "--", str(path))
    ranges = re.findall(r"^@@ .*?\+(\d+)(?:,(\d+))? @@", diff, re.M)
    return [range(int(line), int(line) + max(1, int(count or 1))) for line, count in ranges]


def php_methods(path, start):
    changes = changed_lines(start, path)
    source = path.read_text()
    methods = list(METHOD.finditer(source))
    for index, method in enumerate(methods):
        annotations = source[:method.start()].rsplit("}", 1)[-1]
        end = methods[index + 1].start() if index + 1 < len(methods) else len(source)
        body = source[method.end():end]
        line = source.count("\n", 0, method.start()) + 1
        first = line - annotations.count("\n")
        last = source.count("\n", 0, end) + int(end == len(source))
        touched = changes is None or any(r.start <= last and r.stop > first for r in changes)
        yield method[1], line, annotations, body, touched


def is_test(name, annotations):
    return name.startswith("test") or re.search(r"@test\b|#\[.*?\bTest\b", annotations)


def test_methods(path, start):
    for method in php_methods(path, start):
        name, _, annotations, _, _ = method
        if is_test(name, annotations):
            yield method


# Prefer the declared outcome over words in the input (e.g. "when_invalid_then_saves_draft").
REJECTION = re.compile(
    r"^(rejects?|fails?|failure|throws?|denies|error|invalid|refuses?|prevents?|returns?_(?:error|failure|false))(_|$)"
)
SUCCESS = re.compile(
    r"^(succeeds?|success|successful|accepts?|creates?|saves?|updates?|returns?|stores?|persists?|"
    r"allows?|removes?|deletes?|records?|exposes?)(_|$)"
)


def unit_outcome(name, body):
    normalized = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower().removeprefix("test_")
    group, _, outcome = normalized.partition("_then_")
    group, when, _ = group.partition("_when_")
    if not outcome and not when:
        group, _, outcome = group.rpartition("_")
    if not group:
        return None
    if REJECTION.match(outcome) or re.search(r"->expectException\w*\s*\(", body):
        return group, "rejection"
    if SUCCESS.match(outcome):
        return group, "success"
    return None


def check_unit_order(paths, start):
    for path in paths:
        if "UnitTests" not in path.parts or path.suffix != ".php" or not path.is_file():
            continue
        successes = {}
        for name, line, _, body, touched in test_methods(path, start):
            case = unit_outcome(name, body)
            if not case:
                continue
            group, outcome = case
            if outcome == "success":
                if touched or group not in successes:
                    successes[group] = name, line, touched
            elif group in successes:
                earlier, position, changed = successes[group]
                if touched or changed:
                    print(f"WARNING {path}:{line} {name} may belong before {earlier} "
                          f"(line {position}). Check rejection before success for {group}.", flush=True)


ASSERTION = re.compile(r"(?:self::|static::|\$this->)assert\w+\s*\([^;]*;", re.S)
GATEWAY_READ = re.compile(r"\b\w*Gateway(?:\s*::class\s*\))?\s*->\s*\w+\s*\(", re.I)
REPOSITORY_WRITE = re.compile(r"\b\w*Repository\s*->\s*(?:save|persist|store)\s*\(", re.I)


def asserts_gateway_result(body, assertions):
    for assertion in assertions:
        if GATEWAY_READ.search(assertion.group()):
            return True
        for assignment in re.finditer(r"(\$\w+)\s*=\s*([^;]+);", body[:assertion.start()]):
            variable, expression = assignment.groups()
            if GATEWAY_READ.search(expression) and re.search(re.escape(variable) + r"\b", assertion.group()):
                return True
    return False


def single_literal_case(body):
    # Collapse nested literal arrays before looking for a top-level separator.
    match = re.search(r"\breturn\s*\[(.*?)\]\s*;", body, re.S)
    if not match:
        return False
    items = re.sub(r"""(['"])(?:\\.|(?!\1).)*\1""", "value", match[1])
    if "..." in items or "//" in items or "/*" in items:
        return False
    while re.search(r"\[[^\[\]]*\]", items):
        items = re.sub(r"\[[^\[\]]*\]", "row", items)
    return bool(re.fullmatch(r"\s*(?:\w+\s*=>\s*)?row\s*,?\s*", items))


def check_test_quality(paths, start):
    for path in paths:
        if path.suffix != ".php" or not path.is_file() or not {"UnitTests", "IntegrationTests"}.intersection(path.parts):
            continue
        methods = list(php_methods(path, start))
        providers = set()
        for name, line, annotations, body, touched in methods:
            if not is_test(name, annotations):
                continue
            providers.update(re.findall(r"""(?:@dataProvider\s+|\bDataProvider\(\s*['"])(\w+)""", annotations))
            if not touched:
                continue
            assertions = list(ASSERTION.finditer(body))
            write = REPOSITORY_WRITE.search(body)
            if write and assertions and assertions[0].start() < write.start():
                print(f"WARNING {path}:{line} {name}: assertion before repository write. Check action order.")
            if "IntegrationTests" in path.parts and REQUEST.search(body) and asserts_gateway_result(body, assertions):
                print(f"WARNING {path}:{line} {name}: Gateway result asserted in HTTP test. Check test ownership.")

        for name, line, _, body, touched in methods:
            if touched and name in providers and single_literal_case(body):
                print(f"WARNING {path}:{line} {name}: single-case provider. Consider an inline example.")


def integration_cases(path, start):
    for name, _, annotations, body, touched in test_methods(path, start):
        requests = [endpoint(path, *match.groups()) for match in REQUEST.finditer(body)]
        provider = re.search(r"@dataProvider\b|\bDataProvider(?:External)?\b", annotations)
        yield f"{path}::{name}", requests, bool(provider), touched


def check_integration(paths, start, reasons):
    seen = {}
    pending = []
    cases = []
    for path in paths:
        if "IntegrationTests" not in path.parts or path.suffix != ".php" or not path.is_file():
            continue
        file_cases = list(integration_cases(path, start))
        cases.extend((*case, len(file_cases)) for case in file_cases)

    # Index unchanged cases first so a new test above an older one gets the review.
    for key, requests, provider, touched, count in sorted(cases, key=lambda case: case[3]):
        flags = []
        if provider:
            flags.append("data provider")
        if (not requests or None in requests) and (count > 1 or len(requests) > 1):
            flags.append("verify unresolved routes")
        for request in filter(None, requests):
            first = seen.setdefault(request, key)
            if first != key or requests.count(request) > 1:
                flags.append(f"{request} repeated (first: {first})")
        if not touched or not flags:
            continue
        reason = reasons.pop(key, "").strip()
        if reason:
            print(f"RETAINED {key}: {reason}", flush=True)
        else:
            pending.append(key)
            print(f"REVIEW {key}: {', '.join(dict.fromkeys(flags))}", flush=True)
    if reasons:
        print("Unmatched reasons:", *reasons, file=sys.stderr)
    if pending:
        print("Merge redundant coverage or pass --reason 'path::method=specific evidence'.", file=sys.stderr)
    return not pending and not reasons


SOURCE_EXTENSIONS = {".php", ".js", ".jsx", ".ts", ".tsx"}
UI_TEST = re.compile(r"\.(test|spec)\.[jt]sx?$")
CONDITION = re.compile(
    r"\b(?:if|elseif|switch|match)\s*\(|\b(?:else|case)\b|\bdefault\s*(?::|=>)|\?\?|(?<!\w)\?:|\s\?(?:\s|$)|&&|\|\|"
)
CHECK = re.compile(r"\b(?:assert\w*|expect\w*|should(?:Have)?Be\w*)\s*\(")
CASE = re.compile(r"\b(?:test\w*|it|describe|DataProvider)\s*[.(]|@dataProvider\b|=>\s*\[")
HUNK = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def diff_lines(start, path):
    """Yield old locations for removals and current locations for additions."""
    patch = git("diff", "--no-color", "--no-ext-diff", "--no-renames", "-U0",
                "--inter-hunk-context=0", start, "--", str(path))
    if not patch and path.is_file():  # An untracked file has no Git patch.
        for number, line in enumerate(path.read_text().splitlines(), 1):
            yield "+", number, line
        return
    old = new = None
    for line in patch.splitlines():
        hunk = HUNK.match(line)
        if hunk:
            old, new = map(int, hunk.groups())
        elif old is not None and line.startswith("-"):
            yield "-", old, line[1:]
            old += 1
        elif new is not None and line.startswith("+"):
            yield "+", new, line[1:]
            new += 1


def ui_review_targets(path, code):
    """Locate common single-line candidates. The checkout's guidelines decide each case."""
    if path.name.endswith(".hooks.ts") and re.match(r"export (type|interface) \w+", code):
        yield "UI-TYPE"
    if path.suffix not in {".tsx", ".jsx"}:
        return
    if re.match(r"(?:export )?(?:type|interface) \w+", code):
        yield "UI-TYPE"
    if re.search(r"<(?:p|span|label|h[1-6])(?:\s|>)", code):
        yield "UI-TEXT"
    icons = re.match(r"""import\s*{([^}]+)}\s*from ['"]lucide-react['"]""", code)
    if icons and any(not name.strip().endswith("Icon") for name in icons[1].split(",") if name.strip()):
        yield "UI-ICON"
    if re.search(r"-\[|className=\{(?!\s*cn\()[^}]*(?:\?(?![?.])|&&)", code):
        yield "UI-STYLE"


def list_review_targets(paths, start, removals_only=False):
    """Point reviewers to decisions and evidence, without guessing semantic defects."""
    found = set()
    for path in paths:
        if path.suffix not in SOURCE_EXTENSIONS or path.is_symlink():
            continue
        is_test_file = (UI_TEST.search(path.name) or path.name.endswith("Test.php")
                        or "tests" in path.parts or "__tests__" in path.parts)
        if removals_only and not is_test_file:
            continue
        targets = {"BRANCH": [], "CASE": [], "ASSERT": [], "REMOVED": []}
        for sign, number, source in diff_lines(start, path):
            code = source.strip()
            if not code or code.startswith(("//", "/*", "*")):
                continue
            if sign == "-":
                # Include fixture values and multiline assertions, even when the test name survives.
                if is_test_file and code.strip("(){}[],; "):
                    targets["REMOVED"].append(number)
            elif not removals_only:
                if is_test_file:
                    if CASE.search(code):
                        targets["CASE"].append(number)
                    if CHECK.search(code):
                        targets["ASSERT"].append(number)
                else:
                    if CONDITION.search(code):
                        targets["BRANCH"].append(number)
                    for label in ui_review_targets(path, code):
                        targets.setdefault(label, []).append(number)

        for label, lines in targets.items():
            if label.startswith("UI-"):
                found.update(f"{label} {path}:{line}" for line in lines)
            elif lines:
                found.add(label)
                previous = f" (old lines at {start[:12]})" if label == "REMOVED" else ""
                print(f"{label} {path}:{','.join(map(str, lines))}{previous}", flush=True)
    return found


def list_ui_tests(paths):
    for path in paths:
        if not path.is_file() or not UI_TEST.search(path.name):
            continue
        print(f"Inspect rejection order and distinct coverage in {path}:")
        for number, line in enumerate(path.read_text().splitlines(), 1):
            if re.match(r"\s*(?:describe|it|test)\s*[.(]", line):
                print(f"  {number} {line.strip()[:120]}")


def check_types():
    compiler = Path("frontend/node_modules/.bin/tsc")
    if not compiler.is_file():
        sys.exit("Missing frontend/node_modules/.bin/tsc. Install frontend dependencies first.")
    result = subprocess.run(
        [str(compiler.absolute()), "--noEmit", "--pretty", "false"], cwd="frontend"
    )
    if result.returncode:
        print("TypeScript failed. Compare diagnostics with the base before attributing errors.", file=sys.stderr)
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="PR parent ref or SHA. Use HEAD for local changes only.")
    parser.add_argument("--previous", help="Also inspect tests removed since this earlier PR revision.")
    parser.add_argument("--reason", action="append", default=[], metavar="REVIEW_KEY=EVIDENCE")
    args = parser.parse_args()
    reasons = {}
    for entry in args.reason:
        key, separator, reason = entry.partition("=")
        if not separator or not reason.strip() or key in reasons:
            parser.error("Provide one nonempty reason per reviewed case.")
        reasons[key] = reason
    if Path(git("rev-parse", "--show-toplevel").strip()) != Path.cwd():
        parser.error("Run from the project root.")
    start = git("merge-base", "HEAD", args.base).strip()
    paths = changed_files(start)
    targets = list_review_targets(paths, start)
    if args.previous:
        try:
            previous = git("rev-parse", "--verify", "--end-of-options", args.previous + "^{commit}").strip()
        except subprocess.CalledProcessError:
            parser.error("Cannot resolve --previous to a commit")
        if previous != start:
            targets.update(list_review_targets(changed_files(previous), previous, removals_only=True))
    pending_ui = False
    for key in sorted(target for target in targets if target.startswith("UI-")):
        evidence = reasons.pop(key, "").strip()
        if evidence:
            print(f"RETAINED {key}: {evidence}")
        else:
            print(f"REVIEW {key}")
            pending_ui = True
    if pending_ui:
        print("Check each UI location against the guideline. Fix violations or supply "
              "--reason 'UI-KIND path:line=specific evidence' for each justified exception.", file=sys.stderr)
    if targets.intersection({"BRANCH", "ASSERT", "CASE", "REMOVED"}):
        if "REMOVED" in targets:
            print("Trace removed guarantees to surviving assertions before dropping coverage.")
        print("Check a plausible regression against the intended assertion with check_regression.py "
              "in an isolated copy or cite equivalent failure evidence. This scan did not run tests.")
    list_ui_tests(paths)
    check_unit_order(paths, start)
    check_test_quality(paths, start)
    reviewed = check_integration(paths, start, reasons)
    typescript = any(
        p.parts[0] == "frontend" and (p.suffix in {".ts", ".tsx"} or p.name.startswith("tsconfig"))
        for p in paths
    )
    if typescript:
        status = check_types()
        if status:
            return status
    else:
        print("No frontend TypeScript changes detected.")
    return 0 if reviewed and not pending_ui else 1


if __name__ == "__main__":
    sys.exit(main())
