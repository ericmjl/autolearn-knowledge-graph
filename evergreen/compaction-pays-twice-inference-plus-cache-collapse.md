---
type: "evergreen"
title: "Compaction pays twice: inference plus cache collapse"
created_at: "2026-12-13T10:13:57Z"
updated_at: "2026-12-13T10:13:57Z"
inputs: ["notes-on-agentic-coding-in-the-wild-what-13-5-million-production-sessions-reveal-about-your-codex", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger"]
provenance_urls: ["https://codex.danielvaughan.com/2026/08/07/agentic-coding-in-the-wild-github-copilot-production-traces-codex-cli-session-strategy/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams measure and bound the KV-cache serving cost of compaction, since a shorter prompt is not automatically cheaper?"]
---

# Compaction pays twice: inference plus cache collapse

Agent synthesis

Compaction pays twice: the summary inference itself, plus the cache invalidation it triggers. In [[notes-on-agentic-coding-in-the-wild-what-13-5-million-production-sessions-reveal-about-your-codex|the new source]], compaction fires in 7.8% of sessions yet those sessions account for 44.2% of total token consumption. It drops a median of 72.8% of prompt tokens (P25-P75: 58-81%), consumes a median of 22% of turn execution time (P90: 34%), and cuts post-compaction cache hit rates by a median of 66.1%, erasing more than 90% of the hit rate in 34.3% of events.

The mechanism is prefix-cache reuse across turns. Within a turn, prefix cache hit rates climb from 45% on the first call to 92-94% by the third. Across turns, idle time drives the rate down: above 95% under two minutes, around 70% at 2-10 minutes, and 0-5% past ten minutes, while the median cross-turn idle sits at 25.2 minutes. The compacted output creates a new, shorter prefix that cannot match the original cached prefix, so the next call re-prefills at full cost. A shorter prompt is not a cheaper turn unless the cache survives the edit.

In [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|the sampled timing note]], the trigger is a per-model measurement: tau, the budget share in use at the first call, and c, the compression factor Tin(rk)/Tin(rk+1), differ across models (GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x median compression). The other side of the trade appears as the summarization time and cache warm-up cost of the rewrite, not as a small token delta. The control is two-sided: measure each side separately, and gate the trigger on both, not on the token count alone.

Compact at milestones (after a feature, before a context switch) rather than letting the automatic trigger fire mid-flow, and plan session cadence around the ten-minute cliff. In [[notes-on-agentic-coding-in-the-wild-what-13-5-million-production-sessions-reveal-about-your-codex|the new source]], each user prompt launches a median of 6.6 autonomous LLM calls, with 87% of all calls agent-initiated. One prompt therefore carries a sequence of turns, and the cache hit rate after any compaction is the instrument that says whether the prompt was bought cheaply. Set the trigger from per-model tau, measure the post-compaction hit rate, and treat the saved context as an unproven saving until that number comes back.

## Where it comes from

- [[notes-on-agentic-coding-in-the-wild-what-13-5-million-production-sessions-reveal-about-your-codex|Agentic Coding in the Wild: What 13.5 Million Production Sessions Reveal About Your Codex CLI Session Strategy]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]
