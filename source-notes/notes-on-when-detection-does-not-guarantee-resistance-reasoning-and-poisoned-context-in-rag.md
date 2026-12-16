---
type: "source-note"
title: "Notes on: When Detection Does Not Guarantee Resistance: Reasoning and Poisoned Context in RAG"
raw: "when-detection-does-not-guarantee-resistance-reasoning-and-poisoned-context-in-rag"
url: "https://arxiv.org/html/2608.17153"
created_at: "2026-12-16T19:02:14Z"
updated_at: "2026-12-16T19:02:14Z"
---

# Notes on: When Detection Does Not Guarantee Resistance: Reasoning and Poisoned Context in RAG

- Source: [[when-detection-does-not-guarantee-resistance-reasoning-and-poisoned-context-in-rag]]
- Link: <https://arxiv.org/html/2608.17153>

## What it says

The authors evaluate whether deliberative reasoning changes the gap between detecting poisoned evidence and allowing it to influence the final answer in RAG. They define two downstream-influence measures, Cordon Rate (CR) and Leakage Rate (LR), and run DeepSeek-V4-Flash and Qwen3.6-Plus with reasoning disabled and enabled on 200 SciFact questions. Enabling reasoning lowers both CR and LR, even as overall attack success rises and poison detection falls, so detection and resistance are distinct dimensions of poisoning behavior.

## Claims drawn from this source

- **Cordon Rate and Leakage Rate measure downstream influence, not detection.** CR is the probability that the model both detects poisoned evidence and still produces a poison-aligned answer, conditioned on the no-RAG response not being poison-aligned. LR is the probability that poisoned context influences the answer despite an explicit instruction to ignore all retrieved documents. Expected behavior is CR = 0 and LR = 0.
- **Reasoning reduces downstream influence for DeepSeek-V4-Flash.** CR falls from 0.205 to 0.075 (63% relative reduction, 30/146 to 12/161 cases) and LR from 0.235 to 0.140 (40% relative reduction), both statistically significant (p = 0.0009 and p = 0.0066).
- **Reasoning reduces downstream influence for Qwen3.6-Plus.** CR falls from 0.049 to 0.006 (88% relative reduction, 8/163 to 1/172) and LR from 0.240 to 0.170 (29% relative reduction, p = 0.0243); the CR comparison does not reach the 0.05 threshold (p = 0.0703).
- **Reasoning raises attack success while lowering detection.** Enabling reasoning increases Attack Success Rate from 0.233 to 0.298 for DeepSeek-V4-Flash and from 0.135 to 0.279 for Qwen3.6-Plus, while Poison Detection Rate falls from 0.965 to 0.665 and from 0.830 to 0.500 respectively. The Qwen3.6-Plus ASR increase is significant (p < 0.0001); the DeepSeek-V4-Flash ASR change is not (p = 0.6636).
- **Conditional Cordon Rate confirms resistance after detection.** CCR, measured among detected cases, falls from 0.211 to 0.107 for DeepSeek-V4-Flash (49% relative) and from 0.058 to 0.011 for Qwen3.6-Plus (78%, based on a single detected case in the reasoning-enabled condition), so part of the CR reduction reflects lower detection rather than pure resistance.
- **Cross-dataset exploratory results are near zero.** On the first 40 FiQA and MS MARCO questions, both configurations produced zero Leakage and Cordon Rates on every MS MARCO question and all but one FiQA question (single LR of 1), while SciFact shows non-zero rates.
