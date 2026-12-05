"""Ladybug backend for the graph interface in graph.py (llamabot LadybugGraphStore).

Layout: ~/.cache/kg-wiki/ladybug/graphs.lbdb, graph "kg". Rebuilt with reset() + extend() into a
temporary folder, then swapped in, so readers never see a half-built index. One writer at a time:
build() runs inside the shared kg lock. Hidden notes (`exclude`) are filtered inside each query.
"""
import json
import os
import shutil
import threading
import time
from pathlib import Path

from . import config

GRAPH_NAME = "kg"
NOTE_RELS = ["draws_on", "summarizes", "supports", "extends", "contradicts", "supersedes"]
TYPED = ["supports", "extends", "contradicts", "supersedes"]


def _dir():
    return Path(os.environ.get("KG_LADYBUG_DIR", str(config.CACHE / "ladybug")))


_EMB = {}


def embedder():
    """fastembed (ONNX, no torch), same model as the LanceDB store. Entity text is short."""
    name, prefix, _ = config.MODELS[config.DEFAULT_MODEL]
    fe_name = config.FASTEMBED_NAMES.get(config.DEFAULT_MODEL)
    if fe_name is None:
        return None  # LadybugGraphStore falls back to sentence-transformers for this model
    if fe_name not in _EMB:
        from fastembed import TextEmbedding
        _EMB[fe_name] = TextEmbedding(fe_name, cache_dir=str(config.CACHE / "fastembed"), threads=2)
    m = _EMB[fe_name]
    return lambda text: [float(x) for x in next(iter(m.embed([prefix + text])))]


def _store(path):
    from llamabot.components.graphstore import LadybugGraphStore
    name, _, _ = config.MODELS[config.DEFAULT_MODEL]
    return LadybugGraphStore(GRAPH_NAME, storage_path=Path(path), embedding_model=name, embedder=embedder())


