---
type: "evergreen"
title: "Fixed-budget repair repairs what the union gate misses"
created_at: "2026-12-19T22:13:04Z"
updated_at: "2026-12-19T22:13:04Z"
inputs: ["notes-on-replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget", "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval"]
provenance_urls: ["https://arxiv.org/html/2512.10787v2", "https://en.wikipedia.org/wiki/Rag", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you measure the union-level sufficiency gate's false-pass rate across a multi-hop pipeline, and what does it cost in latency?"]
---

# Fixed-budget repair repairs what the union gate misses

Agent synthesis

Multi-hop context passes a union gate exactly when the gate certifies over the wrong object: a set that is fully relevant yet missing a hop. In [[notes-on-replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget|the SEAL-RAG source]], the problem is framed as fixed-budget evidence assembly, treating the k slots as a scarce resource. The controller extracts entities, relations, and qualifiers into a ledger under a verbatim constraint, computes an explicit gap specification by subtracting present facts from the question's needs, and issues micro-queries for exactly what is missing. An entity-first utility weighs gap coverage, corroboration, novelty, and redundancy, and the lowest-scoring slot is evicted only when the margin clears a small hysteresis threshold, with a dwell-time guard protecting fresh insertions. The repaired set is what a union-level gate should certify: a set of k fully relevant passages can still miss the second hop and false-pass, and that is the failure the gate exists to catch (see: [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|passage-level relevance and union sufficiency measure different things]]).

In [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|the union-gates note]], the answer lives in the union of passages, not in any single one, and a passage-level gate false-passes incomplete context. The repair mechanism comes from [[notes-on-replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget|the SEAL-RAG source]]: by evicting distractors and replacing them with gap-closing evidence, the k slots carry more information density, so the gate reflects what the set actually contains. Its results show the mechanism works: on HotpotQA at k=3 it lifts answer correctness by 3 to 13 points and evidence precision by 12 to 18 points over Self-RAG (p<0.001); on 2WikiMultiHopQA at k=5 it beats Adaptive-k by 8.0 points in accuracy while holding 96% evidence precision against 22% for CRAG. Latency stays bounded: the generator runs once on a constant-size context, total cost is O(k*L), and the first repair step carries the majority of the gain, about +35 points at L=1.

The catch is the fixed-capacity ceiling. SEAL-RAG prioritizes precision over exhaustive recall, so an exhaustive-list query that needs more than k documents cannot be served by eviction, and alias mismatch and extraction noise remain failure modes. Gate the union on the repaired set, report the false-pass rate against human multi-hop gold labels, and keep the loop budget honest so the gate's verdict reflects what the top-k actually carries.

## Where it comes from

- [[notes-on-replace-don-t-expand-mitigating-context-dilution-in-multi-hop-rag-via-fixed-budget|Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly]]

## What this builds on

- [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]
