---
type: "source-note"
title: "Notes on: GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents"
raw: "gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented"
url: "https://arxiv.org/html/2609.12191v1"
created_at: "2026-12-01T06:01:10Z"
updated_at: "2026-12-01T06:01:10Z"
created: "2026-12-01T06:01:10Z"
date: "2026-12-01"
---
- Archived full text: [[gauge-when-not-to-trust-llm-as-a-judge-in-user-simulated-evaluation-of-task-oriented|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2609.12191v1>

## What it says

GAUGE audits the composite simulator-plus-judge release gate for task-oriented agents against a verifiable non-LLM reward across 25 agents from six providers on the tau^2-bench and SimulatorArena. It separates ranking validity from construct validity: the gate orders agents like the oracle (rho=0.94) but is uninformative about task success (satisfied-but-failed rate 57.5%, decorrelated from success), and it loses resolution among near-equal strong agents (31% decision-disagreement vs <1% on wide pairs). Its remedy is a calibrate-then-trust cadence - a judge-free completion bit as a zero-cost tripwire for truncation regressions - not a prompt repair, because out-of-sample recalibration does not transfer.

## Claims drawn from this source

- **Satisfaction carries essentially no information about task success.** A blind 3-person panel rated 150 transcripts satisfied (>=5/7) for which 57.5% had failed the customer's task (rho=-0.147), statistically indistinguishable from the 57.3% base failure rate.
- **Ranking validity coexists with unreliable resolution of near-equal agents.** The gate recovers the verifiable reward ordering at rho=0.94 across the 25-agent ladder, yet promotes the lower-reward agent on 31% of near-equal pairs (vs <1% on wide pairs), with CI [11.6,50.0]%.
- **Judges inflate same-family agents.** The Opus-4.8 judge inflates Claude agents over GPT-5.5 by +0.75/7, a scale-invariant diff-in-diff.
- **A judge-free completion bit is a zero-cost tripwire for truncation regressions.** The completion bit scores rho=0.87 on broken-vs-working (vs 0.80 for the full gate) because the degraded failures are truncation-style, but truncation is only 3.5% of grid failures, so its recall is 1.0 on truncation and 0.035 overall.
- **Out-of-sample recalibration does not transfer.** Human-anchored persona-reweighting lifts in-sample validity from rho=0.71 to 0.80 but degrades to rho=0.68 under leave-one-stratum-out; a four-judge average reproduces the best single judge's 31% error rate because the judges correlate 0.67-0.98 and flip the same pairs.
- **Calibrated abstention is the one signal that reduces near-equal error.** Declining pairs whose gate gap is within sampling noise halves error on the pairs it ranks (14.8%).
- **The release gate should be run as a cadence, not a fixed schedule.** Run the cheap signal on every config change and the expensive audit on a trigger (judge or simulator change, candidate-pool shift, or near-equal candidate set) rather than a fixed calendar.

## Entities mentioned

- [[Entities/Concept/composite-simulator-plus-judge-release-gate|composite simulator-plus-judge release gate]] (Concept)
- [[Entities/Concept/construct-validity|construct validity]] (Concept)
- [[Entities/Concept/gates|gates]] (Concept)
- [[Entities/Concept/ranking-validity|ranking validity]] (Concept)
- [[Entities/Concept/satisfaction|Satisfaction]] (Concept)
- [[Entities/Concept/task-oriented-agents|Task-Oriented Agents]] (Concept)
- [[Entities/Concept/user-simulated-evaluation|User-Simulated Evaluation]] (Concept)
- [[Entities/Method/calibrate-then-trust-cadence|calibrate-then-trust cadence]] (Method)
- [[Entities/Method/calibrated-abstention|calibrated abstention]] (Method)
- [[Entities/Method/completion-bit|completion bit]] (Method)
- [[Entities/Method/four-judge-average|four-judge average]] (Method)
- [[Entities/Method/human-anchored-persona-reweighting|Human-anchored persona-reweighting]] (Method)
- [[Entities/Method/judge-free-completion-bit|judge-free completion bit]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/prompt-repair|prompt repair]] (Method)
- [[Entities/Tool/claude|Claude]] (Tool)
- [[Entities/Tool/gpt-5.5|GPT-5.5]] (Tool)
- [[Entities/Tool/opus-4.8|Opus 4.8]] (Tool)
- [[Entities/Dataset/simulatorarena|SimulatorArena]] (Dataset)
- [[Entities/Dataset/tau-2-bench|tau^2-bench]] (Dataset)
- [[Entities/Metric/rho|rho]] (Metric)
- [[Entities/Paper/gauge|GAUGE]] (Paper)
