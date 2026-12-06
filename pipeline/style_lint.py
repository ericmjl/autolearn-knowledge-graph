#!/usr/bin/env python3
"""Log-only style lint for wiki notes (GM-10).

Flags sentences where a source, note, article, paper, study or evergreen is the subject of a verb that a person
usually does ("The new source answers the audit question directly", "the sampled note supplies the other half").
It never edits notes. It appends one JSON line per run to ~/.cache/kg-wiki/style-lint.log and prints a summary.

Usage: python3 pipeline/style_lint.py [--details]
"""
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

REPO = Path(os.environ.get("KG_BASE", str(Path.home() / "autolearn-knowledge-graph")))
LOG = Path(os.path.expanduser("~/.cache/kg-wiki/style-lint.log"))

DET = r"(?:the|a|an|this|that|its|these|those)"
MOD = r"(?:new|sampled|source|existing|other|paired|earlier|first|second)"
DOC = r"(?:source note|source|note|article|paper|study|evergreen|synthesis|report|blog post|write-up)"
VERBS = r"(?:answers?|answered|supplies|supplied|supply)"
BROAD_VERBS = VERBS[:-1] + r"|argues?|argued|insists?|warns?|admits?)"
PATTERN = re.compile(rf"\b(?:{DET}\s+)?(?:{MOD}\s+){{0,2}}{DOC}s?\s+{BROAD_VERBS}\b", re.I)
CORE = re.compile(rf"\b(?:{DET}\s+)?(?:{MOD}\s+){{0,2}}{DOC}s?\s+{VERBS}\b", re.I)


def body(text):
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    text = re.split(r"^## (?:Where it comes from|What this builds on|How it relates)\s*$", text, flags=re.M)[0]
    # Linked mentions ([[stem|the new source]]) read as plain words here, so a linked "The new source answers..." still counts.
    return re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", text)


def sentences(text):
    for par in re.split(r"\n\s*\n", text):
        if par.strip().startswith("#"):
            continue
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(\[])", par):
            yield re.sub(r"\s+", " ", s).strip()


def scan():
    flagged = {}
    total = 0
    for folder in ("evergreen", "source-notes"):
        for p in sorted((REPO / folder).glob("*.md")):
            if p.name == "index.md":
                continue
            total += 1
            hits = []
            for s in sentences(body(p.read_text(encoding="utf-8"))):
                for m in PATTERN.finditer(s):
                    hits.append({"match": m.group(0), "sentence": s[:300],
                                 "core": bool(CORE.search(m.group(0)))})
            if hits:
                flagged[f"{folder}/{p.stem}"] = hits
    return total, flagged


def main():
    total, flagged = scan()
    n_sent = sum(len(h) for h in flagged.values())
    core_notes = sum(1 for h in flagged.values() if any(x["core"] for x in h))
    summary = {"at": datetime.now().astimezone().isoformat(timespec="seconds"), "notes_scanned": total,
               "notes_flagged": len(flagged), "sentences_flagged": n_sent,
               "notes_with_core_pattern_answers_or_supplies": core_notes}
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(dict(summary, notes=sorted(flagged))) + "\n")
    print(json.dumps(summary, indent=1))
    if "--details" in sys.argv:
        for note, hits in flagged.items():
            for h in hits:
                print(f"- {note}: [{h['match']}] {h['sentence'][:220]}")


if __name__ == "__main__":
    main()
