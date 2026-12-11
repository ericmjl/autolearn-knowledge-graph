---
type: "evergreen"
title: "Probes read the reasoning boundary to fire before the tool call"
created_at: "2026-12-11T16:12:48Z"
updated_at: "2026-12-11T16:12:48Z"
inputs: ["notes-on-how-to-build-fast-efficient-monitors-for-ai-models-using-probes", "probe-first-alerts-often-arrive-too-late-to-interrupt-the-action"]
provenance_urls: ["https://www.goodfire.com/blog/probe-monitors-101", "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["What architectures or training approaches make activation probes fire earlier, before consequential actions?"]
---

# Probes read the reasoning boundary to fire before the tool call

Agent synthesis

Probing the </think> token, where hidden reasoning ends and the visible answer or tool call begins, moves the first alert from after the action to before it. The mechanism is causal: the model commits to the action inside the reasoning it hides, so a probe on that boundary sees the commitment while the action is still interruptible. In [[notes-on-how-to-build-fast-efficient-monitors-for-ai-models-using-probes|the Goodfire source]], the worked monitor reads the residual stream after layer 31 and runs a logistic regression, reaching 97% recall at 1% FPR, rising to 99% recall at 1% FPR after repeated Silico iterations, including on task types outside the training set.

In [[probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|the late-first-alert note]], 68.1% of first alerts arrive during reasoning and 19.6% in tool results, so an alert that fires after the action can only act after the fact. [[notes-on-how-to-build-fast-efficient-monitors-for-ai-models-using-probes|The Goodfire source]] places the build-side answer at the </think> token, chosen after a quick candidate experiment, and holds the false-alarm floor near 1% so the expensive LLM judge sees only the uncertain cases. The probe is the first line of defense in a cascade, so the time it fires decides whether escalation can stop the action or only log it.

Use the read position as a design choice next to accuracy: sweep layers and token positions during training, keep the false-alarm floor low enough to gate the expensive judge, and let flagged cases escalate to review instead of pausing only after the fact.

## Where it comes from

- [[notes-on-how-to-build-fast-efficient-monitors-for-ai-models-using-probes|How to build fast, efficient monitors for AI models using probes]]

## What this builds on

- [[probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|Probe first alerts often arrive too late to interrupt the action]]
