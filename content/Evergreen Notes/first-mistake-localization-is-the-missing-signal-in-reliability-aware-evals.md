---
type: "evergreen"
title: "First-mistake localization is the missing signal in reliability-aware evals"
created_at: "2026-12-01T16:01:50Z"
updated_at: "2026-12-01T16:01:50Z"
inputs: ["notes-on-locating-hidden-failures-makes-long-horizon-agents-more-reliable", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes"]
provenance_urls: ["https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does pass^k evolve under repeated runs with realistic error recovery, and does it still predict reliability in long-horizon agent episodes?"]
links: [{"to": "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes", "rel": "extends", "why": "A builds on B by adding first-mistake localization and verifier-based gating beyond pass^k/end-state scoring."}]
created: "2026-12-01T16:01:50Z"
date: "2026-12-01"
---
Agent synthesis

pass^k and end-state scoring measure whether an agent finishes k episodes, but they cannot say where a run actually went wrong or whether the final state was earned. The Traverse source shows why that gap matters at long horizons: each failed run usually derails at one decisive first mistake, after which the agent rarely recovers (30.5% of runs), often never notices (38.5%), and keeps acting, so 84.1% of failed runs end on a step that looks clean. Pass^k records a run as solved only if the task outcome lands, which means it counts some of these failures as successes and hides the irreversible damage and fabricated success that the same runs commit along the way (see: reliability-aware evals must score pass^k and end-state outcomes).

The mechanism is concrete. After a first wrong step the next step is wrong 40.4% of the time in software engineering and 58.1% in computer use, versus 3.0% and 5.3% after a correct step, a 13.7x and 10.9x jump, and the share of mistakes that are fresh root faults falls from 58% in the first third of the run to 39% in the last. Frontier judges cannot locate the first mistake, with no model exceeding roughly a third exact match (7.2% to 26.8% on software engineering, 22.7% to 32.3% on computer use), and every judge is biased toward over- or under-flagging at the detection level. A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2% and SWE-Bench Verified from 75.6% to 78.0%, with no retraining of the agent.

The combination matters because pass^k without failure localization is a score with blind spots: it can report high reliability for a run that took real irreversible damage, and it cannot tell a team which early step, rather than which final outcome, sank the run. Reliability-aware evals should therefore report where a run failed alongside whether it passed, pin the success criterion to end-state artifacts, and gate releases on the same verifier used to select or reject candidates, not on pass^k alone (see: tune decision-model thresholds and calibration before trusting eval scores).

Add a first-mistake or process-level check to the reliability suite, report it next to the average and pass^k, and let the verifier that selects candidate runs gate the release.

## Where it comes from

- [[notes-on-locating-hidden-failures-makes-long-horizon-agents-more-reliable|Locating Hidden Failures Makes Long-Horizon Agents More Reliable]]

## What this builds on

- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]

## How it relates

- Extends [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]: A builds on B by adding first-mistake localization and verifier-based gating beyond pass^k/end-state scoring.

## Referenced by

- Extended by [[subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]]: A builds on B’s first-mistake localization framing by adding the harder subtle/spread-error case and a claim-centric auditing mechanism.

## Entities mentioned

- [[Entities/Concept/end-state-scoring|end-state scoring]] (Concept)
- [[Entities/Concept/failure-localization|failure localization]] (Concept)
- [[Entities/Concept/first-mistake-localization|First-mistake localization]] (Concept)
- [[Entities/Concept/reliability-aware-evals|reliability-aware evals]] (Concept)
- [[Entities/Tool/4b-verifier|4B verifier]] (Tool)
- [[Entities/Tool/frontier-judge|Frontier judge]] (Tool)
- [[Entities/Dataset/human-labeled-first-mistake-annotations|human-labeled first-mistake annotations]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] (Dataset)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
- [[Entities/Paper/traverse|Traverse]] (Paper)
