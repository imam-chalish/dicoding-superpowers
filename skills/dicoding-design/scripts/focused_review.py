"""Prepare and check local review records. No network or agent calls."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def check(record, stage, digest):
    require(isinstance(record, dict) and record.get("stage") == stage, "wrong stage")
    require(record.get("sha256") == digest, "document changed since review")
    for key in ("agent_id", "model", "effort", "evidence"):
        require(nonempty(record.get(key)), f"missing {key}")
    require(record.get("independent") is True, "independent review required")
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
    args = parser.parse_args()
    doc = args.document.resolve(strict=True)
    data = doc.read_bytes()
    require(data.strip(), "empty document")
    digest = hashlib.sha256(data).hexdigest()
    report = doc.parent / ".reviews" / (doc.name + ".json")
    print(f"{args.stage} {digest}  {report}")
    if args.action == "prepare":
        return
    record = json.loads(report.read_text(encoding="utf-8"))
    check(record, args.stage, digest)
    print(f"PASS {record['model']} {record['effort']} | {len(record['findings'])} findings")


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as exc:
        sys.exit(f"REVIEW PENDING: {exc}")
