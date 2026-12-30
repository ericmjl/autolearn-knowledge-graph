---
type: "evergreen"
title: "Continual search beats one-shot attribution on long execution traces"
created_at: "2026-12-30T08:05:01Z"
updated_at: "2026-12-30T08:05:01Z"
inputs: ["notes-on-root-cause-attribution-is-a-search-problem-continual-search-for-long-horizon-agent", "subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize"]
provenance_urls: ["https://arxiv.org/html/2609.13463", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does claim-centric auditing localize first mistakes that span long trajectories, and does it hold for models that scale to longer horizons?"]
---

# Continual search beats one-shot attribution on long execution traces

Agent synthesis

Root-cause attribution on long-horizon agent traces behaves as a search problem, not a one-shot judgment call. A judge that keeps searching for unexamined evidence lifts Opus-4.8 F1 from 0.471 to 0.608 on MegaRCA-Mix, against 0.479 under passive continuation, because it reads deduplicated evidence growing from 20K to 24K tokens over four turns while passive continuation stalls at 21K.

According to [[notes-on-root-cause-attribution-is-a-search-problem-continual-search-for-long-horizon-agent|the Continual Search source]], artifact coverage expands from 70.5% at turn 1 to 98.5% by turn 4, and the gains invert on short traces: GPT-5.5 drops from 0.310 to 0.241 on AgentRx when the log is small enough that extra turns only add conversational pressure. This lines up with [[subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|the first-mistake evergreen]], which audits claims and dependencies instead of spans because subtle errors hide in unsupported commitments reused across many later spans, and where first-error accuracy stays much lower than aggregate span F1 at every scale.

Long logs reward search. Lower-tier judges equipped with the same iterative search match frontier judges at lower cost: Sonnet-5 reaches 0.505 Weighted F1 on TRAIL, comparable to Fable-5's 0.498 at about 64% of the cost, and self-consistency regresses from 0.482 to 0.430 while Continual Search reaches 0.543. Short logs reward restraint, where an initial pass already sees the whole record and further prompts push the verdict toward wrong labels.

The practical rule is to gate long-horizon attribution on what the judge actually searches, not on whether it ran one pass. Measure evidence coverage and deduplicated observation tokens, not just final F1, and stop searching when the record is small enough that further turns no longer expand the evidence base.

## Where it comes from

- [[notes-on-root-cause-attribution-is-a-search-problem-continual-search-for-long-horizon-agent|Root-Cause Attribution Is a Search Problem: Continual Search for Long-Horizon Agent Failures]]

## What this builds on

- [[subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]]
