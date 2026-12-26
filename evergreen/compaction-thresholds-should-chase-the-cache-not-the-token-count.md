---
type: "evergreen"
title: "Compaction thresholds should chase the cache, not the token count"
created_at: "2026-12-26T00:13:26Z"
updated_at: "2026-12-26T00:13:26Z"
inputs: ["notes-on-tracelab-and-the-anatomy-of-a-coding-agent-workload-what-350-000-llm-steps-reveal-about", "compaction-pays-twice-inference-plus-cache-collapse"]
provenance_urls: ["https://codex.danielvaughan.com/2026/07/17/tracelab-coding-agent-workload-characterisation-codex-cli-prefix-cache-compaction-token-budget-serving/", "https://codex.danielvaughan.com/2026/08/07/agentic-coding-in-the-wild-github-copilot-production-traces-codex-cli-session-strategy/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["When compaction saves context but collapses prefix-cache hit rate, what threshold of post-compaction hit-rate loss should flip the trigger from 'compact' to 'do not compact'?"]
---

# Compaction thresholds should chase the cache, not the token count

Agent synthesis

Cache survival, not token count, should set the compaction trigger. According to [[notes-on-tracelab-and-the-anatomy-of-a-coding-agent-workload-what-350-000-llm-steps-reveal-about|the TraceLab source]], coding agent sessions are long autonomous loops with median prefixes over 116K tokens and median outputs of 184-252 tokens, and compaction fires in 9.7% of sessions (18.4% for Codex, 4.5% for Claude Code) while destroying the prefix cache: the next step re-prefills from scratch and shows 5.3x prefill amplification, driven by the 3.4-9.6% of steps with complete cache misses.

According to [[compaction-pays-twice-inference-plus-cache-collapse|the cache-collapse evergreen]], the saved context is an unproven saving until the post-compaction cache hit rate comes back, and the trigger should be gated on both sides of the trade. The synthesis adds the knob stack that moves the decision before the trigger fires: raise the compaction token limit toward 120000, scope the trigger to body growth after the stable prefix, cap tool output at 12000 tokens, and route sessions by profile, with an 80000 limit for investigate and an 160000 limit plus an 8000 output cap for build.

Session economics make the pause cost visible. User-initiated steps hit 84.4% versus 97.5% for tool-result steps, because human thinking time evicts the cached prefix; retaining prefix cache across 5-minute gaps would cut costs 12.8% and append tokens 45.9%. Sessions are bimodal, with a median duration of 5.1 minutes against a mean of 8.2 hours, a mean response of 4.3 minutes against a median of 38.3 seconds, and 92.3% of elapsed time spent in thinking. Short focused sessions beat intermittent ones, and a long pause is cheaper as a fresh session than as a cache-evicting gap.

The rule is to gate compaction on the post-compaction hit rate and the remaining horizon, not the raw token count. Cap the long tail instead of compacting it: the top three tools account for over 80% of invocations, while the 4% of calls that run past one minute consume 85% of total tool time. Start a new session after a long pause, and treat any compacted context as unproven until the next turn's hit rate comes back.

## Where it comes from

- [[notes-on-tracelab-and-the-anatomy-of-a-coding-agent-workload-what-350-000-llm-steps-reveal-about|TraceLab and the Anatomy of a Coding Agent Workload: What 350,000 LLM Steps Reveal About Prefix Caching, Compaction, and Token Budgets — and How to Tune Your Codex CLI Accordingly]]

## What this builds on

- [[compaction-pays-twice-inference-plus-cache-collapse|Compaction pays twice: inference plus cache collapse]]
