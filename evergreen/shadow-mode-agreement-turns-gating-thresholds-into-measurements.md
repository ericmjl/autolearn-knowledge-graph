---
type: "evergreen"
title: "Shadow-mode agreement turns gating thresholds into measurements"
created_at: "2026-12-31T06:05:53Z"
updated_at: "2026-12-31T06:05:53Z"
inputs: ["notes-on-llm-as-judge-in-production-agent-reasoning-verification-self-correction-and-hallucination", "a-semantic-check-beside-a-mad-baseline-catches-drift-shape-watch-misses"]
provenance_urls: ["https://zylos.ai/research/2026-04-10-llm-as-judge-production-agent-verification-2026/", "https://dev.to/vivekjami/the-semantic-gap-in-data-quality-why-your-monitoring-is-lying-to-you-af4", "https://runvouch.com/blog/agent-drift-detection-output-size-duration", "https://jatinbansal.com/ai-engineering/long-horizon-reliability/", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does a shadow-only semantic check against production incidents calibrate its confidence threshold before any automatic action fires?"]
---

# Shadow-mode agreement turns gating thresholds into measurements

Agent synthesis

Shadow-mode agreement with human actions turns a gating threshold from a guess into a measurement.

In [[notes-on-llm-as-judge-in-production-agent-reasoning-verification-self-correction-and-hallucination|the production judge source]], Ramp runs the judge in shadow mode, comparing agent predictions against human actions without blocking, accumulating accuracy metrics until the agent hits a threshold, at which point live gating is enabled. The same pattern appears as a scheduled periodic self-audit: sample 1-5% of recent outputs, run the full judge suite against accuracy, helpfulness, and policy adherence, and alert when any metric degrades more than 10% week over week.

The same discipline appears in [[a-semantic-check-beside-a-mad-baseline-catches-drift-shape-watch-misses|the semantic-check evergreen]] for semantic drift: run shadow-only first, measure detection accuracy against production incidents before any automatic action fires, and gate automatic action on a confidence threshold rather than on a shape change alone.

Boundary placement and distilled judges make the check affordable. In [[notes-on-llm-as-judge-in-production-agent-reasoning-verification-self-correction-and-hallucination|the production judge source]], inline judging runs at three boundaries, before user-facing output, before irreversible tool execution, and on writes to persistent memory, and distilled judges such as Galileo Luna-2 (3B-8B), Prometheus 2 (7B) and Patronus Lynx (8B) reach 0.88-0.95 accuracy at roughly 97% cost reduction versus GPT-4-based evaluation, which is what makes a pre-delivery judge feasible at scale. The instrument also drifts: calibration against the training distribution means a score that read 7/10 in January may read 5/10 by June, so a held-out golden dataset and a monthly re-validation cadence keep the numbers trustworthy.

The fix is the same for both: no automatic action on a shape change or an unmeasured number. Flip from shadow to live only after the measured agreement clears the threshold, and keep a scheduled audit pointed at the degradation trigger.

## Where it comes from

- [[notes-on-llm-as-judge-in-production-agent-reasoning-verification-self-correction-and-hallucination|LLM-as-Judge in Production: Agent Reasoning Verification, Self-Correction, and Hallucination Defense (2026) | Zylos Research]]

## What this builds on

- [[a-semantic-check-beside-a-mad-baseline-catches-drift-shape-watch-misses|A semantic check beside a MAD baseline catches drift shape-watch misses]]
