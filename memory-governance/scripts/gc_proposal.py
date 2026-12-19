#!/usr/bin/env python3
"""Propose memory GC candidates. Never deletes or edits files."""
import re
import sys
from pathlib import Path

LONG_LINE = 240
STALE_WORDS = ("已完成", "已結案", "已刪除", "不再", "到期", "expired", "closed", "done")

def main() -> int:
    if len(sys.argv) < 3:
        print("usage: gc_proposal.py MEMORY.md TOPICS_DIR")
        return 2
    resident = Path(sys.argv[1]).expanduser()
    topics_dir = Path(sys.argv[2]).expanduser()
    print("# Memory GC proposal")
    print()
    print("Proposals only. Delete, archive, or rewrite only after user approval.")
    print()
    if resident.exists():
        for i, line in enumerate(resident.read_text(encoding="utf-8").splitlines(), 1):
            text = line.strip()
            if len(text) > LONG_LINE:
                print(f"- SHRINK resident line {i} ({len(text)} chars): move detail to a topic file.")
            if any(w in text for w in STALE_WORDS):
                print(f"- REVIEW resident line {i}: may be closed or expired.")
    if topics_dir.exists():
        for p in sorted(topics_dir.rglob("*.md")):
            text = p.read_text(encoding="utf-8", errors="ignore")
            dates = re.findall(r"20\d\d-\d\d-\d\d", text)
            print(f"- KEEP/REVIEW {p} chars={len(text)} latest_date={max(dates) if dates else 'none'}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