class LadybugBackend:
    def __init__(self, store, exclude=()):
        self.s = store
        self.excl = list(exclude)
        self._lock = threading.Lock()  # lint overlaps neighbor search with judging in threads

    # ---------- lifecycle ----------
    @classmethod
    def build(cls, notes, nedges, cedges, path=None):
        from llamabot.components.graphstore import Entity, Relation, ExtractedGraph
        t0 = time.time()
        final = Path(path or _dir())
        tmp = final.with_name(final.name + ".tmp")
        shutil.rmtree(tmp, ignore_errors=True)
        s = _store(tmp)
        try:
            s.reset()
            ents = [Entity(name=i, label=kind, properties={"title": title, "status": status})
                    for i, kind, title, status, _ in notes]
            rels = [Relation(source=a, relation=r, target=b) for a, b, r in list(nedges) + list(cedges)]
            s.extend([ExtractedGraph(entities=ents, relations=rels)])
            n_nodes = s.query("MATCH (e:Entity) RETURN count(e) AS n")[0]["n"]
            n_edges = s.query("MATCH ()-[r:Relation]->() RETURN count(r) AS n")[0]["n"]
        finally:
            s.close()
        old = final.with_name(final.name + ".old")
        shutil.rmtree(old, ignore_errors=True)
        if final.exists():
            final.rename(old)
        tmp.rename(final)
        shutil.rmtree(old, ignore_errors=True)
        return {"backend": "ladybug", "notes": n_nodes, "edges": n_edges, "note_edges": len(nedges),
                "concept_edges": len(cedges), "path": str(final), "seconds": round(time.time() - t0, 1)}

    @classmethod
    def sync(cls, notes, nedges, cedges, path=None):
        """Incremental update: upsert only new or changed nodes and new edges (each upsert re-embeds).
        Any removal or relabel falls back to a full rebuild."""
        from llamabot.components.graphstore import Entity, Relation, ExtractedGraph
        final = Path(path or _dir())
        if not (final / "graphs.lbdb").exists():
            return {**cls.build(notes, nedges, cedges, path=final), "mode": "full (no index)"}
        t0 = time.time()
        s = _store(final)
        try:
            have_n = {r["n"]: (r["l"], json.loads(r["p"] or "{}"))
                      for r in s.query("MATCH (e:Entity) RETURN e.name AS n, e.label AS l, e.properties AS p")}
            have_e = {(r["src"], r["dst"], r["rel"]) for r in s.query(
                "MATCH (a:Entity)-[r:Relation]->(b:Entity) RETURN a.name AS src, b.name AS dst, r.relation AS rel")}
            want_n = {i: (kind, {"title": title, "status": status}) for i, kind, title, status, _ in notes}
            want_e = set(map(tuple, nedges)) | set(map(tuple, cedges))
            removed = (set(have_n) - set(want_n)) or (have_e - want_e) or \
                any(have_n[i][0] != want_n[i][0] for i in have_n if i in want_n)
            if not removed:
                ents = [Entity(name=i, label=k, properties=p) for i, (k, p) in want_n.items() if have_n.get(i) != (k, p)]
                rels = [Relation(source=a, relation=r, target=b) for a, b, r in sorted(want_e - have_e)]
                if ents or rels:
                    s.extend([ExtractedGraph(entities=ents, relations=rels)])
                return {"backend": "ladybug", "mode": "incremental", "nodes_upserted": len(ents),
                        "edges_added": len(rels), "seconds": round(time.time() - t0, 1)}
        finally:
            s.close()
        return {**cls.build(notes, nedges, cedges, path=final), "mode": "full (removals)"}

    @classmethod
    def open(cls, exclude=()):
        d = _dir()
        if not (d / "graphs.lbdb").exists():
            from . import graph as G
            G.build()
        return cls(_store(d), exclude)

    def close(self):
        self.s.close()

    def query(self, text, params):
        with self._lock:
            return self.s.query(text, params)

    # ---------- traversals ----------
    def neighbors(self, seeds, hops=2, kinds=("evergreen", "source-note")):
        rows = self.query(
            f"""MATCH (s:Entity)-[r:Relation*1..{int(hops)} (e, n | WHERE e.relation IN $rels AND NOT n.name IN $excl)]-(t:Entity)
                WHERE s.name IN $seeds AND t.label IN $kinds AND NOT t.name IN $excl
                RETURN t.name AS nid, min(length(r)) AS hop""",
            {"rels": NOTE_RELS, "excl": self.excl, "seeds": list(seeds), "kinds": list(kinds)})
        out = {r["nid"]: int(r["hop"]) for r in rows}
        for s in seeds:
            out.pop(s, None)
        return out

    def typed_links(self, rel=None):
        rows = self.query(
            """MATCH (a:Entity)-[r:Relation]->(b:Entity)
               WHERE r.relation IN $rels AND NOT a.name IN $excl AND NOT b.name IN $excl
               RETURN a.name AS src, b.name AS dst, r.relation AS rel ORDER BY src, dst""",
            {"rels": [rel] if rel else TYPED, "excl": self.excl})
        return [(r["src"], r["dst"], r["rel"]) for r in rows]

    def shared_source_pairs(self):
        rows = self.query(
            """MATCH (a:Entity)-[r1:Relation]->(s:Entity)<-[r2:Relation]-(b:Entity)
               WHERE a.label = 'evergreen' AND b.label = 'evergreen' AND s.label = 'source-note'
                 AND r1.relation IN $rels AND r2.relation IN $rels AND a.name < b.name
                 AND NOT a.name IN $excl AND NOT b.name IN $excl
               RETURN DISTINCT a.name AS src, b.name AS dst, s.name AS via ORDER BY src, dst, via""",
            {"rels": NOTE_RELS, "excl": self.excl})
        return [(r["src"], r["dst"], r["via"]) for r in rows]

    def supersede_chain(self, note):
        rows = self.query(
            """MATCH (a:Entity)-[r:Relation*1..5 (e, n | WHERE e.relation = 'supersedes')]->(b:Entity)
               WHERE b.name = $note AND NOT a.name IN $excl
               RETURN a.name AS successor, min(length(r)) AS hops ORDER BY hops, successor""",
            {"note": note, "excl": self.excl})
        return [(r["successor"], int(r["hops"])) for r in rows if r["successor"] != note]
