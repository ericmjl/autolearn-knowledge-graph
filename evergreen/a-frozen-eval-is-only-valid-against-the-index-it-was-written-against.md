---
type: "evergreen"
title: "A frozen eval is only valid against the index it was written against"
created_at: "2026-12-10T14:16:07Z"
updated_at: "2026-12-10T14:16:07Z"
inputs: ["notes-on-the-rag-eval-invalidation-paradox-why-updating-your-knowledge-base-breaks-your-benchmarks", "a-vendor-refresh-is-a-pre-registered-re-audit-trigger-not-a-new-baseline"]
provenance_urls: ["https://tianpan.co/blog/2026/05/07/rag-eval-invalidation-corpus-update-paradox", "https://wj.pro/en-US/knowledge/ai-model-version-drift-evaluation", "https://tianpan.co/blog/2026-04-23-llm-judge-drift-evaluator-upgrade-phantom-regression", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you refresh a frozen evaluation set when a production workload drifts, without undoing the freeze that makes the audit auditable?"]
---

# A frozen eval is only valid against the index it was written against

Agent synthesis

A frozen eval is only valid against the index it was written against: the moment the corpus moves, the set measures something other than the thing it was built to test.

The mechanics of the coupling come from [[notes-on-the-rag-eval-invalidation-paradox-why-updating-your-knowledge-base-breaks-your-benchmarks|the eval-anchoring source]]. An eval query tests whether the right chunk ranks in the top 3, covers the claims in a context window of the right size, lands above the similarity threshold, and has no contradicting document ranked higher; every one of those conditions is a function of the index, not the model. Adding 5,000 support documents drops faithfulness from 0.89 to 0.79 with a prompt template that was innocent, because the corpus update displaced the documents the eval queries depended on. Chunking strategy shifts document boundaries: paragraph-group chunking scores nDCG@5 around 59% against ~40% for fixed-length splits, so every ranking assumption baked into the eval breaks on the swap. Embedding model migration is worse: it changes the vector space itself, and embedding choice alone explains over 35 percentage points of variance in retrieval metrics, so a v1-calibrated eval is a category error under v2. A frozen eval is not a test of the model; it is a test of the whole system, and the knowledge base is half of the system.

In [[a-vendor-refresh-is-a-pre-registered-re-audit-trigger-not-a-new-baseline|the sampled audit note]], the release rule is pre-registered before any number moves, and the paired re-test runs on a frozen set: 120 tasks, three calls each, majority pass, McNemar comparison, with the judge pinned as a new instrument on every vendor refresh. In it, the freeze is a property of the tasks and the judge. The substrate is the gap: freezing the tasks and the judge does not freeze the index that decides which document is authoritative for a query, so the freeze can lie. The matched-pair fix from [[notes-on-the-rag-eval-invalidation-paradox-why-updating-your-knowledge-base-breaks-your-benchmarks|the eval-anchoring source]] closes the gap: version the index (docs_index_prod points at a dated name) and the eval together, record the index version with every eval run, snapshot the top-5 retrieved document IDs per eval query as a retrieval fingerprint at index creation, and after every corpus update re-run the fingerprint and flag the set for regeneration when more than 30% of queries change their top-1 result. Run old and new eval sets against the new index: drift in the old set with no model change is corpus health, not regression, and it is exactly what the paired re-test in [[a-vendor-refresh-is-a-pre-registered-re-audit-trigger-not-a-new-baseline|the sampled audit note]] would otherwise misread as a release problem. Keep the old index queryable after the swap, and never let a corpus update and a model update land together without fresh evals for the combined state.

Pre-register the release rule against the substrate, not just the model: freeze the tasks, the judge, and the index version together, run the anchor check after every corpus change, and let the trigger fire on substrate drift, not only on a version number.

## Where it comes from

- [[notes-on-the-rag-eval-invalidation-paradox-why-updating-your-knowledge-base-breaks-your-benchmarks|The RAG Eval Invalidation Paradox: Why Updating Your Knowledge Base Breaks Your Benchmarks - TianPan.co]]

## What this builds on

- [[a-vendor-refresh-is-a-pre-registered-re-audit-trigger-not-a-new-baseline|A vendor refresh is a pre-registered re-audit trigger, not a new baseline]]
