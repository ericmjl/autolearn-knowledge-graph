---
type: "evergreen"
title: "Trigger-based re-audits, not calendar re-checks, keep judges honest"
created_at: "2026-11-27T08:03:02Z"
updated_at: "2026-12-02T15:05:32Z"
inputs: ["notes-on-who-watches-the-judge-calibrating-llm-as-a-judge", "calibrated-judges-not-trusted-ones-keep-evaluation-honest", "notes-on-performance-drift-in-agent-systems"]
provenance_urls: ["https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://metix.ai/research/agent-performance-drift"]
refutation_status: "untested"
answers_questions: ["How often does a calibrated judge drift out of agreement in production, and what keeps it honest after re-calibration?", "What triggers should fire a re-audit of a recalibrated judge, and is there evidence for a cadence beyond calendar-based checks?"]
links: [{"to": "calibrated-judges-not-trusted-ones-keep-evaluation-honest", "rel": "extends", "why": "A builds on B’s calibration/re-calibration loop by adding trigger-based re-audits, drift modes, and an operational cadence."}]
created: "2026-11-27T08:03:02Z"
date: "2026-11-27"
---
Agent synthesis

Trigger-based re-audits, not calendar re-checks, keep judges honest. The mechanism is that evaluation drift is structural and multi-layered, not a single failure: prompt edits, model or tool-schema changes, new eval sets, and context growth all shift the behavior the judge scores. A judge graded yesterday was tuned to yesterday's criteria, so a holdout that certifies it today says nothing about the criteria it faces tomorrow. Calendar re-checks freeze a baseline that silently stops being the right baseline; the triggers that break it, judge or simulator change, candidate-pool shift, near-equal candidate set, behavioral-snapshot divergence, SPC departure, fire faster than any schedule.

The sampled abstention note supplies the falsifier and the trigger set: a recalibrated judge with a rising holdout and high abstention has rewritten its criteria in-sample, and the certified region stays narrower than the decision it feeds. Re-audit on judge or simulator change, candidate-pool shift, and near-equal candidate sets, never on a calendar. The frozen-reference note adds the five drift modes a schedule alone cannot catch: model updates, traffic shift, rubric rot, known biases, and gaming. None of the five alerts you; a judge keeps emitting confident scores while it goes wrong.

The new source note makes the cadence operational. Prompts live in version control bound to model, tool-schema, and judge versions, and any change to those triggers a regression run against a 50-300 case behavioral snapshot (30% happy path, 30% boundary, 20% historical incidents, 20% adversarial perturbations) diffed by distribution, not by pass/fail. Evaluation splits into four layers, model capability at swap, component at change, system at release, business continuously; the golden set, 100-500 human-adjudicated cases frozen at least six months, stays as the absolute reference when every other metric drifts. Judges freeze for at least one quarter within an evaluation cycle, re-baseline on the golden set before any upgrade, run as a 2-3 judge ensemble drawn from different families for high-stakes calls, and get 5-10% human spot-checks per cycle. SPC on output-format conformance, tool-call success rate, mean trajectory length, and judge score distribution, control charts rather than threshold alerts, catches gradual departure early.

Pin the versions, diff the snapshot on every trigger, treat any movement on the frozen set as a drift event, and spot-check at 5-10% per cycle. A re-check that runs on a date, not on an event, certifies the past.

## Where it comes from

- [[notes-on-who-watches-the-judge-calibrating-llm-as-a-judge|Who Watches the Judge? Calibrating LLM-as-a-Judge]]
- [[notes-on-performance-drift-in-agent-systems|Performance Drift in Agent Systems]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]

## How it relates

- Extends [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]: A builds on B’s calibration/re-calibration loop by adding trigger-based re-audits, drift modes, and an operational cadence.

## Referenced by

- Extended by [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|Frozen replay and falling human agreement catch judge drift the score cannot see]]: Note A builds on Note B's frozen-reference/re-check mechanism and adds a new complementary-control framing: frozen replay plus falling human agreement/rising panel disagreement wired into the release gate.

## Entities mentioned

- [[Entities/Concept/behavioral-snapshot|behavioral snapshot]] (Concept)
- [[Entities/Concept/calendar-re-checks|calendar re-checks]] (Concept)
- [[Entities/Concept/evaluation-drift|evaluation drift]] (Concept)
- [[Entities/Concept/golden-set|golden set]] (Concept)
- [[Entities/Method/human-spot-checks|human spot-checks]] (Method)
- [[Entities/Method/judge-ensemble|judge ensemble]] (Method)
- [[Entities/Method/spc|SPC]] (Method)
- [[Entities/Method/trigger-based-re-audits|trigger-based re-audits]] (Method)
- [[Entities/Metric/judge-score-distribution|judge score distribution]] (Metric)
- [[Entities/Metric/mean-trajectory-length|mean trajectory length]] (Metric)
- [[Entities/Metric/output-format-conformance|output-format conformance]] (Metric)
- [[Entities/Metric/tool-call-success-rate|tool-call success rate]] (Metric)
