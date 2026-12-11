---
type: "evergreen"
title: "Agentic evaluations decay through a lifecycle: refresh and keep open components"
created_at: "2026-12-11T12:12:52Z"
updated_at: "2026-12-11T12:12:52Z"
inputs: ["notes-on-how-to-build-and-maintain-an-agentic-evaluation", "evaluation-instruments-decay-with-age-and-exposure-and-refresh-restores-discriminative"]
provenance_urls: ["https://huggingface.co/blog/agentic-evals", "https://arxiv.org/html/2602.16763v4", "https://www.codexical.com/posts/2026-06-18-llm-production-drift-reference-dataset", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does benchmark/eval instrument decay show up in agentic (tool-use, long-horizon) tasks as tasks age, and what refresh cadence does the saturation evidence imply?"]
---

# Agentic evaluations decay through a lifecycle: refresh and keep open components

Agent synthesis

An agentic evaluation decays like any instrument: built, adopted, optimized against, and then no longer separating the systems it was made to compare. According to [[evaluation-instruments-decay-with-age-and-exposure-and-refresh-restores-discriminative|the saturation note]], the decay is measurable in age and exposure, with the share of highly saturated benchmarks rising from 42.9% for benchmarks released within the past 24 months to 54.5% for those older than 60 months, and with expert curation and larger test sets tracking lower saturation. In [[notes-on-how-to-build-and-maintain-an-agentic-evaluation|the agentic-eval source]], the same mechanic takes visible form as a maintenance cycle. Terminal-Bench 2.1 fixed 28 of its 89 tasks after user reports. OpenAI found material issues in 59.4% of the 138 SWE-bench Verified problems it examined. A shortcut solution guessed the peak heights and widths and divided the D height by the G height, still returned the expected defect ratio on all eight adapted tasks without fitting a single peak. The [[notes-on-how-to-build-and-maintain-an-agentic-evaluation|same source]] reports an audit with the model fixed that found accuracy vary by up to 29.9 percentage points as only the harness changed, and that 98.2% of model-benchmark scores are reported by only one party. Refresh reads as scheduled maintenance then, not a one-time fix: re-baseline or retire when top models stop differing, re-check the verifier against shortcuts and do-nothing agents, re-run the score with uncertainty clustered by task, and keep the open tasks, verifiers, and traces alive after the leaderboard stops. A solved task becomes a regression check for a new harness, a verifier seeds a harder successor, and the retirement record hands the next evaluation its starting infrastructure.

## Where it comes from

- [[notes-on-how-to-build-and-maintain-an-agentic-evaluation|How to build and maintain an agentic evaluation]]

## What this builds on

- [[evaluation-instruments-decay-with-age-and-exposure-and-refresh-restores-discriminative|Evaluation instruments decay with age and exposure, and refresh restores discriminative power]]
