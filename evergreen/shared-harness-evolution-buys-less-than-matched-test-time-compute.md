---
type: "evergreen"
title: "Shared-harness evolution buys less than matched test-time compute"
created_at: "2026-12-20T09:17:10Z"
updated_at: "2026-12-20T09:17:10Z"
inputs: ["notes-on-rethinking-harness-evolution-why-test-time-scaling-still-beats-automatic-harness-design", "frozen-harness-gains-live-in-recurrent-verbalizable-control-failures"]
provenance_urls: ["https://octagono.org/blog/rethinking-harness-evolution/", "https://arxiv.org/html/2609.02889", "https://arxiv.org/html/2608.08466", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["How do transient-error circuit-breaker thresholds interact with agent harness evolution budget splitting?"]
---

# Shared-harness evolution buys less than matched test-time compute

Agent synthesis

Shared-harness evolution buys less than matched test-time compute: the visible gain is mostly the statistical benefit of repeated sampling, not better harness design. According to [[notes-on-rethinking-harness-evolution-why-test-time-scaling-still-beats-automatic-harness-design|the rethinking-harness source]], parallel sampling reaches 72.3% average on Terminal-Bench 2.1 without unit tests while shared-harness evolution drops to 67.4%, and on pass@5 sequential refinement leads at 91.8% while shared-harness evolution reaches only 86.2%. The meta agent emits rational edits, prompt rules that target recurring failure patterns, middleware turn-budget trackers and finalization gates, and tool-guidance corrections, but most of these edits encode information a competent agent rediscovers within a single rollout, so on a 45-10-34 split the evolved harness gains 1.2 points on Claude Opus 4.6, 0.0 on GPT-5.4, and an average 0.6 over the initial harness.

The same budget logic shows up inside the harness rather than across runs. In [[frozen-harness-gains-live-in-recurrent-verbalizable-control-failures|the budget-splitting note]], a four-slot decomposition splits an iso-budget of 64 rollouts into 16 per slot, and the full-harness gain of +0.015 sits an order of magnitude below the sum of single-slot gains (+0.164), because every slot freezes empty at the accept-and-rescore floor; concentrating the budget on the control slot recovers 0.119 held-out success. The binding constraint is where the compute lands, not whether the harness evolved in the first place. The trap inside the harness is the same mechanism operating at a finer grain than the shared-harness search.

Re-check an evolved harness against a compute-matched baseline before trusting it: report pass@1 alongside pass@5, keep the eval tasks disjoint from the search tasks, and concentrate the budget where failures are recurrent rather than spreading it across empty slots. (see: [[frozen-harness-gains-live-in-recurrent-verbalizable-control-failures|frozen harness gains live in recurrent, verbalizable control failures]])

## Where it comes from

- [[notes-on-rethinking-harness-evolution-why-test-time-scaling-still-beats-automatic-harness-design|Rethinking Harness Evolution: Why Test-Time Scaling Still Beats Automatic Harness Design]]

## What this builds on

- [[frozen-harness-gains-live-in-recurrent-verbalizable-control-failures|Frozen harness gains live in recurrent, verbalizable control failures]]
