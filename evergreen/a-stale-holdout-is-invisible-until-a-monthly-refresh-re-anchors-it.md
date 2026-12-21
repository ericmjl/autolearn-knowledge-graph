---
type: "evergreen"
title: "A stale holdout is invisible until a monthly refresh re-anchors it"
created_at: "2026-12-21T13:15:26Z"
updated_at: "2026-12-21T13:15:26Z"
inputs: ["notes-on-how-to-evaluate-your-enterprise-rag-pipeline-the-5-quality-checks-that-diagnose-retrieval", "product-specific-evals-beat-generic-benchmarks"]
provenance_urls: ["https://10decoders.com/blog/how-to-evaluate-your-enterprise-rag-pipeline-5-quality-checks", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How should product-specific evals be designed so holdouts track production traffic drift over time?"]
---

# A stale holdout is invisible until a monthly refresh re-anchors it

Agent synthesis

A holdout eval set is not a launch artifact; it is a maintained loop, because live traffic diverges from the queries it was built on within weeks. According to [[product-specific-evals-beat-generic-benchmarks|the product-specific evals note]], accuracy-only scoring misleads and holdouts overfit, which is the design failure a refresh loop fixes. According to [[notes-on-how-to-evaluate-your-enterprise-rag-pipeline-the-5-quality-checks-that-diagnose-retrieval|the quality-checks source]], a wrong answer can come from wrong chunks retrieved, a passage buried in the context window, a hallucinated answer, or a stale holdout, and each one has a different fix.

The mechanism is layer separation plus refresh. Context precision (the fraction of retrieved chunks that are relevant; eight chunks with three relevant gives 0.375) and recall (the fraction of relevant documents appearing anywhere in the retrieved set) run against a labeled set of 50 to 100 queries from the most common query categories, and a precision below 0.70 is worth investigating before anything else gets tuned. Faithfulness scores whether every claim traces to retrieved context, and a score below 0.80 on the eval set should not ship. Pull requests that drop more than three points of context precision or more than two points of faithfulness fail the merge.

The refresh loop is what keeps the holdout pinned to live traffic. Refresh at least 20% of the golden set monthly from production queries that carried low user satisfaction or support escalations; a never-refreshed set drifts away from the real query distribution within two to three months of a new user cohort or a corpus update. Sample 5-10% of production traffic weekly and score faithfulness and context precision on it: the divergence that matters is faithfulness stable on the eval set while dropping on the production sample, which is query distribution shift talking. Build the first 50-query golden set from the worst-rated production queries rather than hypothetical cases.

Per-category breakdowns make the refresh actionable: an average precision of 0.78 can hide a 0.42 on a document type that makes up 15% of queries, and the weakest slices are where accuracy failures and compliance exposure concentrate. The pairing connects the design failure to the fix: the design failure is why the accuracy-only number lies (see: [[product-specific-evals-beat-generic-benchmarks|product-specific evals beat generic benchmarks]]), and the refresh cadence comes from [[notes-on-how-to-evaluate-your-enterprise-rag-pipeline-the-5-quality-checks-that-diagnose-retrieval|the quality-checks source]]. Start with layer-separated metrics and a 20% monthly refresh from failure traffic, and put the production-sample divergence on the weekly review board.

## Where it comes from

- [[notes-on-how-to-evaluate-your-enterprise-rag-pipeline-the-5-quality-checks-that-diagnose-retrieval|How to Evaluate Your Enterprise RAG Pipeline: The 5 Quality Checks That Diagnose Retrieval, Context, and Generation Failures | 10decoders]]

## What this builds on

- [[product-specific-evals-beat-generic-benchmarks|Product-Specific Evals Beat Generic Benchmarks]]
