"""Apply quote-checked typed links from link-proposals.jsonl. Frontmatter links only.
Does not set status marks. Never deletes notes."""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from kgindex.lint import _add_link

BASE = os.environ.get("KG_BASE", os.path.expanduser("~/autolearn-knowledge-graph"))
PROP = os.path.join(BASE, "knowledge-graph", "data", "link-proposals.jsonl")


def main():
    rows = []
    for line in open(PROP, encoding="utf-8"):
        try:
            rows.append(json.loads(line))
        except ValueError:
            continue
    applied = []
    skipped = Counter()
    notes = set()
    by_rel = Counter()
    for r in rows:
        rel = r.get("relation")
        if not r.get("apply"):
            skipped[rel or "none"] += 1
            continue
        if rel not in ("supports", "extends", "contradicts", "supersedes"):
            skipped[rel or "none"] += 1
            continue
        src, dst = r.get("src"), r.get("dst")
        if not src or not dst or src == dst:
            skipped["bad_endpoint"] += 1
            continue
        # Link lives on the evergreen that does the relation.
        src_path = os.path.join(BASE, "evergreen", src + ".md")
        if not os.path.exists(src_path):
            skipped["src_not_evergreen"] += 1
            continue
        if _add_link(src, dst, rel, r.get("reason") or ""):
            applied.append({"src": src, "to": dst, "rel": rel})
            notes.add(src)
            by_rel[rel] += 1
        else:
            skipped["already_or_invalid"] += 1
    print(json.dumps({
        "proposals": len(rows),
        "links_written": len(applied),
        "notes_touched": len(notes),
        "by_rel": dict(by_rel),
        "skipped": dict(skipped),
    }, indent=1))


if __name__ == "__main__":
    main()
