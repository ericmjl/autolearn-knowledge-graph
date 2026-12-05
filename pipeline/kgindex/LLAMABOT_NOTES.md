# Notes for the llamabot repo (not vendored, not pushed)

kgindex uses `llamabot.components.docstore.LanceDBDocStore` (llamabot 0.19.19) unchanged. These are the
small changes that would let it drop its workarounds. Each is written as an issue to file upstream.

1. **Metadata or id column.** The table schema is only `document`, `vector` and `partition`, so a caller
   cannot get from a hit back to its source record. kgindex maps the stored document string back to its
   own Doc. Proposal: optional `ids=` / `metadata=` on `append`/`extend`, stored as columns and returned.
2. **`retrieve_with_scores()`.** `retrieve()` returns strings only. kgindex queries `ds.table` directly to
   get `_relevance_score` (hybrid + rerank), `_score` (FTS) or `_distance` (vector). Proposal: a variant that
   returns `(document, score, metadata)`.
3. **Document and query prefixes.** nomic-embed-text-v1.5 needs `search_document: ` / `search_query: `.
   The registry embedder applies neither. Proposal: `document_prefix` / `query_prefix` arguments.
4. **Configurable reranker.** `ColbertReranker(column="document")` is hard-coded. Proposal: `reranker=`
   argument (including `None`).
5. **FTS index rebuilt on every init.** Construction calls `create_fts_index(..., replace=True)`. On a
   2k-doc table this is cheap but grows with the table. Proposal: build only if missing or after writes.
6. **`existing_records` loads every document at init (O(n)).** Used for text de-duplication in `extend()`.
   Proposal: lazy load, or de-duplicate with a hash column and `merge_insert`.
7. **Partition where-clause is not escaped.** `partition = '{p}'` breaks on a quote in a partition name.
   Proposal: escape single quotes, or use a parameterised filter.
8. **rerankers + transformers 5.** `rerankers` ColBERT loading fails on transformers 5.x
   (`all_tied_weights_keys`). kgindex pins `transformers<5`. Worth a pin or a note in llamabot's extras.

## Graph store (LadybugGraphStore, pinned at 5a33de1, PR 428)

kgindex/graph.py is a small backend-neutral interface; kgindex/graph_ladybug.py implements it with
`LadybugGraphStore`. Observations from using it on ~740 nodes / ~1,400 edges:

- Full rebuild (`reset()` + `extend()`) takes ~90 s on the host CPU because every entity is embedded one
  call at a time. kgindex syncs incrementally (upserts only new or changed nodes and new edges) and
  rebuilds fully only when something was removed: a no-op sync is ~0.5 s.
- `embedder=` (fastembed nomic-embed-text-v1.5-Q) avoids sentence-transformers for the graph side.
  A batch hook (`embed_many`) would make rebuilds much faster.
- Ladybug (Kuzu dialect) rejects `ORDER BY a` when `a` is also a node variable; alias returned columns
  differently (`RETURN a.name AS src ... ORDER BY src`).
- Recursive filters work: `-[r:Relation*1..2 (e, n | WHERE e.relation IN $rels AND NOT n.name IN $excl)]-`.
