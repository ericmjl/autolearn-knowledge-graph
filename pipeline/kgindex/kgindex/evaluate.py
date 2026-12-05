"""Compare embedding models on (1) link recall and (2) the labeled near-duplicate pairs."""
import json
import math
import random
import time

from . import graph as G
from .corpus import load_notes, evergreen_text, build_docs
from .retrieve import note_ranking, recall
from .store import Store


def _cos(a, b):
    na = math.sqrt(sum(x * x for x in a)) or 1.0
    nb = math.sqrt(sum(x * x for x in b)) or 1.0
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def auc(pos, neg):
    if not pos or not neg:
        return None
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def link_recall(store, notes, configs=("fts", "vector", "hybrid", "hybrid+graph"), limit=None):
    """For each evergreen with evergreen inputs: query with its text (itself hidden) and check
    whether its evergreen inputs come back in the top 5 / 10 evergreens."""
    cases = [(st, [i for i in fm.get("inputs") or [] if not i.startswith("notes-on-") and i in notes])
             for st, (kind, fm, body) in notes.items() if kind == "evergreen"]
    cases = [c for c in cases if c[1]]
    if limit:
        cases = cases[:limit]
    res = {c: {"hit5": 0, "hit10": 0, "n": 0, "mrr": 0.0} for c in configs}
    t0 = time.time()
    dmap_all = store.doc_map(build_docs(notes))
    for st, ins in cases:
        q = evergreen_text(notes[st][1], notes[st][2])
        dmap = {s: d for s, d in dmap_all.items() if d.note != st}
        for c in configs:
            if c == "hybrid+graph":
                ranked = [r["id"] for r in recall(q, k=10, store=store, kinds=("evergreen",), exclude=(st,), notes=notes)]
            else:
                hits = store.search(q, k=40, partitions=("evergreen",), mode=c.split("+")[0], dmap=dmap)
                ranked, _ = note_ranking(hits, exclude=(st,))
            for i in ins:
                res[c]["n"] += 1
                if i in ranked[:5]:
                    res[c]["hit5"] += 1
                if i in ranked[:10]:
                    res[c]["hit10"] += 1
                if i in ranked[:10]:
                    res[c]["mrr"] += 1.0 / (ranked.index(i) + 1)
    for c in configs:
        n = res[c]["n"] or 1
        res[c] = {"recall@5": round(res[c]["hit5"] / n, 3), "recall@10": round(res[c]["hit10"] / n, 3),
                  "mrr@10": round(res[c]["mrr"] / n, 3), "pairs": res[c]["n"]}
    return {"cases": len(cases), "results": res, "seconds": round(time.time() - t0, 1)}


def dup_pairs(store, notes, labeled_path, n_random=200, seed=7):
    rows = [json.loads(l) for l in open(labeled_path)]
    rows = [r for r in rows if r.get("label") in ("duplicate", "related", "different") and r["a"] in notes and r["b"] in notes]
    vec = store.doc_vectors("evergreen")
    ev = sorted(vec)
    rnd = random.Random(seed)
    labeled = {(r["a"], r["b"]) for r in rows} | {(r["b"], r["a"]) for r in rows}
    rand_pairs = []
    while len(rand_pairs) < n_random:
        a, b = rnd.sample(ev, 2)
        if (a, b) not in labeled:
            rand_pairs.append((a, b))
    cos = lambda a, b: _cos(vec[a], vec[b]) if a in vec and b in vec else None
    dup = [cos(r["a"], r["b"]) for r in rows if r["label"] == "duplicate"]
    rel = [cos(r["a"], r["b"]) for r in rows if r["label"] == "related"]
    dif = [cos(r["a"], r["b"]) for r in rows if r["label"] == "different"]
    rnd_c = [cos(a, b) for a, b in rand_pairs]
    # partner rank: query with A (A hidden), where does B land among evergreens (hybrid)?
    ranks = []
    dmap_all = store.doc_map(build_docs(notes))
    for r in rows:
        if r["label"] == "different":
            continue
        for a, b in ((r["a"], r["b"]), (r["b"], r["a"])):
            dmap = {s: d for s, d in dmap_all.items() if d.note != a}
            hits = store.search(evergreen_text(notes[a][1], notes[a][2]), k=20, partitions=("evergreen",), dmap=dmap)
            ranked, _ = note_ranking(hits, exclude=(a,))
            ranks.append(ranked.index(b) + 1 if b in ranked else 99)
    # best cosine threshold for "duplicate" vs everything else (F1)
    scored = [(c, 1) for c in dup] + [(c, 0) for c in rel + dif + rnd_c]
    best = (0, None)
    for t in sorted({round(c, 3) for c, _ in scored}):
        tp = sum(1 for c, y in scored if c >= t and y)
        fp = sum(1 for c, y in scored if c >= t and not y)
        fn = sum(1 for c, y in scored if c < t and y)
        f1 = 2 * tp / (2 * tp + fp + fn) if tp else 0
        if f1 > best[0]:
            best = (round(f1, 3), t, tp, fp, fn)
    mean = lambda xs: round(sum(xs) / len(xs), 3) if xs else None
    return {"labels": {"duplicate": len(dup), "related": len(rel), "different": len(dif), "random_negatives": len(rnd_c)},
            "mean_cosine": {"duplicate": mean(dup), "related": mean(rel), "different": mean(dif), "random": mean(rnd_c)},
            "auc_duplicate_vs_rest": round(auc(dup, rel + dif + rnd_c) or 0, 3),
            "auc_dup_or_related_vs_random": round(auc(dup + rel, rnd_c) or 0, 3),
            "partner_hit@1": round(sum(1 for x in ranks if x == 1) / len(ranks), 3) if ranks else None,
            "partner_hit@3": round(sum(1 for x in ranks if x <= 3) / len(ranks), 3) if ranks else None,
            "best_f1_threshold": {"f1": best[0], "cosine": best[1], "tp_fp_fn": best[2:]} if best[1] else None}
