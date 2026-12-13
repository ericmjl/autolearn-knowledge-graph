---
type: "source-note"
title: "Notes on: Agentic Coding in the Wild: What 13.5 Million Production Sessions Reveal About Your Codex CLI Session Strategy"
raw: "agentic-coding-in-the-wild-what-13-5-million-production-sessions-reveal-about-your-codex"
url: "https://codex.danielvaughan.com/2026/08/07/agentic-coding-in-the-wild-github-copilot-production-traces-codex-cli-session-strategy/"
created_at: "2026-12-13T10:03:18Z"
updated_at: "2026-12-13T10:03:18Z"
---

# Notes on: Agentic Coding in the Wild: What 13.5 Million Production Sessions Reveal About Your Codex CLI Session Strategy

- Source: [[agentic-coding-in-the-wild-what-13-5-million-production-sessions-reveal-about-your-codex]]
- Link: <https://codex.danielvaughan.com/2026/08/07/agentic-coding-in-the-wild-github-copilot-production-traces-codex-cli-session-strategy/>

## What it says

The article distils Liu et al.'s production-scale study of coding agent workloads, drawn from a full week of GitHub Copilot telemetry in June 2026: 3.2 million users, 13.5 million sessions, 761 million LLM calls, and 95 trillion prompt tokens. It shows how the agentic loop behaves on the serving side: input tokens dominate, the prefix cache is excellent within a turn and collapses across turn boundaries, compaction is a hidden two-sided cost, and failure-driven retries amplify compute. The numbers ground concrete session-strategy decisions: compact at milestones, mind the 10-minute cliff, keep tool surfaces small, and avoid mid-session model switches.

## Claims drawn from this source

- **Each user prompt launches an autonomous loop.** 87% of LLM calls are agent-initiated; each user prompt generates a median of 6.6 autonomous LLM calls, and the token consumption is heavily tailed, with a 14.9x mean-to-median ratio for session duration.
- **Input tokens dominate agentic calls.** Each call consumes a median of 68,000 prompt tokens and produces only 247 completion tokens, a 275:1 ratio. Conversation history is 48%, function-call messages 28%, system prompts 14%, and repository instructions / context files 10%.
- **Prefix cache hit rates climb within a turn.** Within a turn, prefix cache hit rates are 45% on the first call, climb to 92-94% by the third call, and plateau there.
- **The cache collapses across turn boundaries.** Idle time before the next call drives hit rates: >95% under 2 minutes, ~70% at 2-10 minutes, and 0-5% past 10 minutes, while the median cross-turn idle time is 25.2 minutes.
- **Compaction is a hidden 22% tax that also destroys cache hits.** Compaction triggers in 7.8% of sessions, but those sessions account for 44.2% of total token consumption. It drops a median of 72.8% of prompt tokens (P25-P75: 58-81%), consumes a median of 22% of turn execution time (P90: 34%), and reduces post-compaction cache hit rates by a median of 66.1%; in 34.3% of events it erases more than 90% of the hit rate.
- **Compaction costs twice over, so milestones beat automatic triggers.** The summary inference is itself expensive, and the compacted output creates a new, shorter prefix that cannot match the original cached prefix. The strategic response is to compact proactively at natural milestones (after a feature, before a context switch) rather than let automatic compaction fire mid-flow.
- **Tool failures multiply compute.** Nine percent of turns involve tool failures, and those turns generate a median of 36 LLM calls, four times the normal median. Failed builds inject 7-8x more tokens than successful ones because error diagnostics are verbose; run_command and run_build carry about 73% success rates.
- **Model switches are a cache nuke.** Model switches affect 6.4% of sessions and are predominantly reactive (triggered by errors 36% of the time versus an 8% baseline). Post-switch cache hit rates average just 8%, a 67 percentage point drop, because different models have incompatible KV cache representations.
