---
title: "TTHE"
---

TTHE is a test-time adaptation method for LLM agents that evolves a population of candidate harnesses on each unlabeled batch, using conservative repair, exploratory and adversarial proposers and a judge that selects on traces and execution-derived proxies.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "TTHE evolves a population of candidate harnesses on each unlabeled batch, with three proposer roles (conservative repair, exploratory, adversarial) and a judge that selects on traces plus proxies"
- [[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]] — "TTHE recasts test-time adaptation for LLM agents as evolution over executable control programs."
- [[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]] — "Meta-Harness adds only 0.9 OOD and AHE and TTHE finish below the unevolved harness."

## Relations

- evaluated on [[Entities/Dataset/bird|BIRD]] — "TTHE improves fixed ReAct-style baselines; on BIRD it reaches 48.7% mean execution accuracy versus 12.7% for the fixed baseline" ([[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]])
- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "TTHE improves fixed ReAct-style baselines; on BIRD it reaches 48.7% mean execution accuracy versus 12.7% for the fixed baseline and 16.0% for a 10-run consistency-voting control. Terminal-Bench 2.1 rises from 55.1% to 67.8%" ([[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]])
- contrasts with [[Entities/Method/rrsi|RRSI]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB, and improves all six held-out splits, up to 4.7 points out of distribution (43.6 vs 39.7 average) with no held-out regression; Meta-Harness adds only 0.9 OOD and AHE and TTHE finish below the unevolved harness." ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
