---
type: "source-note"
title: "Notes on: How to evaluate multi-turn conversations - Blog - Braintrust"
raw: "how-to-evaluate-multi-turn-conversations-blog-braintrust"
url: "https://www.braintrust.dev/blog/multi-turn-scoring"
created_at: "2026-12-22T12:01:57Z"
updated_at: "2026-12-22T12:01:57Z"
---

# Notes on: How to evaluate multi-turn conversations - Blog - Braintrust

- Source: [[how-to-evaluate-multi-turn-conversations-blog-braintrust]]
- Link: <https://www.braintrust.dev/blog/multi-turn-scoring>

## What it says

Braintrust's guidance on evaluating multi-turn conversations: single-turn scoring of each reply handles brand alignment and tone per response, but conversation-level failure modes (dropped context, circular exchanges, unresolved issues) only surface when the full thread is scored as a whole. Logging uses a shared span id nesting turns under one trace, with both a span-scoped brand-alignment scorer and a trace-scoped conversation-quality scorer, both LLM-as-a-judge, run offline or as online scoring rules, plus Topics clustering to aggregate traces into digestible buckets.

## Claims drawn from this source

- **Single-turn scoring misses conversation-level failures.** Single-turn evals cannot tell whether a bot asked for the same information twice, contradicted itself later, or kept the customer in a polite loop for ten minutes without resolving anything.
- **Two scoring layers are needed.** Single-turn scoring (brand alignment per response, A=100%, B=50%, C=0%) and multi-turn scoring (conversation-level resolution, Yes=100%, No=0%) measure different things and can diverge in either direction.
- **Shared span ID enables trace grouping.** Nesting all turns under one conversation trace via a shared span ID makes multi-turn scoring possible; without it, a four-turn conversation logs as four unrelated rows.
- **Judge calls nest as their own spans.** Both scorers use LLM-as-a-judge (GPT-5 Mini against a GPT-4o chatbot); judge calls show up as their own nested spans, distinct from the chat model's span.
- **Online scoring rules run asynchronously.** Online scoring rules in the Logs page under Automations run asynchronously in the background with no impact on chatbot latency, span-scoped brand alignment at a sampling rate based on volume.
- **Topics clustering aggregates conversations.** Topics generates a natural-language summary per conversation, aggregates into buckets (e.g. 88% account and login vs 12% returns), and lets clusters cross-reference scores to find where a bot underperforms.
- **Scoring divergence is informative.** A conversation can score 50% brand alignment per turn while conversation quality is 100% (issue resolved), or 100% brand alignment while quality lands at 0%.
