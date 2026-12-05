---
type: "source-note"
title: "Notes on: Harness-Delta Attribution: What Evolves When We Talk About Harness Evolution?"
raw: "harness-delta-attribution-what-evolves-when-we-talk-about-harness-evolution"
url: "https://wenwen-d.github.io/blog/harness-delta-attribution/"
created_at: "2026-12-04T07:01:53Z"
updated_at: "2026-12-04T07:01:53Z"
created: "2026-12-04T07:01:53Z"
date: "2026-12-04"
---
- Archived full text: [[harness-delta-attribution-what-evolves-when-we-talk-about-harness-evolution|Full archived text, with credits]]
- Link: <https://wenwen-d.github.io/blog/harness-delta-attribution/>

## What it says

Harness-Delta Attribution (HDA) decomposes the score gain from harness evolution into three mechanisms: overfitting (task-specific shortcuts that do not transfer), test-time scaling (extra inference compute the baseline can match by budget-matching), and generalizable improvement (the residual). The authors evaluate Meta-Harness-style evolution with Claude Code (Opus 4.8) as proposer on LiveMath, CREATE, ALFWorld, and SWE-bench Verified. Most search-set gains come from overfitting or test-time scaling; held-out test gains are substantially smaller, and in 4 of 16 settings the train-selected harness performs worse than baseline on the held-out set. Validation-based selection reduces overfitting but leaves gains still 5.9-11.7 percent points below training gains.

## Claims drawn from this source

- **Harness evolution gains decompose into overfitting, test-time scaling, and generalizable improvement.** HDA computes T = S(Bcc) - S(B), O = S(E) - S(Eneutral), G = S(Eneutral) - S(Bcc), where Bcc is the baseline matched to the evolved harness's per-example budget and Eneutral is the evolved harness with detected shortcuts removed.
- **ALFWorld gains are 98% overfitting.** All five models reach 100% training success, but HDA attributes 98% of the aggregate gain to overfitting. The smallest-model harnesses become rule-based controllers that make no LLM calls, while larger-model harnesses encode similar benchmark-specific knowledge through prompts, templates, and deterministic rules.
- **LiveMath gains are 79% dataset-shortcut overfitting.** The option 'a stronger result can be proven' appears in 21 of 35 training questions and is always correct. The 0.8B harness improves from 2/35 to 29/35 correct, but 20 of the 27 added correct answers come from meta-option questions.
- **CREATE gains are mostly test-time scaling.** A call-matched baseline recovers 49% of the gain for Claude Haiku 4.5, and for Qwen3.6-35B-A3B the call-matched baseline outperforms the evolved harness.
- **SWE-bench Verified is where evolution produces the most faithful gains, mainly for weaker executors.** Validation-selected Qwen3-4B-Instruct-2507 improves held-out test from 4% to 22% (HDA: 62% residual, 15% overfitting, 23% test-time scaling); Qwen3-30B-A3B-Instruct-2507 train-selected lifts held-out test from 12% to 26% with O = 0%, T = 6%, G = 94%, and validation selection transfers further to 12% to 36%.
- **Strong executors see no held-out gain despite honest scaffolding.** Qwen3.6-27B rises from 77% to 85% on training but from 66% to 64% on test; Qwen3-Coder-30B-A3B-Instruct rises from 56% to 69% on training but drops from 40% to 34% on test, with validation selection recovering only part (to 44%).
- **Validation-based selection offers limited protection.** Compared with train-selected harnesses, val-selected harnesses improve test performance by +8.0% (ALFWorld), +0.8% (LiveMath), +8.0% (SWE-bench Verified), and -0.4 CU (CREATE), but remain 5.9%, 11.7%, 9.3%, and 9.3 CU below the corresponding training gains. Validation feedback reduces overfitting; it does not eliminate it.
- **Train-selected harnesses often regress on held-out tasks.** In 4 of the 16 settings, the train-selected harness performs worse than the baseline on the held-out set. ALFWorld's held-out gains look large but come from overfitting to dataset artifacts and data leakage, giving weak evidence of generalizable improvement.

## Entities mentioned

- [[Entities/Concept/generalizable-improvement|generalizable improvement]] (Concept)
- [[Entities/Concept/harness-delta-attribution|Harness-Delta Attribution]] (Concept)
- [[Entities/Concept/overfitting|overfitting]] (Concept)
- [[Entities/Concept/test-time-scaling|test-time scaling]] (Concept)
- [[Entities/Method/validation-based-selection|Validation-based selection]] (Method)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/qwen3-4b-instruct-2507|Qwen3-4B-Instruct-2507]] (Tool)
- [[Entities/Dataset/alfworld|ALFWorld]] (Dataset)
- [[Entities/Dataset/create|CREATE]] (Dataset)
- [[Entities/Dataset/livemath|LiveMath]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
