#!/usr/bin/env python3
"""Audit resident vs topic memory size. Read-only."""
import sys
from pathlib import Path

def count(path: Path) -> int:
    try:
        return len(path.read_text(encoding="utf-8"))
    except OSError:
        return 0

def main() -> int:
    if len(sys.argv) < 3:
        print("usage: audit_memory.py MEMORY.md TOPICS_DIR")
        return 2
    resident = Path(sys.argv[1]).expanduser()
    topics_dir = Path(sys.argv[2]).expanduser()
    resident_chars = count(resident)
    topic_files = sorted(topics_dir.rglob("*.md")) if topics_dir.exists() else []
    topic_chars = sum(count(p) for p in topic_files)
    total = resident_chars + topic_chars
    saved = (topic_chars / total * 100) if total else 0
    print(f"resident_chars={resident_chars}")
    print(f"topic_chars={topic_chars}")
    print(f"topic_files={len(topic_files)}")
    print(f"resident_only_vs_all_saved_percent={saved:.1f}")
    for p in topic_files:
        print(f"{count(p)}\t{p}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
