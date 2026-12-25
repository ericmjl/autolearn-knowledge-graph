---
type: "evergreen"
title: "A sealed recorded baseline catches the drift a flat score cannot see"
created_at: "2026-12-25T02:10:32Z"
updated_at: "2026-12-25T02:10:32Z"
inputs: ["notes-on-detecting-silent-model-drift-with-recorded-baselines-rightshold", "frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see"]
provenance_urls: ["https://www.rightshold.com/answers/how-to-detect-silent-model-drift-between-ai-runs-with-recorded-baselines", "https://arize.com/glossary/evaluation-drift/", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How does a frozen-replay judge re-score handle the staleness in the outputs it preserves — does replaying with a new judge on old outputs stay valid after the underlying corpus changes?"]
---

# A sealed recorded baseline catches the drift a flat score cannot see

Agent synthesis

A sealed recorded baseline, compared with confidence intervals, catches the silent drift that a flat score hides.

According to [[notes-on-detecting-silent-model-drift-with-recorded-baselines-rightshold|the Rightshold source]], the replay is the instrument: 50 to 500 real-traffic inputs are frozen, hashed, and kept out of prompt-tuning, every controllable input is pinned (model ID, settings, prompt template commit, tool schemas, retrieved context stored rather than re-retrieved), and each item runs several times in the baseline, five in the example, so the normal run-to-run spread is known. Identifiers get logged first on every replay: a changed reported model version or system_fingerprint is a drift event to investigate even when scores look fine, because drift you introduce yourself is not model drift.

According to [[notes-on-detecting-silent-model-drift-with-recorded-baselines-rightshold|the Rightshold source]], a statistically clear drop in deterministic check pass rate or task accuracy with an unchanged model ID is silent drift: a two-proportion test or bootstrap interval on pass rate gives the alarm line, alerting only outside the baseline's own run-to-run spread, with per-category and per-check results read rather than the average, because one format or task class can break while the mean barely moves. In [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|the frozen-replay evergreen]], the frozen suite and the fixed cadence expose the instrument moving; the two layers complete each other, because a frozen suite still certifies a world that drifted into staleness unless the baseline itself stays tamper-evident and the same canary-set and settings hashes bind every comparison run.

Exact-match rate is a hint, not proof: batching and sampling move outputs even at temperature zero, so the repeated baseline runs learned in the baseline step define the bar and deterministic checks, JSON schema valid, required fields present, are the stable alarm. Seal the baseline with a signed timestamp before anyone looks at it, re-run comparisons daily and after provider announcements, keep the flipped items and their outputs as the evidence, and treat a pass-rate excursion outside that spread as the drift event (see: [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|frozen replay catches judge drift the score cannot see]]).

## Where it comes from

- [[notes-on-detecting-silent-model-drift-with-recorded-baselines-rightshold|Detecting silent model drift with recorded baselines… — Rightshold]]

## What this builds on

- [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|Frozen replay and falling human agreement catch judge drift the score cannot see]]
