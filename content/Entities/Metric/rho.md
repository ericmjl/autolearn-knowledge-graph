---
title: "rho"
---

rho is a metric of ranking validity used to score how well an evaluation orders agents.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/high-abstention-means-the-holdout-is-not-certifying-the-judge|High abstention means the holdout is not certifying the judge]] — "lifted in-sample ranking validity from rho=0.71 to 0.80, then fell to rho=0.68 under leave-one-stratum-out"
- [[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]] — "(rho=0.94)"

## Relations

- measures [[Entities/Method/completion-bit|completion bit]] — "The completion bit scores rho=0.87 on broken-vs-working (vs 0.80 for the full gate)" ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])
- measures [[Entities/Concept/composite-simulator-plus-judge-release-gate|composite simulator-plus-judge release gate]] — "composite simulator-plus-judge release gate for task-oriented agents against a verifiable non-LLM reward across 25 agents from six providers on the tau^2-bench and SimulatorArena. It separates ranking validity from construct validity: the gate orders agents like the oracle (rho=0.94)" ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])
- measures [[Entities/Concept/gates|gates]] — "The gate recovers the verifiable reward ordering at rho=0.94 across the 25-agent ladder" ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])
- measures [[Entities/Method/human-anchored-persona-reweighting|Human-anchored persona-reweighting]] — "Human-anchored persona-reweighting lifts in-sample validity from rho=0.71 to 0.80" ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])
- measures [[Entities/Concept/satisfaction|Satisfaction]] — "Satisfaction carries essentially no information about task success. A blind 3-person panel rated 150 transcripts satisfied (>=5/7) for which 57.5% had failed the customer's task (rho=-0.147)" ([[Source Notes/notes-on-gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
