---
type: "evergreen"
title: "Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss"
created_at: "2026-11-28T15:03:53Z"
updated_at: "2026-11-28T15:03:53Z"
inputs: ["notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path", "sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating", "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval"]
provenance_urls: ["https://arxiv.org/html/2611.19441v1", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://en.wikipedia.org/wiki/Rag"]
refutation_status: "untested"
answers_questions: ["How do sufficiency gates behave on multi-hop questions where no single passage carries a definitive answer?"]
links: [{"to": "sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating", "rel": "extends", "why": "Note A builds on the passage-level sufficiency-gate idea and adds a path-level verification mechanism, scope, and limits."}, {"to": "passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval", "rel": "extends", "why": "Note A builds on Note B’s union-level passage gate by moving the same sufficiency problem to the assembled path and adding GRASP’s verification mechanism and limits."}]
created: "2026-11-28T15:03:53Z"
date: "2026-11-28"
---
Agent synthesis

Path-level sufficiency verification catches the missing-evidence failures that passage-level gates miss. A gate that scores one passage, or even one hop, certifies the wrong granularity: in multi-hop retrieval the answer lives in the union of hops, never in any single one, so the question of whether the path is sufficient is a question about the assembled path as a whole. GRASP separates the three decisions that earlier methods blur: cross-attention edge scoring, a learned stop gate, and a path-sufficiency verifier that treats an incomplete path as a retrieval-level problem to correct, not a generation-level suspicion.

The evidence is concrete. Removing GRASP's sufficiency classifier costs only 1.7% Hits@1 but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%), with the gain coming from the verification role, not from retrieval accuracy. Raising the re-retrieval budget past three attempts adds 0.1% Unsupported Claim Rate, so the loop pays once the path is at the correct depth. And recovery within the loop is not general: 64.8% for edge-selection errors, only 38.5% overall, because premature stopping and wrong-region entry cannot be repaired by replacing a single low-margin action.

The mechanism is the watchpoint: the structural proxy that trains the classifier correlates with generation-level support only at r=0.73 to 0.83, reaches F1 0.87 on synthetic corruptions but 0.78 on hard negatives from the traversal policy, and depends on Stage B confidence statistics that can be over-confident on wrong actions. According to the passage-level note, the union gate is the fix at the passage level; according to GRASP, the fix is at the path level, and also its ceiling: verification can detect and locally repair, but it cannot guarantee a grounded answer. Build the path gate as a retrieval-control decision, re-fetch the union on failure, and validate on hard negatives and claim-level entailment rather than structural proxy labels alone (see: passage-level sufficiency gates under-detect in multi-hop retrieval).

## Where it comes from

- [[notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]]

## What this builds on

- [[sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]]
- [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]

## How it relates

- Extends [[sufficiency-gates-not-relevance-scores-keep-grounded-agents-from-hallucinating|Sufficiency gates, not relevance scores, keep grounded agents from hallucinating]]: Note A builds on the passage-level sufficiency-gate idea and adds a path-level verification mechanism, scope, and limits.
- Extends [[passage-level-sufficiency-gates-under-detect-in-multi-hop-retrieval|Passage-level sufficiency gates under-detect in multi-hop retrieval]]: Note A builds on Note B’s union-level passage gate by moving the same sufficiency problem to the assembled path and adding GRASP’s verification mechanism and limits.

## Entities mentioned

- [[Entities/Concept/passage-level-gates|passage-level gates]] (Concept)
- [[Entities/Concept/path-level-sufficiency-verification|path-level sufficiency verification]] (Concept)
- [[Entities/Concept/stage-b-confidence-statistics|Stage B confidence statistics]] (Concept)
- [[Entities/Concept/union-gate|union gate]] (Concept)
- [[Entities/Concept/watchpoint|watchpoint]] (Concept)
- [[Entities/Method/cross-attention-edge-scoring|cross-attention edge scoring]] (Method)
- [[Entities/Method/grasp|GRASP]] (Method)
- [[Entities/Method/learned-stop-gate|learned stop gate]] (Method)
- [[Entities/Method/path-sufficiency-verifier|path-sufficiency verifier]] (Method)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Metric/hits-1|Hits@1]] (Metric)
- [[Entities/Metric/unsupported-claim-rate|Unsupported-claim rate]] (Metric)
