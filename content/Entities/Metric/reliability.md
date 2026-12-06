---
title: "Reliability"
---

Reliability is a metric for LLM agents that measures how performance holds up over duration, reported with pass^k per bucket and domain, distinct from short-horizon capability pass@1.

**Type:** Metric  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Source Notes/notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Notes on: Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents]] — "capability (pass@1) and reliability diverge systematically as task duration increases"
- [[Source Notes/notes-on-beyond-prompts-measuring-and-optimizing-llm-tool-agent-harnesses|Notes on: Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses]] — "final repair-split reliability falls below 0.5"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "Reliability is measured with pass^k"
- [[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]] — "Reliability must be measured along the duration axis, with pass^k reported per bucket and per domain"

## Relations

- depends on [[Entities/Concept/positive-inter-step-error-correlation|positive inter-step error correlation]] — "Reliability decays super-linearly with task duration, so pass^k must be reported as a decay profile per duration bucket, not a single headline number. The mechanism is positive inter-step error correlation" ([[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]])
- measured by [[Entities/Metric/pass-k|pass@k]] — "Reliability is measured with pass^k, economics with cost_per_success" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])
- measured by [[Entities/Metric/pass-k|pass@k]] — "Reliability must be measured along the duration axis, with pass^k reported per bucket and per domain" ([[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]])
- measured by [[Entities/Metric/pass-3|pass^3]] — "reliability (pass^3 >= 0.7 on critical scenarios)" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])
- contrasts with [[Entities/Concept/pass-1|pass@1]] — "capability (pass@1) and reliability diverge systematically as task duration increases" ([[Source Notes/notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Notes on: Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents]])
- measures [[Entities/Concept/repair-split|repair-split]] — "Runs whose final repair-split reliability falls below 0.5" ([[Source Notes/notes-on-beyond-prompts-measuring-and-optimizing-llm-tool-agent-harnesses|Notes on: Beyond Prompts: Measuring and Optimizing LLM Tool-Agent Harnesses]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
