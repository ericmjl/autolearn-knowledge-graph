---
title: "GRASP"
---

GRASP is a query-adaptive graph retrieval framework for multi-hop biomedical question answering that coordinates candidate-edge scoring, traversal termination, and path-level evidence sufficiency.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]] — "GRASP is a query-adaptive graph retrieval framework for multi-hop biomedical question answering"
- [[Evergreen Notes/path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]] — "GRASP separates the three decisions that earlier methods blur: cross-attention edge scoring, a learned stop gate, and a path-sufficiency verifier"

## Relations

- contrasts with [[Entities/Tool/minerva|MINERVA]] — "Path Recall falls only 2.1% for GRASP and 3.4% for MINERVA and GRASP keeps its lead." ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- contrasts with [[Entities/Concept/union-gate|union gate]] — "According to the passage-level note, the union gate is the fix at the passage level; according to GRASP, the fix is at the path level" ([[Evergreen Notes/path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]])
- evaluated on [[Entities/Dataset/medkgent-kg|MedKGent-KG]] — "Evaluated on three biomedical benchmarks (RiTeK, MedKGent-KG, PMC), GRASP improves over the strongest learned baseline" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- evaluated on [[Entities/Dataset/pmc|PMC]] — "Evaluated on three biomedical benchmarks (RiTeK, MedKGent-KG, PMC), GRASP improves over the strongest learned baseline" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- evaluated on [[Entities/Dataset/ritek|RiTeK]] — "Evaluated on three biomedical benchmarks (RiTeK, MedKGent-KG, PMC), GRASP improves over the strongest learned baseline" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- measured by [[Entities/Metric/hits-1|Hits@1]] — "Masking the tail entity lowers Hits@1 for both models, but by less for GRASP (17.1% vs 19.1%)" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- measured by [[Entities/Metric/hits-1|Hits@1]] — "Removing GRASP's sufficiency classifier costs only 1.7% Hits@1 but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%)" ([[Evergreen Notes/path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]])
- measured by [[Entities/Metric/path-recall|Path Recall]] — "Path Recall falls only 2.1% for GRASP and 3.4% for MINERVA and GRASP keeps its lead." ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- measured by [[Entities/Metric/unsupported-claim-rate|Unsupported-claim rate]] — "GRASP improves over the strongest learned baseline and lowers the Unsupported Claim Rate by 8.9 to 13.2 percentage points" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- measured by [[Entities/Metric/unsupported-claim-rate|Unsupported-claim rate]] — "Removing GRASP's sufficiency classifier costs only 1.7% Hits@1 but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%)" ([[Evergreen Notes/path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
