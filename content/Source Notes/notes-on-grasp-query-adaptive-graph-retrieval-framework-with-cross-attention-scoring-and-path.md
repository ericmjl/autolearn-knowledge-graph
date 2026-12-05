---
type: "source-note"
title: "Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering"
raw: "grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path"
url: "https://arxiv.org/html/2611.19441v1"
created_at: "2026-11-28T15:02:16Z"
updated_at: "2026-11-28T15:02:16Z"
created: "2026-11-28T15:02:16Z"
date: "2026-11-28"
---
- Archived full text: [[grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2611.19441v1>

## What it says

GRASP is a query-adaptive graph retrieval framework for multi-hop biomedical question answering that coordinates three decisions that earlier methods treat separately: candidate-edge scoring, traversal termination, and path-level evidence sufficiency. A cross-attention scorer aligns individual query tokens with candidate edges, a learned stopping gate conditions termination on the query, traversal state, and hop depth, and a path-sufficiency verifier then judges the assembled path before generation, triggering a bounded re-retrieval loop when evidence is predicted incomplete. Evaluated on three biomedical benchmarks (RiTeK, MedKGent-KG, PMC), GRASP improves over the strongest learned baseline and lowers the Unsupported Claim Rate by 8.9 to 13.2 percentage points, with the largest gain on the benchmark whose generated answers are longest.

## Claims drawn from this source

- **Candidate edge relevance does not imply path sufficiency.** A retrieval process may terminate with a path containing relevant edges that lack one or more necessary relations; candidate relevance and traversal termination do not, by themselves, establish path-level evidence sufficiency.
- **Token-level cross-attention and the stop gate are complementary.** Removing the stop gate or cross-attention causes the two largest retrieval drops, 4.1% and 3.9% in Hits@1, with no ranking difference between the two variants (0.2% Hits@1, 0.6% Path Recall, within one standard deviation).
- **The sufficiency verifier is trained on structural proxy labels, not generation-level grounding.** Stage C is trained on structural path-quality labels from six perturbations (75% truncation, 50% truncation, node substitution, relation swap, over-extension, reverse-path corruption) because Unsupported Claim Rate is observable only after generation; labels are proxies for sufficiency, not guarantees of semantic correctness.
- **Verifier removal costs little retrieval accuracy but costs grounding.** Removing the sufficiency classifier lowers Hits@1 by only 1.7% (76.8% to 75.1%) but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%), the largest increase among any component.
- **The re-retrieval loop repairs local failures only.** A low-margin hop is excluded and traversal restarts from the entry entity; recovery is 64.8% for edge-selection errors but 38.5% overall, because premature stopping and wrong-region entry cannot be repaired by replacing a single action.
- **Blind-tail masking confirms the gain is not a query shortcut.** Masking the tail entity lowers Hits@1 for both models, but by less for GRASP (17.1% vs 19.1%); Path Recall falls only 2.1% for GRASP and 3.4% for MINERVA and GRASP keeps its lead.
- **The structural proxy correlates with generation-level support but is not a substitute for it.** The proxy score correlates with per-question Path-Supported Atomic Fact Rate (r=0.73 to 0.83), but the classifier reaches F1 0.87 on synthetic corruption pools and only 0.78 on hard negatives from Stage B, and it still relies on upstream retrieval confidence that can be over-confident on wrong actions.
- **Budget beyond three attempts gives little.** Raising I_max from one to three lowers the Unsupported Claim Rate from 17.3% to 15.1% and raises Hits@1 from 75.3% to 76.8%; a fourth attempt changes the Unsupported Claim Rate by only 0.1% and leaves Hits@1 unchanged.

## Entities mentioned

- [[Entities/Method/cross-attention-scorer|cross-attention scorer]] (Method)
- [[Entities/Method/grasp|GRASP]] (Method)
- [[Entities/Method/sufficiency-classifier|sufficiency classifier]] (Method)
- [[Entities/Tool/minerva|MINERVA]] (Tool)
- [[Entities/Dataset/medkgent-kg|MedKGent-KG]] (Dataset)
- [[Entities/Dataset/pmc|PMC]] (Dataset)
- [[Entities/Dataset/ritek|RiTeK]] (Dataset)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Metric/hits-1|Hits@1]] (Metric)
- [[Entities/Metric/path-recall|Path Recall]] (Metric)
- [[Entities/Metric/unsupported-claim-rate|Unsupported-claim rate]] (Metric)
