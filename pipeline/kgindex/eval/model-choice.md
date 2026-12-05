# Embedding model choice (2026-12-01)

Chosen: nomic-embed-text-v1.5 (default `KG_EMBED_MODEL=nomic`). Compared with minishlab/potion-base-8M on
the same corpus (kg-dev clone at 11a769d; vector retrieval only, so the model is the only variable; the
ColBERT rerank and graph walk are model-independent).

Near-duplicate pairs (`dup_pairs_labeled.jsonl`: 9 duplicate, 45 related, plus 200 random negatives):

| metric | potion | nomic |
| --- | --- | --- |
| AUC duplicate vs rest | 0.895 | 0.922 |
| AUC dup-or-related vs random | 0.981 | 0.999 |
| partner hit@1 (query A, find B) | 0.407 | 0.593 |
| partner hit@3 | 0.778 | 0.917 |
| best-F1 cosine cut for "duplicate" | 0.48 at 0.84 | 0.34 at 0.887 |
| wall time (full eval) | 7.5 s | 134 s |

Link recall (169 evergreens, 182 evergreen inputs, the evergreen hidden):

| metric | potion | nomic |
| --- | --- | --- |
| recall@5 | 0.709 | 0.802 |
| recall@10 | 0.830 | 0.896 |
| MRR@10 | 0.505 | 0.566 |

Cosine alone cannot separate "duplicate" from "related" for either model (F1 under 0.5 with only 9
labeled duplicates), so the shadow-mode duplicate flag stays log-only and the gate is set later from
shadow data. Potion is ~100x faster but loses about 9 points of recall@5.
