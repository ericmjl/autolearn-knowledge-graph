"""Graph index interface. The backend is swappable; today it is llamabot's LadybugGraphStore.

Never the source of truth: the index is rebuilt from the markdown notes and graph.json. Callers use
only the functions below and never touch a backend directly:

  build()                      full rebuild of the on-disk index (inside the shared kg lock; one writer)
  sync()                       incremental update; falls back to build() on removals (same lock)
  connect(exclude=())          open a handle; `exclude` hides notes from every query (shadow, eval)
  neighbors(con, seeds, hops)  {note id: hop distance} over note links, either direction
  walk_rank(con, seeds)        graph list for RRF fusion
  typed_links(con, rel)        [(src, dst, rel)]
  shared_source_pairs(con)     [(a, b, via)] evergreen pairs citing the same source note
  supersede_chain(con, note)   [(successor, hops)] notes that supersede `note`, directly or via a chain
  query(con, text, params)     raw backend query (Cypher for Ladybug), for debugging only
  close(con)                   release the file (Ladybug allows one process at a time)

Nodes: evergreens, source notes, raw sources ("raw-<stem>"), Concepts; node names are unique ids.
Note links (walked): draws_on (evergreen -> input), supports/extends/contradicts/supersedes (typed
links), summarizes (source note -> raw). Concept links (never walked): supports_concept, derived_from.
"""
import json
import os

from . import config  # noqa: F401  (sets HF_HOME, sys.path for kg_lib)
import kg_lib as K

TYPED = ("supports", "extends", "contradicts", "supersedes")
NOTE_RELS = ("draws_on", "summarizes") + TYPED
BACKEND = os.environ.get("KG_GRAPH_BACKEND", "ladybug")


def collect(exclude=()):
    notes, nedges, cedges = [], [], []
    ids = set()
    for p in K.list_md(K.EVG_DIR):
        st = K.stem(p)
        if st in exclude:
            continue
        fm, _ = K.read_md(p)
        notes.append((st, "evergreen", fm.get("title", st), fm.get("status") or "current", fm.get("created_at")))
        for i in fm.get("inputs") or []:
            nedges.append((st, i, "draws_on"))
        for ln in fm.get("links") or []:
            if isinstance(ln, dict) and ln.get("rel") in TYPED and ln.get("to"):
                nedges.append((st, ln["to"], ln["rel"]))
    for p in K.list_md(K.SRC_DIR):
        st = K.stem(p)
        if st in exclude:
            continue
        fm, _ = K.read_md(p)
        notes.append((st, "source-note", fm.get("title", st), "current", fm.get("created_at")))
        if fm.get("raw"):
            nedges.append((st, "raw-" + fm["raw"], "summarizes"))
    for p in K.list_md(K.RAW_DIR):
        st = K.stem(p)
        fm, _ = K.read_md(p)
        notes.append(("raw-" + st, "raw", fm.get("title", st), "current", fm.get("added") or fm.get("fetched_at")))
    try:
        g = json.load(open(os.path.join(K.DATA_DIR, "graph.json")))
    except Exception:
        g = {"nodes": [], "edges": []}
    for n in g["nodes"]:
        if n.get("type") == "Concept":
            notes.append((n["id"], "concept", n.get("label", n["id"]), "current", n.get("created_at")))
    ids = {n[0] for n in notes}
    for e in g["edges"]:
        if e.get("type") == "SUPPORTS":
            cedges.append((e["source"], e["target"], "supports_concept"))
        elif e.get("type") == "DERIVED_FROM":
            cedges.append((e["source"], e["target"], "derived_from"))
    keep = lambda es: sorted({e for e in es if e[0] in ids and e[1] in ids and e[0] != e[1]})
    return notes, keep(nedges), keep(cedges)


def _backend():
    if BACKEND == "ladybug":
        from .graph_ladybug import LadybugBackend
        return LadybugBackend
    raise ValueError(f"unknown KG_GRAPH_BACKEND {BACKEND!r}")


def build(path=None):
    """Rebuild the on-disk graph index from the notes. Returns counts."""
    notes, ne, ce = collect()
    return _backend().build(notes, ne, ce, path=path)


def sync(path=None):
    """Bring the index up to date with the notes cheaply (full rebuild only if something was removed)."""
    notes, ne, ce = collect()
    return _backend().sync(notes, ne, ce, path=path)


def connect(exclude=()):
    return _backend().open(exclude=tuple(exclude))


def close(con):
    con.close()


def query(con, text, params=None):
    return con.query(text, params or {})


def neighbors(con, seeds, hops=2, kinds=("evergreen", "source-note")):
    return con.neighbors(list(seeds), hops=hops, kinds=tuple(kinds)) if seeds else {}


def walk_rank(con, ranked_seeds, top_seeds=5):
    """Graph list for fusion: score each reachable note by its seeds' ranks, 1 hop >> 2 hops."""
    score = {}
    for r, s in enumerate(ranked_seeds[:top_seeds]):
        for nid, hop in neighbors(con, [s]).items():
            score[nid] = score.get(nid, 0.0) + (1.0 if hop == 1 else 0.35) / (r + 1)
    return [n for n, _ in sorted(score.items(), key=lambda kv: -kv[1])]


def typed_links(con, rel=None):
    return con.typed_links(rel)


def shared_source_pairs(con):
    return con.shared_source_pairs()


def supersede_chain(con, note):
    return con.supersede_chain(note)
