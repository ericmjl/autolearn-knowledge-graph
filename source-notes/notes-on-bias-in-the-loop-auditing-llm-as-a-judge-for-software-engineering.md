---
type: "source-note"
title: "Notes on: Bias in the Loop: Auditing LLM-as-a-Judge for Software Engineering"
raw: "bias-in-the-loop-auditing-llm-as-a-judge-for-software-engineering"
url: "https://arxiv.org/html/2604.16790"
created_at: "2026-12-09T08:09:39Z"
updated_at: "2026-12-09T08:09:39Z"
---

# Notes on: Bias in the Loop: Auditing LLM-as-a-Judge for Software Engineering

- Source: [[bias-in-the-loop-auditing-llm-as-a-judge-for-software-engineering]]
- Link: <https://arxiv.org/html/2604.16790>

## What it says

An audit of LLM-as-a-Judge for software engineering across CodeGen, CodeRepair, and TestGen (5,352 good-bad pairs, three judges). Code candidates are evaluated pairwise; the study forces the judge to answer with a bias cue injected while holding the code evidence fixed. It measures two reliability dimensions: prompt-induced accuracy sensitivity (RQ1, twelve code-specific biases) and test-retest repeatability (RQ2, Consistency Rate plus a structured-verdict answer rate). Findings: accuracy flips sign under the same cue depending on which position holds the gold answer, repeatability inflates under strong cues without improving correctness, structured-verdict answer rates separate code-specialized judges from generic ones, and TestGen is the most fragile setting.

## Claims drawn from this source

- **Twelve code-specific bias cues flip the judge's accuracy sign depending on which position holds the gold answer.** Under fixed evidence, cues like CoT, Authority, Refined, and Sentiment drive near-ceiling accuracy when the gold answer is at position A and collapse on the gold answer at position B (e.g. Qwen2.5-Coder-3B saturates on Sentiment/Refined at A and approaches floor at B), while verbosity flips toward B.
- **Bias sensitivity is task-dependent, with TestGen the most fragile.** CodeRepair is the most robust task, TestGen the most cue-sensitive (Qwen2.5-Coder-3B overall accuracy spreads 25.36 to 88.12 across biases; Qwen3-4B shows TestGen hard-case drops under several biases).
- **Consistency Rate inflates under strong cues without improving correctness.** Qwen2.5-Coder-3B shows a baseline CR of 58.57 on CodeGen, 65.75 on CodeRepair, and 50.36 on TestGen (near-random), rising to roughly 86 under Sentiment. CR flattens across difficulty under such cues. High CR reflects anchoring on the cue, not reliable judging.
- **Difficulty stratifies reliability; hard items are the least stable.** In the no-bias setting, CR peaks for Easy and declines for Medium and Hard; for TestGen hard items under various biases CR lands in the high 50s to mid 70s, and under no-bias TestGen Medium falls to 47.15.
- **Structured-verdict answer rate is a distinct reliability dimension.** Qwen2.5-Coder-3B returns a well-formed A/B verdict on ~99% of inputs; the generic Qwen3-4B only answers ~49% of CodeGen, ~42% of CodeRepair, and ~41% of TestGen (44.37% overall), otherwise generating free-form text until the context limit is reached.
- **Closed-source judges are equally biased and also difficulty-dependent.** GPT reaches 79.98 (CodeGen), 82.93 (CodeRepair), and 77.46 (TestGen) under the no-bias prompt, but prompt cues still shift decisions: Model-name lifts CodeRepair to 86.27 while dropping TestGen to 62.51 (-14.95).
- **A robust audit cannot rely on accuracy alone.** Report mean or median accuracy across repeated runs with statistical details, plus swap-order and bias-vs-no-bias stress tests; disagreement between repeated runs, positional swaps, or bias and no-bias settings triggers escalation to compilation, tests, static analysis, or human adjudication.
- **The pairwise A/B protocol does not automatically transfer to long-form regimes.** The authors report results may not generalize to long-form code reviews, multi-candidate ranking, chain-of-thought exposure, or tool-augmented judging, and treat the study as a lower bound on bias sensitivity for those regimes.
