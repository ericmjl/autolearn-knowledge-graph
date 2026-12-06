---
title: "RRSI"
---

RRSI is a method for regularizing recursive self-improvement of agent harnesses: it constrains how finite evolve-set feedback guides harness evolution so evolved harnesses transfer instead of memorizing the benchmark, regularizing both proposal and selection while leaving the open harness edit space editable.

**Type:** Method  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]] — "Self-Harness and RRSI recover failures in 13.3% and 11.5% of paired executions but regress in 13.0% and 11.2%, netting 0.3 points."
- [[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]] — "RRSI (Regularized Recursive Self-Improvement of Agent Harnesses), from Google Cloud AI Research"
- [[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]] — "RRSI leaves the open harness edit space, prompts, control flow, tools, memory, and context management, fully editable while constraining the search through it"

## Relations

- contrasts with [[Entities/Method/ahe|AHE]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB, and improves all six held-out splits, up to 4.7 points out of distribution (43.6 vs 39.7 average) with no held-out regression; Meta-Harness adds only 0.9 OOD and AHE and TTHE finish below the unevolved harness." ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- contrasts with [[Entities/Method/tthe|TTHE]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB, and improves all six held-out splits, up to 4.7 points out of distribution (43.6 vs 39.7 average) with no held-out regression; Meta-Harness adds only 0.9 OOD and AHE and TTHE finish below the unevolved harness." ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- depends on [[Entities/Concept/evolve-set-only-tuning|evolve-set-only tuning]] — "RRSI produces the lightest evolved harness and needs evolve-set-only tuning." ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- evaluated on [[Entities/Dataset/engdesign|EngDesign]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- evaluated on [[Entities/Dataset/engdesign|EngDesign]] — "RRSI's measurements show what that discipline buys: 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign" ([[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]])
- evaluated on [[Entities/Dataset/harvey-lab|Harvey LAB]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- evaluated on [[Entities/Dataset/harvey-lab|Harvey LAB]] — "RRSI's measurements show what that discipline buys: 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign, and 1.1 on Harvey LAB" ([[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]])
- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "RRSI gains 6.0 points on Terminal-Bench 2.1" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- evaluated on [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] — "RRSI's measurements show what that discipline buys: 6.0 points on Terminal-Bench 2.1" ([[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]])
- improves on [[Entities/Method/meta-harness|Meta-Harness]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB, and improves all six held-out splits, up to 4.7 points out of distribution (43.6 vs 39.7 average) with no held-out regression; Meta-Harness adds only 0.9 OOD" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- proposed by [[Entities/Organization/google-cloud-ai-research|Google Cloud AI Research]] — "RRSI (Regularized Recursive Self-Improvement of Agent Harnesses), from Google Cloud AI Research" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
