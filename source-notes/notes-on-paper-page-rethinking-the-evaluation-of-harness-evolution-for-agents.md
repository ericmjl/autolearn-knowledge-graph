---
type: "source-note"
title: "Notes on: Paper page - Rethinking the Evaluation of Harness Evolution for Agents"
raw: "paper-page-rethinking-the-evaluation-of-harness-evolution-for-agents"
url: "https://huggingface.co/papers/2607.12227"
created_at: "2026-12-10T03:09:33Z"
updated_at: "2026-12-10T03:09:33Z"
---

# Notes on: Paper page - Rethinking the Evaluation of Harness Evolution for Agents

- Source: [[paper-page-rethinking-the-evaluation-of-harness-evolution-for-agents]]
- Link: <https://huggingface.co/papers/2607.12227>

## What it says

The paper revisits how automatic harness evolution is evaluated and argues that the current protocol conflates real harness design gains with repeated test-time search. Search and final evaluation share the same public benchmark, reported gains risk overfitting to that task set, and on Terminal-Bench 2.1 with GPT-5.4 and Claude Opus 4.6 the evolved harness does not consistently beat simple test-time scaling baselines under matched feedback and inference budgets. With search and evaluation tasks separated, gains on held-out tasks stay marginal. The authors argue the takeaway is not that harness evolution is ineffective but that its benefits need fair evaluation: matched budgets, strong baselines, and benchmarks that are genuinely sensitive to harness design.

## Claims drawn from this source

- **Harness evolution fails to consistently beat test-time scaling baselines.** On Terminal-Bench 2.1, automatic harness evolution does not consistently outperform simple test-time scaling methods, either with or without unit test feedback.
- **Same-benchmark search and evaluation conflate gain and adaptation.** Harness evolution methods search for harness configurations using unit test cases drawn from the same benchmarks on which final performance is reported, so reported gains may reflect adaptation to the evaluation instances rather than generalizable harness design.
- **Gains collapse on held-out tasks.** When the search and evaluation tasks are separated, the evolved harness provides only marginal improvements on held out tasks.
- **Fair evaluation needs matched budgets and sensitive benchmarks.** The authors recommend fair experimental setups, strong baselines with comparable budgets, and benchmarks that are genuinely sensitive to harness design before trusting a reported gain.
