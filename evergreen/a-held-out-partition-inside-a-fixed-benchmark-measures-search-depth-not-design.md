---
type: "evergreen"
title: "A held-out partition inside a fixed benchmark measures search depth, not design"
created_at: "2026-12-20T07:10:54Z"
updated_at: "2026-12-20T07:10:54Z"
inputs: ["notes-on-automatic-harness-evolution-fails-to-beat-simple-test-time-scaling-the-behavioral-layer", "a-held-out-partition-inside-the-benchmark-hides-harness-overfitting"]
provenance_urls: ["https://behaviorlayer.ai/signal/harness-evolution-evaluation", "https://arxiv.org/html/2611.33757v1", "https://arxiv.org/html/2608.06301v1", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["Does a held-out partition inside the benchmark survive distribution shift across time when the target benchmarks themselves evolve?"]
---

# A held-out partition inside a fixed benchmark measures search depth, not design

Agent synthesis

A held-out partition inside a fixed benchmark measures search depth, not design: gains stay marginal when search and scoring share the same task protocol and no budget-matched reference is tested. On the Terminal-Bench 2.1 split from [[notes-on-automatic-harness-evolution-fails-to-beat-simple-test-time-scaling-the-behavioral-layer|the new source]], the best evolved harness gained 1.2 points on Claude Opus 4.6, 0.0 on GPT-5.4 and 0.6 on average across 34 held-out tasks from 45 training and 10 validation, while plain parallel sampling beat it on the same tasks: 72.3 versus 67.4 pass@1 without unit-test feedback and 86.0 versus 75.8 with unit tests. The mechanism behind the gap runs from advisory prose to runtime enforcement. The meta agent starts by adding behavioral rules to the system prompt and long-term memory; when that advisory text plateaus, it escalates to middleware that turns rules into turn-budget trackers and finalization gates that block completion when deliverables are missing or unverified. That regression economics framing comes from [[a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|the held-out partition evergreen]]: a partition that shares distribution, repositories and failure modes with the search set never tests transfer, and the matched-budget baseline is what separates a search gain from reusable design. A benchmark-internal partition cannot survive time either, since the next target drifts away from the tasks that drove the gain and the score never gets re-measured against a frozen reference. Ship the evolved harness only when it clears the budget-matched reference on held-out tasks; a gain that collapses to a point or two on that split is depth in the search, not design.

## Where it comes from

- [[notes-on-automatic-harness-evolution-fails-to-beat-simple-test-time-scaling-the-behavioral-layer|Automatic Harness Evolution Fails to Beat Simple Test-Time Scaling · The Behavioral Layer]]

## What this builds on

- [[a-held-out-partition-inside-the-benchmark-hides-harness-overfitting|A held-out partition inside the benchmark hides harness overfitting]]
