---
type: "evergreen"
title: "A judge's honesty is a standing measurement, not a launch-day event"
created_at: "2026-12-20T10:13:28Z"
updated_at: "2026-12-20T10:13:28Z"
inputs: ["notes-on-how-to-read-and-interpret-classical-llm-metrics-vs-llm-judge-metrics", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://scorable.ai/post/llm-metrics-how-to-interpret-results", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How often should a production faithfulness judge be re-calibrated, and what sample size drives the human-label calibration?"]
---

# A judge's honesty is a standing measurement, not a launch-day event

Agent synthesis

A judge's honesty is a standing measurement against a frozen standard, not a launch-day event. The mechanism is layered: a held-out golden set scored monthly with the same judge version isolates judge drift from application drift, since outputs rarely change month to month while the judge behind them can; a 50-example subset of the calibration set rescored monthly buys the deviation signal; a hand re-check of 100 to 200 examples quarterly re-verifies judge-vs-human agreement against the human-labeled standard; and a weekly sample of 20 production outputs catches failure modes the scorecard never shows. The cadence and sample sizes come from [[notes-on-how-to-read-and-interpret-classical-llm-metrics-vs-llm-judge-metrics|the source]].

[[calibrated-judges-not-trusted-ones-keep-evaluation-honest|The calibrated-judges note]] supplies the front door: discriminability above the contrast bar, self-preference below the bound, human agreement above 0.80 before the judge grades thousands of answers. [[notes-on-how-to-read-and-interpret-classical-llm-metrics-vs-llm-judge-metrics|The new source]] supplies the backstop that keeps those three numbers honest once launch day is over. All three can hold at launch and still decay: a silent provider swap or a prompt edit moves judge agreement while the launch-day screens stay green, because the screens check calibration, not drift. The synthesis is a pinned front door plus a measured backstop, with thresholds anchored to user-visible outcomes rather than absolute scores, such as no more than 5% of traffic below faithfulness 0.75 in a 24-hour window, the level where the judge agreed with humans at 87% at deployment.

Run the monthly 50-example rescore, the quarterly hand re-check, and the weekly production sample as standing jobs, and read the agreement number against the frozen standard every time rather than against today's output mix. Normalize everything to 0-1 so the judge's 0.82 faithfulness composes with the classical backstop, and treat any judge with no cadence attached, even a perfectly calibrated one, as one incident away from a stale calibration. (see: [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|judges need calibration against human labels and re-calibration after upgrades]])

## Where it comes from

- [[notes-on-how-to-read-and-interpret-classical-llm-metrics-vs-llm-judge-metrics|How to read and interpret classical LLM metrics vs. LLM-judge metrics?]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]
