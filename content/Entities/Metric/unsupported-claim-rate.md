---
title: "Unsupported-claim rate"
---

Unsupported-claim rate is a metric used to score whether generated answers are supported, and it is used as a gate for faithfulness.

**Type:** Metric  
**Also called:** Unsupported Claim Rate  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/faithfulness-judges-inflate-familiar-outputs-regardless-of-which-model-wrote-them|Faithfulness judges inflate familiar outputs regardless of which model wrote them]] — "block the gate on familiarity-gap regression just as on unsupported-claim rate"
- [[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]] — "lowers the Unsupported Claim Rate by 8.9 to 13.2 percentage points"
- [[Evergreen Notes/path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]] — "Removing GRASP's sufficiency classifier costs only 1.7% Hits@1 but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%)"

## Relations

- measures [[Entities/Method/grasp|GRASP]] — "GRASP improves over the strongest learned baseline and lowers the Unsupported Claim Rate by 8.9 to 13.2 percentage points" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])
- measures [[Entities/Method/grasp|GRASP]] — "Removing GRASP's sufficiency classifier costs only 1.7% Hits@1 but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%)" ([[Evergreen Notes/path-level-sufficiency-verification-catches-the-missing-evidence-failures-passage-level|Path-level sufficiency verification catches the missing-evidence failures passage-level gates miss]])
- measures [[Entities/Method/sufficiency-classifier|sufficiency classifier]] — "Removing the sufficiency classifier lowers Hits@1 by only 1.7% (76.8% to 75.1%) but raises the Unsupported Claim Rate by 6.2 points (15.1% to 21.3%)" ([[Source Notes/notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Notes on: GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
