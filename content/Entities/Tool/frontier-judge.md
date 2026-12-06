---
title: "Frontier judge"
---

Frontier judges are high-capability LLM judges used to score agent outputs; they are costly, biased toward over- or under-flagging, and cannot reliably locate the first mistake.

**Type:** Tool  
**Also called:** Frontier judges, frontier judges  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "Frontier judges cannot locate the first mistake"
- [[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]] — "scores and protects traffic at a fraction of the cost of a frontier judge"
- [[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]] — "prefer distilled judges over frontier judges by 10-50x"
- [[Source Notes/notes-on-locating-hidden-failures-makes-long-horizon-agents-more-reliable|Notes on: Locating Hidden Failures Makes Long-Horizon Agents More Reliable]] — "Six frontier judges pinpoint the first mistake on only 7.2% to 26.8% of software-engineering runs"
- [[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]] — "Do not treat an SLM judge as a permanent replacement for a frontier judge"
- [[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]] — "while the best frontier judge reached 0.902"

## Relations

- contrasts with [[Entities/Concept/slm-judges|SLM judges]] — "Do not treat an SLM judge as a permanent replacement for a frontier judge" ([[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]])
- improved on by [[Entities/Tool/4b-verifier|4B verifier]] — "Frontier judges cannot locate the first mistake, with no model exceeding roughly a third exact match (7.2% to 26.8% on software engineering, 22.7% to 32.3% on computer use), and every judge is biased toward over- or under-flagging at the detection level. A small 4B verifier trained on human-labeled first-mistake annotations beats those judges" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- improved on by [[Entities/Method/distilled-judges|distilled judges]] — "prefer distilled judges over frontier judges by 10-50x" ([[Source Notes/notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|Notes on: LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]])
- improved on by [[Entities/Tool/eval-g1|Eval-G1]] — "Eval-G1, a purpose-built small language model, scores and protects traffic at a fraction of the cost of a frontier judge" ([[Source Notes/notes-on-agent-observability-splunk|Notes on: Agent Observability \| Splunk]])
- improved on by [[Entities/Tool/scout|Scout]] — "Scout, a 4B-parameter model trained on label-faithful trajectories with supervised fine-tuning then GRPO, locates failure far better than the frontier judges" ([[Source Notes/notes-on-locating-hidden-failures-makes-long-horizon-agents-more-reliable|Notes on: Locating Hidden Failures Makes Long-Horizon Agents More Reliable]])
- improved on by [[Entities/Concept/tuned-evaluator|tuned evaluator]] — "On conciseness, the tuned evaluator scores 0.871, beating three of five frontier judges" ([[Evergreen Notes/small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
