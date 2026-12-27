---
type: "evergreen"
title: "Calibrated judges still need scheduled replay before scores gate release"
created_at: "2026-12-27T04:09:22Z"
updated_at: "2026-12-27T04:09:22Z"
inputs: ["notes-on-how-to-calibrate-an-llm-judge-learnetto", "frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see"]
provenance_urls: ["https://learnetto.com/calibrate-llm-judge", "https://arize.com/glossary/evaluation-drift/", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What's the right cadence and threshold for re-scoring a judge on a frozen replay suite before scores are allowed to gate releases?"]
---

# Calibrated judges still need scheduled replay before scores gate release

Agent synthesis

Scores gate a release only when calibration meets replay. Calibration settles whether the judge was built right; a scheduled frozen re-score settles whether it still measures what the team cares about. The two questions are asked on the same rhythm and neither answers the other.

According to [[notes-on-how-to-calibrate-an-llm-judge-learnetto|the calibration source]], the build-time gate is a calibration workflow built around one observable criterion, not a bag of mixed scores. The reference set must span clear passes, failures, borderline cases and costly slices, with at least two reviewers labeling an overlap and disagreements adjudicated. The judge runs blind on pinned prompt and schema, errors are read as a confusion matrix with failure recall rather than one agreement percentage, presentation bias is probed with label-preserving transformations, and the prompt is frozen before the held-out confirmation run. A production sample is relabeled when traffic, task policy, generator model or judge version changes, and the judge version is written beside every reported result.

That protocol answers the build-time question. It does not answer the drift question, and the drift question is the one that bites over time. [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|The frozen-replay evergreen]] pins the instrument: a pinned judge version, a frozen regression suite plus a rotating set refreshed from production records every few weeks, a fixed-cadence re-score, and falling scorer-to-human agreement as the clearest single signal that the instrument moved. The frozen replay answers whether the instrument moved; the agreement audit answers whether the human reference is still reachable. Pairing the halves makes the gate two-sided: a judge does not gate release until both halves agree the yardstick still measures the right thing.

Run both halves on the same rhythm. Calibrate against a balanced human set, confirm on held-out cases, freeze the prompt, then re-score a frozen suite on a fixed cadence and on every policy, traffic or model-version change. Wire falling agreement and rising panel disagreement into the release gate, because a gain on the tuning examples proves nothing without the held-out confirmation and a high headline proves nothing without the replay. A judge that must gate release gets replay on change, not just on a calendar.

## Where it comes from

- [[notes-on-how-to-calibrate-an-llm-judge-learnetto|How to Calibrate an LLM Judge | Learnetto]]

## What this builds on

- [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|Frozen replay and falling human agreement catch judge drift the score cannot see]]
