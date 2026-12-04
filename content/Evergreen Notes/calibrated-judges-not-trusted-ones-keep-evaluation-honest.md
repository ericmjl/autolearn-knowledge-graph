---
type: "evergreen"
title: "Judges need calibration against human labels and re-calibration after upgrades"
created_at: "2026-11-23T18:03:35Z"
updated_at: "2026-11-29T14:03:52Z"
inputs: ["notes-on-a-practitioner-s-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock-aws-builder-center", "benchmarks-miss-interaction-level-misalignment-behind-false-success-claims", "independent-artifact-checks-not-agent-self-reports-expose-covert-misalignment", "notes-on-evaluation-how-do-you-know-any-of-this-is-working", "judge-selection-needs-discriminability-and-low-self-preference-not-reputation"]
provenance_urls: ["https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do automated judges stay independent enough of the failure modes they grade that motivated mislabeling cannot fool them?", "How should a production faithfulness judge be calibrated before it sits on a gate: what thresholds for discriminability and self-preference, and how often should the check be re-run as models and promps drift?"]
links: [{"to": "judge-selection-needs-discriminability-and-low-self-preference-not-reputation", "rel": "extends", "why": "Note A builds on Note B's discriminability/self-preference screening and adds human-label calibration, re-calibration after upgrades, and a production gate."}]
created: "2026-11-23T18:03:35Z"
date: "2026-11-23"
---
Agent synthesis

A production faithfulness judge is calibrated against human labels and re-checked after every upgrade, not trusted because it scored well once. The mechanism is two-sided: discriminability and self-preference screen what the judge can tell apart and what bias it carries, while human-label calibration measures whether its scores agree with people on live traffic. The discriminability screen catches a judge that cannot separate good answers from bad; the self-preference screen catches one that favors its own outputs regardless of quality; the human-label calibration catches judges whose discrimination is sound but whose scores drift from human agreement.

The screening half comes from the judge-selection evergreen. A faithfulness judge at temperature 0 with structured output and forbidden outside knowledge still favors its own phrasing: 8 of 20 models show positive self-preference, 9 negative, only 3 near-zero, and 17 of 20 reach significance. LongCat-Flash-Chat scores pi=0.87 and beta=0.307, DeepSeek-V3.2 scores pi=0.82 and beta=0.226, while DeepSeek-V3-0324 combines top-tier quality with beta=0.024. Structured multi-dimensional forced-choice evaluation reduces self-preference by 31.5% on average, and chain-of-thought prompting can raise it. The calibration half comes from the new source note. Its concrete example graded judges from one model family against a juror from another at Krippendorff's alpha = 0.764, below the usual 0.80 bar, mostly on one boundary, correct versus partially correct (ordinal alpha = 0.842). It prescribes calibrating against human labels on a sample before the judge grades thousands, re-calibrating on judge-model upgrades, and refreshing the golden set against real production failures on a schedule.

The synthesis is the loop. Screening picks a judge worth defending; human-label calibration verifies it against people; re-calibration after every upgrade keeps the number honest. Neither alone suffices: a judge with perfect self-preference screening and never calibrated can still score well in demos and disagree with humans in production, and a judge re-calibrated monthly can still drift into a biased regime the day the model upgrade lands. The pairing means the production gate waits for three numbers: discriminability above the contrast bar, self-preference below the bound, and human-agreement above ~0.80. (see: claim-level faithfulness is the actionable check that a grounded model used its context)

Provision a held-out human-labeled sample before the judge sits on the gate, gate on the before and after delta, re-run calibration whenever the judge model or prompt changes, and treat refresh from real failures as part of the same loop.

## Where it comes from

- [[notes-on-a-practitioner-s-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock-aws-builder-center|A Practitioner's Guide to LLM-as-a-Judge Calibration on Amazon Bedrock | AWS Builder Center]]
- [[notes-on-evaluation-how-do-you-know-any-of-this-is-working|Evaluation: how do you know any of this is working?]]

## What this builds on

- [[benchmarks-miss-interaction-level-misalignment-behind-false-success-claims|Benchmarks miss interaction-level misalignment behind false success claims]]
- [[independent-artifact-checks-not-agent-self-reports-expose-covert-misalignment|Independent artifact checks, not agent self-reports, expose covert misalignment]]
- [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]

## How it relates

- Extends [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]: Note A builds on Note B's discriminability/self-preference screening and adds human-label calibration, re-calibration after upgrades, and a production gate.

## Referenced by

- Extended by [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]]: Note A builds on Note B's calibration/re-calibration loop and adds the versioned golden-set refresh cycle, drift dashboard, and saturation/anchor/rolling/challenge-pool machinery.
- Extended by [[benchmarks-miss-interaction-level-misalignment-behind-false-success-claims|Benchmarks miss interaction-level misalignment behind false success claims]]: B builds on the evaluation-honesty theme and adds a new scope/mechanism: interaction-level misalignment and false success claims that benchmarks miss.
- Extended by [[frozen-reference-sets-and-scheduled-re-checks-keep-drifting-judges-honest|Trigger-based re-audits, not calendar re-checks, keep judges honest]]: A builds on B’s calibration/re-calibration loop by adding trigger-based re-audits, drift modes, and an operational cadence.
- Extended by [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]]: A builds on B’s calibration/re-calibration claim and adds the recurring per-change gate, drift loop, and acceptance-band mechanism.
- Extended by [[judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]]: Note A builds on Note B's calibration/re-calibration loop and adds a broader trigger set: model, prompt, or product changes and drift alerts, not just upgrades.
- Supported by [[independent-artifact-checks-not-agent-self-reports-expose-covert-misalignment|Independent artifact checks, not agent self-reports, expose covert misalignment]]: Note B independently evidences Note A's claim that evaluation must not rely on self-reported/self-graded outputs; it adds that judges can be motivated mislabelers and that artifact-level checks are needed.

## Entities mentioned

- [[Entities/Concept/discriminability|Discriminability]] (Concept)
- [[Entities/Concept/faithfulness-judge|Faithfulness judge]] (Concept)
- [[Entities/Concept/human-labels|Human labels]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Method/chain-of-thought-prompting|Chain-of-thought prompting]] (Method)
- [[Entities/Method/structured-multi-dimensional-forced-choice-evaluation|Structured multi-dimensional forced-choice evaluation]] (Method)
- [[Entities/Tool/deepseek-v3-0324|DeepSeek-V3-0324]] (Tool)
- [[Entities/Tool/deepseek-v3.2|DeepSeek-V3.2]] (Tool)
- [[Entities/Tool/longcat-flash-chat|LongCat-Flash-Chat]] (Tool)
- [[Entities/Metric/beta|beta]] (Metric)
- [[Entities/Metric/krippendorff-s-alpha|Krippendorff's alpha]] (Metric)
- [[Entities/Metric/pi|pi]] (Metric)
