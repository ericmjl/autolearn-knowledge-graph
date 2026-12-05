"""One-commit typed-link backfill over evergreen-to-evergreen input edges.

Judges each pair with the nightly-lint Inkling judge (verbatim quotes; contradicts/supersedes
must agree in both orders). Writes proposals incrementally so a killed run can resume.
Applies surviving typed links only. Does not set status marks and never deletes notes.
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

from kgindex.corpus import load_notes
from kgindex.lint import Judge, _add_link

OUT = os.path.join(os.environ.get("KG_BASE", os.path.expanduser("~/autolearn-knowledge-graph")),
                   "knowledge-graph", "data", "link-proposals.jsonl")
CONCURRENCY = 3


def candidate_pairs(notes):
    pairs = []
    seen = set()
    for stem, (kind, fm, body) in notes.items():
        if kind != "evergreen":
            continue
        for inp in fm.get("inputs") or []:
            if inp.startswith("notes-on-") or inp == stem or inp not in notes:
                continue
            if notes[inp][0] != "evergreen":
                continue
            key = frozenset((stem, inp))
            if key in seen:
                continue
            seen.add(key)
            pairs.append((stem, inp))
    return pairs


def done_pairs(path):
    done = set()
    if not os.path.exists(path):
        return done
    for line in open(path, encoding="utf-8"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        a, b = r.get("a"), r.get("b")
        if a and b:
            done.add(frozenset((a, b)))
    return done


def main():
    notes = load_notes()
    pairs = candidate_pairs(notes)
    done = done_pairs(OUT)
    todo = [(a, b) for a, b in pairs if frozenset((a, b)) not in done]
    print(json.dumps({"pairs": len(pairs), "already": len(pairs) - len(todo), "todo": len(todo)}), flush=True)
    judge = Judge(notes, time.time() + 6 * 3600, max_judgments=10_000)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)

    def work(pair):
        a, b = pair
        return a, b, judge.judge(a, b)

    with ThreadPoolExecutor(CONCURRENCY) as ex, open(OUT, "a", encoding="utf-8") as f:
        futs = [ex.submit(work, p) for p in todo]
        n = 0
        for fut in as_completed(futs):
            a, b, v = fut.result()
            checks = v.get("checks") or {}
            rel = v.get("relation")
            quotes = bool(checks.get("quotes"))
            two = checks.get("two_order")
            apply = False
            if rel in ("supports", "extends") and quotes:
                apply = True
            elif rel in ("contradicts", "supersedes") and quotes and two is True:
                apply = True
            rec = {
                "a": a, "b": b, "relation": rel, "src": v.get("src"), "dst": v.get("dst"),
                "reason": v.get("reason"), "checks": checks, "apply": apply,
                "error": v.get("error"),
            }
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            n += 1
            if n % 10 == 0 or n == len(todo):
                print(json.dumps({"judged_this_run": n, "of": len(todo), "last": rel}), flush=True)


if __name__ == "__main__":
    main()
