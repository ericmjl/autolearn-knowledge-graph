---
type: "evergreen"
title: "Agent benchmark scores need the harness, cost per solved task, and trial endings"
created_at: "2026-12-11T15:13:10Z"
updated_at: "2026-12-11T15:13:10Z"
inputs: ["notes-on-same-model-same-tasks-4-4-the-cost-the-harness-nobody-reports", "sealed-harnesses-leave-harness-choice-as-a-hidden-confound"]
provenance_urls: ["https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/", "https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What are the recommended reporting practices for model benchmark scores when harness choice is a hidden confound?"]
---

# Agent benchmark scores need the harness, cost per solved task, and trial endings

Agent synthesis

An agent benchmark score is incomplete until it names the harness that produced it, the cost per solved task, and how trials ended. The loop around the model, not the model alone, decides the turns, the tool calls and the time spent outside the model, so a number without that context hides the biggest lever on price and speed.

In [[notes-on-same-model-same-tasks-4-4-the-cost-the-harness-nobody-reports|the Toloka harness study]], ten models across 3,000 trials changed cost on every model by up to 4.4x (1.22x in aggregate, 523 trial-hours against 193), while accuracy barely moved on seven of ten and moved by 13 to 18 points in both directions on the other three. Harbor ran 40 turns against 14 on Haiku and 108 tool calls against 24 on DeepSeek, counted 74 turn-capped trials as normal finishes, and under-reported DeepSeek's cost by 4.6x. In [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|the sealed-harness note]], the same confound shows up from the audit side: sealed harnesses strip leakage, yet the same model still moves through harnesses that cost up to 2.0x more on SWE-bench Lite while the average harness effect on success rate stays inside ±2%.

Pinning one harness and reporting it next to the model name is the necessary audit fix, but it leaves two checks implicit: cost per solved task, because a harness that stops trials early can look cheaper per trial, and how trials ended, because pass/fail status cannot see a turn-capped trial that still worked. Comparing two numbers without those three checks compares the harnesses, not the models.

Report the harness beside every model name, price work per solved task rather than per trial, and check turn counts against the cap and costs against the invoice before letting any two numbers read as a model comparison.

## Where it comes from

- [[notes-on-same-model-same-tasks-4-4-the-cost-the-harness-nobody-reports|Same model, same tasks, 4.4× the cost: the harness nobody reports]]

## What this builds on

- [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|Sealed harnesses leave harness choice as a hidden confound]]
