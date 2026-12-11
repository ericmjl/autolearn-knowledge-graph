---
type: "source-note"
title: "Notes on: How to build fast, efficient monitors for AI models using probes"
raw: "how-to-build-fast-efficient-monitors-for-ai-models-using-probes"
url: "https://www.goodfire.com/blog/probe-monitors-101"
created_at: "2026-12-11T16:03:32Z"
updated_at: "2026-12-11T16:03:32Z"
---

# Notes on: How to build fast, efficient monitors for AI models using probes

- Source: [[how-to-build-fast-efficient-monitors-for-ai-models-using-probes]]
- Link: <https://www.goodfire.com/blog/probe-monitors-101>

## What it says

Goodfire describes how to build fast, efficient activation-probe monitors for AI models. Probes read internal activations rather than surface text, add virtually no latency, and run continuously as the first line of defense in a monitor cascade. The post walks through the design choices: probe architecture (linear/logistic classifiers on the residual stream after a chosen layer), token position (reading the </think> token, which marks the end of hidden reasoning and sits just before the visible answer or tool call), and the training data (real transcripts or LLM-generated synthetic data). In one worked example, a logistic-regression probe at layer 31 reached 97% recall at 1% FPR, and with iteration reached 99% recall at 1% FPR, generalizing to unseen tasks. LLM judges and regex filters compared much worse (9% and 3% recall at 1% FPR), and probes are used in production by OpenAI, Anthropic, and Google DeepMind.

## Claims drawn from this source

- **Probes read internal activations, not surface text.** Activation probes read from a model's internal activations, the abstract brain patterns corresponding to the model's thoughts, rather than the surface text it generates.
- **Probes add virtually no latency and can run continuously in parallel.** Probes reuse activations the model is already computing, so they add virtually no latency and minimal marginal cost, and separate probes for different tasks (cybersecurity, CBRN, explicit content) can run simultaneously alongside the model.
- **Probes are the first line of defense in a monitor cascade.** Fast probes run continuously; flagged signals escalate to more intensive review such as an LLM chain-of-thought monitor, then trigger actions like rejecting a user request or stopping the model.
- **Reading the </think> token puts the alert just before the visible answer or tool call.** For a monitor concerned about model tool calls, the post settled on probing the </think> token, which marks the end of hidden reasoning and occurs just before the visible answer or tool call.
- **Architecture sweeps and layer selection matter.** Mid-late layers are typical, and probes may read the residual stream after a layer; a sweep across layers selected layer 31 in the worked example, and the probe is a logistic regression on that activation.
- **Synthetic data with accurate labels is the practical path.** When real transcripts are unavailable, the team generated synthetic data with an LLM (a few thousand datapoints, train/test split), and each training example pairs a transcript with a label.
- **Probe performance is measured as recall at a fixed FPR.** The post uses recall at a 1% false positive rate: the worked probe reaches 97% and, after several iterations, 99%, generalizing to unseen task types; the LLM judge scores 9% and the regex filter 3% on the same metric.
- **The interpretability agent Silico automates probe building.** Silico identifies judgment calls, writes a plan, and launches experiments autonomously to train and test probes, sweeping layers and architectures and evaluating generalization.
