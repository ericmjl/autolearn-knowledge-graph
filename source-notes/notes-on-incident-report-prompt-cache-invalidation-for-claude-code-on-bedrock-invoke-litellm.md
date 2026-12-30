---
type: "source-note"
title: "Notes on: Incident Report: Prompt Cache Invalidation for Claude Code on Bedrock Invoke | LiteLLM"
raw: "incident-report-prompt-cache-invalidation-for-claude-code-on-bedrock-invoke-litellm"
url: "https://docs.litellm.ai/blog/bedrock-invoke-prompt-caching-incident"
created_at: "2026-12-30T04:01:25Z"
updated_at: "2026-12-30T04:01:25Z"
---

# Notes on: Incident Report: Prompt Cache Invalidation for Claude Code on Bedrock Invoke | LiteLLM

- Source: [[incident-report-prompt-cache-invalidation-for-claude-code-on-bedrock-invoke-litellm]]
- Link: <https://docs.litellm.ai/blog/bedrock-invoke-prompt-caching-incident>

## What it says

LiteLLM (BerriAI) reports an incident on July 4-10, 2026 affecting v1.91.0 and v1.91.1 where proxies running Claude Code on Amazon Bedrock's Invoke API silently broke Anthropic prompt caching: warm-session cache hit rates dropped from roughly 90% to 25-45% and team daily spend rose 2-3x, while every request still returned 200s with correct completions. The root cause was PR #31364, which moved every role=system entry in messages into the top-level system field, invalidating every cache breakpoint past the tool definitions and system prompt; the fix shipped July 10 in v1.91.2. The post also describes why single-turn curl tests, review, and monitoring failed to catch it, and the e2e suite, weekly load test, documentation diffs, and higher merge bar the team adopted as a result.

## Claims drawn from this source

- **Prefix-based caching made mid-conversation system hoists destructive.** Claude prompt caching is prefix based, with pricing ordered cache read (0.1x) below normal write (1x) and cache write (1.25x for 5m ttl, 2x for 1h ttl); the Bedrock provider checks whether any earlier request was a truncated prefix of the current request. Hoisting every role=system entry into the top-level system field invalidated every cache breakpoint past the tool definitions and system prompt.
- **The 400 bug fix triggered the cache regression.** After May 28, Claude Code sessions on Bedrock Invoke began failing with 400s when the model was older than Opus 4.8 and the model was served under an alias, because Claude Code detects capabilities from version substrings like opus-4-7 in the model name. A customer patch hoisting every system entry from messages into top-level system was shipped as #31364 in v1.91.0 on July 4.
- **The failure was silent.** Every response was a 200 with a correct completion, so the only signal was cache-read token counts, which nothing in CI or monitoring measured. Reported cache hit rates dropped from roughly 90% to 25-45% with 2-3x daily spend for the affected customers.
- **Testing and review missed the caching implication.** The original patch was validated with single-turn curl requests showing a 400 become a 200, not trace-to-root-cause, and treated as a harmless edge case fix. The reviewer saw a small compatibility patch with passing tests and no explanation of why Claude Code started sending mid-conversation system messages; AI review bots did not flag the caching implication either.
- **The fix is model-aware hoisting.** Three PRs shipped July 10 in v1.91.2: #32578 disables mid-conversation system message hoisting on Invoke, #32831 re-enables hoisting on models below Opus 4.8, and #32882 disables hoisting on Sonnet 5 and Fable 5 too, with regression tests that fail on pre-fix code.
- **The team now runs a multi-turn e2e suite and weekly load test.** #32963 added a scripted multi-turn Claude Code session growing to roughly 250k tokens of context against real Bedrock, asserting cache reads grow monotonically and never collapse. CI now runs concurrent Claude Code-shaped sessions weekly against real Anthropic and Bedrock Invoke deployments and fails if error rate, warm-turn cache reads, cache write volume, p95 turn latency, or recorded spend leaves its baseline (#34166).
- **Bug fixes now carry a higher merge bar.** Validated now means reproduced against the real client's traffic on their exact end-user application end-to-end with a complete understanding of the root cause; synthetic requests are not enough. Teams added daily automated diffs of Anthropic's SDKs and docs to alert on new features needed before customer traffic finds them.
