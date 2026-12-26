---
type: "evergreen"
title: "Windowed drift monitoring is the fence that catches a frozen eval set lying"
created_at: "2026-12-26T23:09:56Z"
updated_at: "2026-12-26T23:09:56Z"
inputs: ["notes-on-github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four", "a-golden-set-detached-from-live-traffic-becomes-a-green-lie"]
provenance_urls: ["https://github.com/sonal0212/model-governance-gate", "https://tianpan.co/blog/2026/04/19/eval-set-decay-benchmark-drift", "https://openrouter.ai/blog/tutorials/building-a-golden-eval-dataset-from-production-traffic/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How can production coverage drift against a frozen eval set be measured and alerted continuously?"]
---

# Windowed drift monitoring is the fence that catches a frozen eval set lying

Agent synthesis

Windowed drift monitoring closes the gap between a frozen eval set and live traffic: the frozen set measures where the model was, the monitor measures where the traffic went. In [[notes-on-github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four|the governance gate]], inference events stream through count-based tumbling windows of 200 events against a fixed reference window, and each window computes max feature PSI over input text features (length, token count, digit and uppercase ratio), PSI on the output-label mix, the OOV rate, accuracy, and p95 latency. The check is effect-size first: KS alone only warns, because at high volume it flags trivial differences, so the gate alerts on PSI >= 0.25 rather than on a p-value.

According to [[a-golden-set-detached-from-live-traffic-becomes-a-green-lie|the golden-set drift note]], the set decays toward useless because real traffic diverges from the snapshot. In [[notes-on-github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four|the governance gate]], that decay becomes a measurable stream: when a window crosses the PSI threshold or accuracy falls below the 90% floor, the model is flagged for re-evaluation, tagged mgg.needs_reevaluation=true in the registry, and rolled back with a reason that lands in the hash-chained audit log.

The two layers answer different half-questions. According to [[a-golden-set-detached-from-live-traffic-becomes-a-green-lie|the golden-set drift note]], the grading unit stays honest for a release: pass rates published with coverage heatmaps and eval versions. In [[notes-on-github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four|the governance gate]], the production stream keeps being watched between releases, in rolling windows with PSI at 0.25, a 90% accuracy floor, and a machine-readable re-evaluation flag. The frozen set watches expected outputs; the monitor watches inputs, label mix and OOV. Drift in inputs is what a frozen golden set never sees, so the monitor is the fence that catches the set lying.

Keep the frozen regression baseline for comparability, publish eval versions with pass rates, run the monitor in rolling windows with effect-size thresholds, and treat the re-evaluation flag as a trigger for a new golden set, not an excuse to ignore the drift.

## Where it comes from

- [[notes-on-github-sonal0212-model-governance-gate-model-prompt-registry-with-evaluation-gates-four|GitHub - sonal0212/model-governance-gate: Model/prompt registry with evaluation gates, four-eyes approval, drift monitoring (PSI/KS), rollback and a tamper-evident audit trail.]]

## What this builds on

- [[a-golden-set-detached-from-live-traffic-becomes-a-green-lie|A golden set detached from live traffic becomes a green lie]]
