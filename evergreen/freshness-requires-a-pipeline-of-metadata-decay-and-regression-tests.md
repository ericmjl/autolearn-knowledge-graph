---
type: "evergreen"
title: "Freshness requires a pipeline of metadata, decay, and regression tests"
created_at: "2026-12-20T23:11:40Z"
updated_at: "2026-12-20T23:11:40Z"
inputs: ["notes-on-stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co", "freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see"]
provenance_urls: ["https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality", "https://atlan.com/know/llm-knowledge-base-freshness-scoring/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"]
refutation_status: "untested"
answers_questions: ["What thresholds and signals should a knowledge wiki use to detect corpus drift and stale pages, beyond page contradiction checks?"]
---

# Freshness requires a pipeline of metadata, decay, and regression tests

Agent synthesis

Semantic similarity cannot see staleness. An 18-month-old pricing page and this morning's update score identically in a vector store, and faithfulness, groundedness, and context precision all pass on the wrong document. In [[notes-on-stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co|the TianPan freshness source]], this failure differs from hallucination: the answer is grounded in real content that stopped being current, so no generation-side fix repairs the grounding. The fix is an operational pipeline.

The pipeline has four parts. Ingest every document with indexed_at, source_last_modified, ttl_days, content_hash, and embedding_model_version, and make ttl_days required; pricing entries may expire in seven days, API reference in two weeks, compliance policies in six months. Propagate changes with CDC connectors, CMS webhooks, or scheduled reconciliation so deleted and updated source documents reach the index. Apply temporal decay at query time (half-life decay with alpha near 0.7 and a 14-day half-life lifts freshness-sensitive recall from near-zero to near-perfect) or pre-filter by a time window so stale documents never enter the candidate set. Log chunk provenance on every retrieval and alert on percentile-age shifts.

In [[freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|the governance-layer note]], the check is last_verified, owner, per-criticality thresholds, and coverage drift as the leading indicator. The mechanics that [[freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|the governance-layer note]] leaves out come from [[notes-on-stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co|the freshness source]]: the deletion pipeline removes zombie embeddings (a year-old LangChain corpus shrank 67% without touching the index), content hashing re-embeds silently diverged versions, version-mismatch alerts fire when query and document embedding models diverge, and a freshness regression slice run against the live production corpus fails the build when freshness recall drops below threshold. Coverage drift tells an operator that the corpus decayed; the percentile-age dashboard shows when; the pipeline shows whether.

Set a TTL per content type at ingest time, run a coverage-drift and percentile-age check on every deploy, and gate the merge on the freshness regression slice. A page that contradicts another page is a contradiction check; stale retrieval stays silent until a human or a pipeline looks at the source behind the answer.

## Where it comes from

- [[notes-on-stale-retrieval-the-data-quality-problem-your-rag-pipeline-is-hiding-tianpan-co|Stale Retrieval: The Data Quality Problem Your RAG Pipeline Is Hiding - TianPan.co]]

## What this builds on

- [[freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]]
