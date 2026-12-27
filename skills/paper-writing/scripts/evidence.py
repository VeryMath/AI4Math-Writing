import argparse
from hashlib import sha256
import json
from pathlib import Path, PureWindowsPath
import re
import sys


def unique(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError(f"Duplicate field {key}")
        record[key] = value
    return record


def text(record, key):
    if not isinstance(record.get(key), str) or not record[key].strip():
        raise ValueError(f"Missing {key}")
    return record[key]


def read(raw):
    data = json.loads(raw, object_pairs_hook=unique)
    if data.get("schema") != "verymath-evidence-v1" or not text(data, "revision"):
        raise ValueError("Unrecognized evidence schema")
    if not isinstance(data.get("claims"), list) or not data["claims"]:
        raise ValueError("No claims")
    seen = set()
    for row in data["claims"]:
        for field in ("id", "statement", "assumptions", "judgment", "limits"):
            text(row, field)
        if row["id"] in seen or row["judgment"] not in ("open", "supported", "refuted"):
            raise ValueError("Duplicate claim or invalid judgment")
        seen.add(row["id"])
        if not isinstance(row["evidence"], list):
            raise ValueError("Expected a list of evidence")
    return data


def check_source(root, source):
    name = text(source, "path")
    if (not Path(name).parts or Path(name).is_absolute() or PureWindowsPath(name).drive
            or ".." in Path(name).parts or "\\" in name):
        raise ValueError("Expected a relative source path")
    path = root
    for part in Path(name).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Evidence must not traverse a symbolic link")
    if not re.fullmatch("[a-f0-9]{64}", text(source, "sha256")):
        raise ValueError("Invalid SHA-256")
    if not path.is_file():
        return "missing_source"
    if sha256(path.read_bytes()).hexdigest() != source["sha256"]:
        return "changed_source"
    return ""


def limits(ledger, root, previous=None):
    earlier = {c["id"]: c for c in previous["claims"]} if previous else {}
    rows = []
    for row in ledger["claims"]:
        key = row["id"]
        prior = earlier.get(key)
        flags = set()
        if row.get("issues") or ("review_status" in row and row["review_status"] != "approved"):
            flags.add("pending_review")
        if prior and prior != row:
            if previous["revision"] == ledger["revision"]:
                raise ValueError("A changed claim needs a distinct revision")
            flags.add("changed_assumptions" if prior["assumptions"] != row["assumptions"]
                      else "changed_claim_or_evidence")
        if not row["evidence"]:
            flags.add("missing_evidence")
        for source in row["evidence"]:
            kind = text(source, "kind")
            text(source, "scope")
            text(source, "locator")
            issue = check_source(root, source)
            if issue:
                flags.add(issue)
            if kind == "counterexample":
                flags.add("counterexample")
            expected = {"computation": "tested", "proof": "reviewed", "citation": "checked",
                        "counterexample": "checked", "formal": "checked"}
            if kind == "question":
                flags.add("open")
                continue
            if kind not in expected:
                raise ValueError(f"Unknown evidence kind {kind}")
            if source.get("verification") != expected[kind]:
                flags.add("unverified_" + kind)
        if row["judgment"] == "refuted":
            flags.add("refuted")
        if row["judgment"] == "open":
            flags.add("open")
        ceiling = "scoped_draft"
        if flags:
            ceiling = "report_refutation" if flags == {"counterexample", "refuted"} else "withhold"
        rows.append({"id": key, "revision": ledger["revision"], "ceiling": ceiling,
                     "sharing": row.get("sharing", "private"), "dependencies": row.get("dependencies", []),
                     "review_status": row.get("review_status", "unspecified"),
                     "flags": sorted(flags), "limits": row["limits"], "assumptions": row["assumptions"],
                     "statement": row["statement"], "evidence": row["evidence"]})
    return {"claims": rows, "removed": sorted(earlier.keys() - {row["id"] for row in rows}),
            "independent_review": "not_performed_by_this_check"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check evidence before drafting manuscript claims")
    parser.add_argument("ledger", help="Evidence JSON or - for stdin")
    parser.add_argument("--sources", required=True, type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    records = read(sys.stdin.buffer.read() if args.ledger == "-" else Path(args.ledger).read_bytes())
    previous = read(args.previous.read_bytes()) if args.previous else None
    print(json.dumps(limits(records, args.sources.resolve(strict=True), previous), indent=2, ensure_ascii=False))
