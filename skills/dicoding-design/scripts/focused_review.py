"""Prepare and check private design reviews against local files and a Git base."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


WORKFLOW_VERSION = 3


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def digest(path):
    require(path.is_file(), f"missing file: {path}")
    data = path.read_bytes()
    require(data.strip(), f"empty file: {path}")
    return hashlib.sha256(data).hexdigest()


def resolve_base(repo, base):
    require(repo and nonempty(base), "provide --repo CHECKOUT and --base TARGET_REF")
    result = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--verify", "--end-of-options", f"{base}^{{commit}}"],
        capture_output=True, text=True, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
    )
    require(result.returncode == 0, f"cannot resolve base {base} in {repo}")
    return result.stdout.strip()


def check_review(record, stage, sha256):
    require(isinstance(record, dict), "expected a review object")
    version = record.get("workflow_version")
    require(type(version) is int and version == WORKFLOW_VERSION,
            f"workflow v{WORKFLOW_VERSION} review required, repeat both review steps")
    require(record.get("stage") == stage, "wrong stage")
    require(record.get("sha256") == sha256, "document changed since review")
    for key in ("agent_id", "model", "effort", "base_commit"):
        require(nonempty(record.get(key)), f"missing {key}")
    require(record.get("independent") is True, "independent review required")
    for step, fields in (
        ("before", ("approach", "precedent", "assumptions")),
        ("after", ("comparison", "change_impact")),
    ):
        evidence = record.get(step)
        require(isinstance(evidence, dict), f"missing {step} evidence")
        for field in fields:
            require(nonempty(evidence.get(field)), f"missing {step}.{field}")

    revisions = record["after"].get("revisions")
    require(isinstance(revisions, list), "expected after.revisions, use [] when no decision changed")
    for index, revision in enumerate(revisions, 1):
        require(isinstance(revision, dict), f"invalid decision revision {index}")
        for key in ("initial", "revised", "evidence", "impact"):
            require(nonempty(revision.get(key)), f"decision revision {index} missing {key}")
        require(revision["initial"].strip() != revision["revised"].strip(),
                f"decision revision {index} repeats the initial choice")

    items = record.get("findings")
    require(isinstance(items, list), "expected a findings list")
    for index, item in enumerate(items, 1):
        require(isinstance(item, dict), f"invalid finding {index}")
        for key in ("issue", "source", "change", "reason"):
            require(nonempty(item.get(key)), f"finding {index} missing {key}")
        require(item.get("decision") in ("fixed", "declined"),
                f"unresolved finding {index}")


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "validate"])
    parser.add_argument("stage", choices=["design", "roadmap", "plan"])
    parser.add_argument("document", type=Path)
    parser.add_argument("--repo", type=Path, help="application checkout")
    parser.add_argument("--base", help="current target ref or explicitly pinned revision")
    parser.add_argument("--input", type=Path, action="append", default=[],
                        help="local prerequisite document, repeat for each current input")
    args = parser.parse_args()
    doc = args.document.resolve(strict=True)
    sha256 = digest(doc)
    report = doc.parent / ".reviews" / (doc.name + ".json")
    inputs = {os.path.relpath(path, doc.parent): digest(path) for path in args.input}
    if args.action == "prepare":
        base = resolve_base(args.repo, args.base)
        print(json.dumps(dict(workflow_version=WORKFLOW_VERSION, stage=args.stage,
                              sha256=sha256, base_commit=base, inputs=inputs)))
        print(report)
        return

    record = json.loads(report.read_text(encoding="utf-8"))
    check_review(record, args.stage, sha256)
    base = resolve_base(args.repo, args.base)
    require(record["base_commit"] == base,
            f"base changed from {record['base_commit']} to {base}, check affected decisions")
    reviewed = record.get("inputs")
    require(isinstance(reviewed, dict), "expected an inputs object")
    changed = sorted(name for name in inputs.keys() | reviewed.keys()
                     if name not in inputs or inputs[name] != reviewed.get(name))
    require(not changed, f"review inputs changed or missing, check --input: {', '.join(changed)}")
    print(f"PASS {record['model']} {record['effort']} | {len(record['findings'])} findings | {report}")


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as exc:
        sys.exit(f"REVIEW PENDING: {exc}")
