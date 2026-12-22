---
type: "evergreen"
title: "Topics clustering turns per-turn alignment scores into triage"
created_at: "2026-12-22T12:11:38Z"
updated_at: "2026-12-22T12:11:38Z"
inputs: ["notes-on-how-to-evaluate-multi-turn-conversations-blog-braintrust", "whole-conversation-evals-catch-the-frustration-that-span-level-checks-miss"]
provenance_urls: ["https://www.braintrust.dev/blog/multi-turn-scoring", "https://montecarlo.ai/blog-optimizing-agents-through-evals", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What are the monitored failure modes that whole-conversation evals can't catch even with satisfaction scoring?"]
---

# Topics clustering turns per-turn alignment scores into triage

Agent synthesis

Topics clustering paired with trace-level conversation quality scoring turns per-turn eval scores into an actionable triage loop, because a per-turn brand-alignment grade says nothing about resolution and an unaggregated trace view stops at debugging. In [[notes-on-how-to-evaluate-multi-turn-conversations-blog-braintrust|the Braintrust source]], a shared span ID nests every turn under one conversation trace, and two scorers run over that structure: a span-scoped brand-alignment scorer grading each response (A=100%, B=50%, C=0%) and a trace-scoped conversation-quality scorer asking one question, whether the thread resolved the issue (Yes=100%, No=0%). That triage layer comes from [[notes-on-how-to-evaluate-multi-turn-conversations-blog-braintrust|the Braintrust source]]: Topics generates a natural-language summary per conversation, buckets the summaries into digestible clusters, and cross-references the cluster with per-trace brand-alignment scores to expose where a bot underperforms.

Span-level checks miss the conversation-level failures: a bot that asks the same question twice, contradicts itself later, or keeps a customer in a polite loop without resolving anything can still score well on every turn. The two scores diverge in either direction: every turn at 50% brand can resolve at 100% quality, and every turn at 100% brand can land at 0% quality because the fix never arrived. In [[whole-conversation-evals-catch-the-frustration-that-span-level-checks-miss|the whole-conversation note]], a satisfaction preset scores every conversation 1-5 and surfaces the frustrated samples on the alert; the trace-grouping and per-cluster aggregation scale the same judgment past a handful of traces. A satisfaction-style 1-5 grade can mask the rough-edged-but-resolved thread and the politeness-without-progress thread alike; the dual-score pair is the layer that separates them.

Score whole threads at both layers, attach both scores as online rules sampled at volume-scaled rates, and read cluster-level alignment next to cluster-level resolution before trusting a green trace.

## Where it comes from

- [[notes-on-how-to-evaluate-multi-turn-conversations-blog-braintrust|How to evaluate multi-turn conversations - Blog - Braintrust]]

## What this builds on

- [[whole-conversation-evals-catch-the-frustration-that-span-level-checks-miss|Whole-conversation evals catch the frustration that span-level checks miss]]
