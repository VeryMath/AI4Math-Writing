import json
from pathlib import Path
import sys


def check(table, text):
    ids = table["comments"]
    rows = table["responses"]
    if not ids or len(set(ids)) != len(ids) or sorted(ids) != sorted(r["id"] for r in rows):
        raise ValueError("Missing, duplicate or unknown comment ID")
    pending = []
    for row in rows:
        status = row["status"]
        if status not in {"agree", "clarify", "disagree", "pending"} or not row["reply"].strip():
            raise ValueError(row["id"])
        if status == "pending":
            pending.append(row["id"])
            continue
        excerpt = row["excerpt"].strip()
        if not excerpt or text.count(excerpt) != 1:
            raise ValueError(f"Missing or ambiguous revision anchor for {row['id']}")
        print(row["id"], status, "line", text.count("\n", 0, text.index(excerpt))+1)
    return pending


if __name__ == "__main__":
    data, manuscript = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:])
    unresolved = check(json.loads(data), manuscript)
    if unresolved:
        raise SystemExit(f"Pending comments: {unresolved}")
