"""Hybrid retrieval: LanceDB (full-text + vector, ColBERT rerank) fused with a graph walk (graph.py interface) by RRF."""
from . import graph as G
from .corpus import build_docs, load_notes, evergreen_text
from .store import Store

RRF_K = 60
W_LANCE, W_GRAPH = 1.0, 0.5


def note_ranking(hits, exclude=()):
    """Collapse doc hits (claims belong to their source note) to a ranked list of note ids."""
    seen, out, best = set(), [], {}
    for d, s in hits:
        if d.note in exclude or d.note in seen:
            continue
        seen.add(d.note)
        out.append(d.note)
        best[d.note] = (s, d)
    return out, best


def rrf(lists):
    score = {}
    for ranked, w in lists:
        for r, nid in enumerate(ranked):
            score[nid] = score.get(nid, 0.0) + w / (RRF_K + r + 1)
    return sorted(score.items(), key=lambda kv: -kv[1])


def recall(query, k=8, store=None, kinds=("evergreen", "source-note"), exclude=(), use_graph=True, gcon=None,
           notes=None):
    store = store or Store()
    notes = notes if notes is not None else load_notes()
    docs = build_docs(notes, exclude=exclude)
    dmap = store.doc_map(docs)
    hits = store.search(query, k=60, mode="hybrid", dmap=dmap)
    lance_rank, best = note_ranking(hits, exclude)
    lists = [(lance_rank, W_LANCE)]
    graph_rank = []
    if use_graph:
        con = gcon or G.connect(exclude=tuple(exclude))
        try:
            graph_rank = [n for n in G.walk_rank(con, lance_rank) if n not in exclude]
        finally:
            if gcon is None:
                G.close(con)  # Ladybug allows one process on the file at a time
        lists.append((graph_rank, W_GRAPH))
    fused = rrf(lists)
    out = []
    for nid, sc in fused:
        kind = notes.get(nid, ("?",))[0]
        if kind not in kinds:
            continue
        fm = notes[nid][1]
        via = (["lancedb"] if nid in best else []) + (["graph"] if nid in graph_rank[:30] else [])
        out.append({"id": nid, "kind": kind, "title": fm.get("title", nid), "rrf": round(sc, 5),
                    "colbert": round(best[nid][0], 4) if nid in best else None,
                    "lance_rank": lance_rank.index(nid) + 1 if nid in lance_rank else None,
                    "graph_rank": graph_rank.index(nid) + 1 if nid in graph_rank else None, "via": via})
        if len(out) >= k:
            break
    return out


def dupcheck(title, body, store=None, exclude=(), k=5):
    """Closest evergreens by hybrid rank, with dense cosine for thresholding. Graph off by design."""
    store = store or Store()
    text = f"{title}\n\n{body}"
    hits = store.search(text, k=k * 3, partitions=("evergreen",), mode="hybrid",
                        dmap=store.doc_map(build_docs(exclude=exclude)))
    ranked, best = note_ranking(hits, exclude)
    ranked = ranked[:k]
    cos = store.cosine_to(text, ranked)
    return [{"id": i, "title": best[i][1].title, "colbert": round(best[i][0], 4), "cosine": round(cos.get(i, 0.0), 4)}
            for i in ranked]


def shadow(stem, store=None, dup_threshold=None):
    """What hybrid search would have said about an evergreen written this run (log-only)."""
    from .config import MODELS  # noqa: F401
    store = store or Store()
    notes = load_notes()
    kind, fm, body = notes[stem]
    text = evergreen_text(fm, body)
    title, prose = text.split("\n\n", 1) if "\n\n" in text else (text, "")
    dups = dupcheck(title, prose, store=store, exclude=(stem,))
    sugg = recall(text, k=8, store=store, exclude=(stem,), notes=notes)
    inputs = list(fm.get("inputs") or [])
    found = [i for i in inputs if i in {s["id"] for s in sugg}]
    # Combined gate from the Dec 1-4 shadow window (see eval/dup-gate.md):
    # cosine alone at 0.90 flagged one related extension; requiring ColBERT agreement flags none of those.
    cos_thr = dup_threshold if dup_threshold is not None else SHADOW_DUP_COSINE.get(store.key, 0.90)
    cb_thr = SHADOW_DUP_COLBERT.get(store.key, 0.82)
    flagged = [d for d in dups if (d.get("cosine") or 0) >= cos_thr and (d.get("colbert") or 0) >= cb_thr]
    return {"evergreen": stem, "model": store.key, "dup_candidates": dups[:3],
            "would_flag_duplicate": bool(flagged), "dup_threshold": cos_thr, "dup_colbert_threshold": cb_thr,
            "dup_rule": "cosine >= 0.90 and colbert >= 0.82",
            "suggested_inputs": [{"id": s["id"], "kind": s["kind"], "via": s["via"]} for s in sugg],
            "actual_inputs": inputs, "actual_inputs_in_suggestions": found}


# Set from the labeled near-duplicate pairs (eval). Overridden per model after evaluation.
SHADOW_DUP_COSINE = {"nomic": 0.90, "potion": 0.90}
SHADOW_DUP_COLBERT = {"nomic": 0.82, "potion": 0.82}
