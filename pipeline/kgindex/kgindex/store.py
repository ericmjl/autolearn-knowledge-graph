"""LanceDB retrieval through llamabot's LanceDBDocStore (full-text + vector + ColBERT rerank).

LanceDBDocStore stores only `document`, `vector` and `partition` and returns plain strings, so
note ids and scores come from querying `store.table` directly and mapping each stored document
string back to its Doc (the corpus is rebuilt from the markdown on every call, so the map is
always current). See LLAMABOT_NOTES.md for the small upstream changes that would remove this.
"""
import hashlib
import math
import time

from . import config
from .corpus import build_docs

PARTITIONS = ("evergreen", "source-note", "claim")


def _sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


class Store:
    def __init__(self, model_key=None, table_suffix=""):
        import torch
        torch.set_num_threads(config.TORCH_THREADS)
        from llamabot.components.docstore import LanceDBDocStore

        self.key = model_key or config.DEFAULT_MODEL
        self.model, self.doc_prefix, self.query_prefix = config.MODELS[self.key]
        config.LANCE_DIR.mkdir(parents=True, exist_ok=True)
        self.ds = LanceDBDocStore(
            table_name=f"kg-notes-{self.key}{table_suffix}",
            storage_path=config.LANCE_DIR,
            embedding_model=self.model,
            enable_partitioning=True,
            default_partition="evergreen",
        )
        self.table = self.ds.table

    # ---------- indexing ----------
    def stored(self, d):
        return self.doc_prefix + d.text

    def sync(self, docs=None, full=False):
        """Make the table hold exactly the current docs. Idempotent; only new/changed text is embedded."""
        t0 = time.time()
        docs = docs if docs is not None else build_docs()
        if full:
            self.ds.reset()
            self.table = self.ds.table
        want = {self.stored(d): d for d in docs}
        have = set(self.table.to_arrow().column("document").to_pylist()) if self.table.count_rows() else set()
        gone = [s for s in have if s not in want]
        for i in range(0, len(gone), 100):
            lits = ", ".join("'" + s.replace("'", "''") + "'" for s in gone[i:i + 100])
            self.table.delete(f"document IN ({lits})")
        new = [(s, d.kind) for s, d in want.items() if s not in have]
        self.ds.existing_records = [s for s in have if s in want]
        if new:
            self.ds.extend([s for s, _ in new], partitions=[k for _, k in new])
        if new or gone:
            self.table.create_fts_index("document", replace=True, use_tantivy=False)
        return {"model": self.key, "docs": len(want), "added": len(new), "removed": len(gone),
                "rows": self.table.count_rows(), "seconds": round(time.time() - t0, 1)}

    # ---------- querying ----------
    def doc_map(self, docs=None):
        docs = docs if docs is not None else build_docs()
        return {self.stored(d): d for d in docs}

    def search(self, query, k=40, partitions=PARTITIONS, mode="hybrid", rerank=True, dmap=None):
        """Ranked [(Doc, score)] straight from the LanceDB table.

        mode: "hybrid" (FTS + vector, ColBERT-reranked: llamabot's retrieve()), "vector", or "fts".
        """
        dmap = dmap if dmap is not None else self.doc_map()
        where = "partition IN (" + ", ".join(f"'{p}'" for p in partitions) + ")"
        if mode == "fts":
            q = self.table.search(query, query_type="fts")
        elif mode == "vector":
            q = self.table.search(self.query_prefix + query, query_type="vector")
        else:
            q = self.table.search(self.query_prefix + query, query_type="hybrid")
            if rerank:
                q = q.rerank(self.ds.reranker)
        rows = q.where(where, prefilter=True).limit(k).to_list()
        out = []
        for r in rows:
            d = dmap.get(r["document"])
            if d is None:
                continue  # stale row from a note that changed since the last sync
            s = r.get("_relevance_score", r.get("_score", None))
            if s is None and "_distance" in r:
                s = -r["_distance"]
            out.append((d, float(s)))
        return out

    def embed_query(self, text):
        return self.ds.embedding_func.compute_query_embeddings(self.query_prefix + text)[0]

    def cosine_to(self, text, ids):
        """Dense cosine between `text` (as a query) and the stored vectors of the given doc ids."""
        dmap = self.doc_map()
        by_id = {d.id: s for s, d in dmap.items()}
        q = self.embed_query(text)
        qn = math.sqrt(sum(x * x for x in q)) or 1.0
        out = {}
        wanted = {by_id[i]: i for i in ids if i in by_id}
        if not wanted:
            return out
        for r in self.table.to_arrow().to_pylist():
            i = wanted.get(r["document"])
            if i is None:
                continue
            v = r["vector"]
            vn = math.sqrt(sum(x * x for x in v)) or 1.0
            out[i] = sum(a * b for a, b in zip(q, v)) / (qn * vn)
        return out

    def doc_vectors(self, kind="evergreen"):
        """{doc id: vector} for one partition (used by the evaluation)."""
        dmap = self.doc_map()
        out = {}
        for r in self.table.to_arrow().to_pylist():
            d = dmap.get(r["document"])
            if d is not None and d.kind == kind:
                out[d.id] = r["vector"]
        return out
