"""Check one plausible regression in a separate disposable copy using a focused test."""
import argparse
from pathlib import Path
import re
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matching_file(root, relative):
    require(not relative.is_absolute() and ".." not in relative.parts, "use project-relative paths")
    path = root / relative
    require(path.resolve() == path and path.is_file(), f"expected a regular file in the copy: {relative}")
    require(path.stat().st_nlink == 1 and not path.samefile(relative), f"refusing shared file: {relative}")
    require(path.read_bytes() == relative.read_bytes(), f"copy differs from checkout: {relative}")
    return path


def run_test(args, stage):
    result = subprocess.run(args.command, cwd=args.copy, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, errors="replace")
    print(f"{stage} (exit {result.returncode})\n{result.stdout}", flush=True)
    output = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout)
    lines = output.splitlines()
    statuses = [i for i, line in enumerate(lines) if args.pass_mark in line or args.fail_mark in line]
    require(len(statuses) == 1, f"{stage}: expected exactly one test status")
    index = statuses[0]
    status = lines[index]
    require(args.case in status, f"{stage}: unexpected test case")
    passed = args.pass_mark in status
    failed = args.fail_mark in status
    if result.returncode == 0:
        require(passed and not failed and args.assertion not in output, f"{stage}: expected a named pass")
        return True
    require(stage == "changed" and result.returncode == 1, f"{stage}: unexpected runner status")
    diagnostic = any(args.assertion in line for line in lines[index + 1:])
    require(failed and not passed and diagnostic, "expected case and assertion did not fail together")
    return False


def check(args):
    checkout = Path.cwd()
    root = args.copy.resolve()
    require(not root.is_relative_to(checkout) and not checkout.is_relative_to(root),
            "provide a disposable copy outside the checkout")
    source = matching_file(root, args.source)
    test = matching_file(root, args.test)
    require(source != test, "only change production code")
    original = source.read_bytes()
    before, after = (value.encode() for value in args.replace)
    require(before.strip() and before != after and original.count(before) == 1,
            "replace exactly one distinct, nonempty source fragment")
    changed = original.replace(before, after, 1)
    run_test(args, "baseline")
    matching_file(root, args.source)
    matching_file(root, args.test)
    try:
        source.write_bytes(changed)
        survived = run_test(args, "changed")
    finally:
        require(source.resolve() == source and source.stat().st_nlink == 1 and source.read_bytes() == changed,
                "source changed during the run, discard the disposable copy")
        source.write_bytes(original)
    run_test(args, "restored")
    matching_file(root, args.source)
    matching_file(root, args.test)
    if survived:
        print(f"SURVIVED {args.case} passed with the regression")
        return 1
    print(f"DETECTED {args.case} failed with {args.assertion}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--copy", required=True, type=Path, help="isolated copy with its own test environment")
    parser.add_argument("--source", required=True, type=Path, help="relative production file")
    parser.add_argument("--test", required=True, type=Path, help="relative test file")
    parser.add_argument("--replace", nargs=2, required=True, metavar=("OLD", "NEW"))
    parser.add_argument("--case", required=True, help="unique test name in verbose output")
    parser.add_argument("--pass-mark", required=True, help="literal pass marker on the case line")
    parser.add_argument("--fail-mark", required=True, help="literal failure marker on the case line")
    parser.add_argument("--assertion", required=True, help="distinctive expected assertion failure text")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- followed by a single-test command")
    args = parser.parse_args()
    require(args.command[:1] == ["--"] and len(args.command) > 1, "supply a command after --")
    args.command = args.command[1:]
    require(all(value.strip() for value in (args.case, args.pass_mark, args.fail_mark, args.assertion))
            and args.pass_mark != args.fail_mark, "provide a case, distinct markers and an assertion")
    return check(args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        print(f"INCONCLUSIVE {exc}", file=sys.stderr)
        sys.exit(2)
