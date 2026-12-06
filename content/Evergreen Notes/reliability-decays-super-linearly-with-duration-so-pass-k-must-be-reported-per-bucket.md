---
type: "evergreen"
title: "Reliability decays super-linearly with duration, so pass^k must be reported per bucket"
created_at: "2026-12-01T15:01:42Z"
updated_at: "2026-12-01T15:01:42Z"
inputs: ["notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes"]
provenance_urls: ["https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["Does pass^k-style reliability measurement generalize to long-horizon agentic tasks beyond single-task CLI evals?"]
links: [{"to": "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes", "rel": "extends", "why": "Note A builds on Note B’s pass^k/end-state critique by adding duration-bucket decay, domain/model variation, and gating on the very-long number."}]
created: "2026-12-01T15:01:42Z"
date: "2026-12-01"
---
Agent synthesis

Reliability decays super-linearly with task duration, so pass^k must be reported as a decay profile per duration bucket, not a single headline number. The mechanism is positive inter-step error correlation: once an agent makes an incorrect tool call, it tends to persist in that error rather than recover, so long tasks accumulate failure at a rate faster than the geometric i.i.d.-step baseline. The new source quantifies this across 396 tasks in four duration buckets and three domains (SE, web research, document processing), 10 models, 23,392 episodes: aggregate pass@1 falls from 76.3% at short horizon to 52.1% at very-long, SE collapses (GDS 0.90 to 0.44) while document processing stays nearly flat (0.74 to 0.71), and the gap over the i.i.d. baseline runs 1.5-2.4x. It also inverts the variance-amplification finding: high VAF is a capability signature, not instability. Read against the sampled note on reliability-aware evals, the headline critique extends: pass^k is necessary but not sufficient alone, because the same pass@k average hides how decay varies by domain and by model. Reliability must be measured along the duration axis, with pass^k reported per bucket and per domain, so a long-horizon deployment does not inherit a short-horizon number from a benchmark that never asked. (see: reliability-aware evals must score pass^k and end-state outcomes) Measure pass^k per duration bucket, decompose long tasks at verified checkpoints, and gate releases on the very-long number, not the short one.

## Where it comes from

- [[notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents]]

## What this builds on

- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]

## How it relates

- Extends [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]: Note A builds on Note B’s pass^k/end-state critique by adding duration-bucket decay, domain/model variation, and gating on the very-long number.

## Entities mentioned

- [[Entities/Concept/duration-bucket|duration bucket]] (Concept)
- [[Entities/Concept/i.i.d.-step-baseline|i.i.d.-step baseline]] (Concept)
- [[Entities/Concept/pass-1|pass@1]] (Concept)
- [[Entities/Concept/positive-inter-step-error-correlation|positive inter-step error correlation]] (Concept)
- [[Entities/Metric/gds|GDS]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
- [[Entities/Metric/reliability|Reliability]] (Metric)
- [[Entities/Metric/vaf|VAF]] (Metric)
