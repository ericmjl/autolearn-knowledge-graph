---
title: "Meta-Harness"
---

Meta-Harness is a method that optimizes the full coding harness, giving a proposer a filesystem of source, scores, and execution traces and running online evolution over harness candidates.

**Type:** Method  
**Mentioned in:** 10 notes

## Notes that mention it

- [[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]] — "Meta-Harness gains 2.0 points on the evolution set but loses 4.1 points on DeepSWE v1.1"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "Meta-Harness goes one level deeper, treating the code that decides what is stored, retrieved, and presented as the optimized object"
- [[Evergreen Notes/hold-the-held-out-set-untouched-until-the-final-evaluation-never-during-the-loop|Hold the held-out set untouched until the final evaluation, never during the loop]] — "The new Meta-Harness note shows the proposer given a filesystem with the source, scores, and execution traces of every prior candidate"
- [[Source Notes/notes-on-harness-engineering-for-self-improvement|Notes on: Harness Engineering for Self-Improvement]] — "Meta-Harness optimizes harness code, not prompts."
- [[Source Notes/notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses]] — "Meta-Harness, by Yoonho Lee et al., optimizes the full coding harness"
- [[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]] — "Meta-Harness adds only 0.9 OOD and AHE and TTHE finish below the unevolved harness."
- [[Source Notes/notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments|Notes on: StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments]] — "The authors critique Meta-Harness, which uses held-out sets for text classification and math"
- [[Source Notes/notes-on-transharness-from-benchmark-overfitting-to-transferable-harness-evolution|Notes on: TransHarness: From Benchmark Overfitting to Transferable Harness Evolution]] — "Meta-Harness gains 2.0 points on the independent evolution set but loses 4.1 points on DeepSWE v1.1."
- [[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]] — "Meta-Harness adding only 0.9 OOD"
- [[Evergreen Notes/stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]] — "Meta-Harness searches and reports TerminalBench-2 on the same 89 tasks"

## Relations

- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "Meta-Harness gains 2.0 points on the evolution set but loses 4.1 points on DeepSWE v1.1" ([[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]])
- evaluated on [[Entities/Dataset/deepswe-v1.1|DeepSWE v1.1]] — "Meta-Harness gains 2.0 points on the independent evolution set but loses 4.1 points on DeepSWE v1.1." ([[Source Notes/notes-on-transharness-from-benchmark-overfitting-to-transferable-harness-evolution|Notes on: TransHarness: From Benchmark Overfitting to Transferable Harness Evolution]])
- evaluated on [[Entities/Dataset/terminalbench-2|TerminalBench-2]] — "Meta-Harness searches and reports TerminalBench-2 on the same 89 tasks" ([[Evergreen Notes/stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]])
- improves on [[Entities/Method/openevolve|OpenEvolve]] — "Meta-Harness matches the final accuracy of OpenEvolve and TTT-Discover (with PUCT selection) at 10x fewer evaluations, and its final accuracy surpasses theirs by more than 10 points" ([[Source Notes/notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses]])
- improves on [[Entities/Tool/terminus-kira|Terminus-KIRA]] — "Starting from Terminus-KIRA at 28.5%, Meta-Harness reaches 46.5% by iteration 7" ([[Source Notes/notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses]])
- improves on [[Entities/Method/ttt-discover|TTT-Discover]] — "Meta-Harness matches the final accuracy of OpenEvolve and TTT-Discover (with PUCT selection) at 10x fewer evaluations, and its final accuracy surpasses theirs by more than 10 points" ([[Source Notes/notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "Meta-Harness matches OpenEvolve and TTT-Discover accuracy with 10x fewer evaluations" ([[Source Notes/notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses]])
- proposed by [[Entities/Person/yoonho-lee|Yoonho Lee]] — "Meta-Harness, by Yoonho Lee et al., optimizes the full coding harness" ([[Source Notes/notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses]])
- improved on by [[Entities/Method/rrsi|RRSI]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB, and improves all six held-out splits, up to 4.7 points out of distribution (43.6 vs 39.7 average) with no held-out regression; Meta-Harness adds only 0.9 OOD" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
