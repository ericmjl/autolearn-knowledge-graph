---
type: "raw-source"
title: "Incident Report: Prompt Cache Invalidation for Claude Code on Bedrock Invoke | LiteLLM"
url: "https://docs.litellm.ai/blog/bedrock-invoke-prompt-caching-incident"
url_aliases: []
url_sha256: "c31cd971455e7590"
fetched_at: "2026-12-30T04:01:05Z"
fetch_status: "ok"
added: "2026-12-30T04:01:05Z"
---

# Incident Report: Prompt Cache Invalidation for Claude Code on Bedrock Invoke | LiteLLM

- What this is: Web page from LiteLLM (BerriAI), by Mateo Wang; Krrish Dholakia; Ishaan Jaffer, dated 2026-07-13.
- Topics it supports: [[Context, memory and tools]]
- Why you kept it: What does an operational production incident process look like when a cached-prefix hit rate slips
- Link: <https://docs.litellm.ai/blog/bedrock-invoke-prompt-caching-incident>

---

Incident Report: Prompt Cache Invalidation for Claude Code on Bedrock Invoke
Date: July 4 to July 10, 2026
Affected versions: v1.91.0 and v1.91.1
Severity: Medium (silent cost regression; no correctness impact)
Status: Resolved in v1.91.2
Note: If you run Claude Code against Amazon Bedrock through LiteLLM on either v1.91.0 or v1.91.1, upgrade to v1.91.2 or higher.
Summary
Between July 4 and July 10, proxies running v1.91.0 or v1.91.1 silently broke Anthropic prompt caching for Claude Code sessions routed through Amazon Bedrock's Invoke API. For the customers who reported it, warm-session cache hit rates dropped from roughly 90% to 25-45% and team daily spend rose 2-3x for the same usage. Requests kept returning 200s with correct completions; the only symptoms were the cache miss rate and the bill.
The cause: PR #31364 moved every role: "system" entry in messages into the top-level system field on the Invoke path, which invalidates every cache breakpoint past the tool definitions and system prompt. The fix shipped July 10 in v1.91.2 (#32578, #32831, #32882), with regression tests that fail on pre-fix code.
We own this outcome entirely. The trigger was a poorly documented change in how new Claude models and Claude Code use system messages, but customers run a gateway precisely so they do not have to track provider quirks. Translating requests faithfully, including their caching semantics, is our core job and here we fell short. This post explains exactly what happened, why our testing and review failed to catch it, and what we have changed so this class of regression does not ship again.
Background
Three facts set up the incident:
- Claude prompt caching is prefix based:
  - the pricing of tokens in increasing cost is:
    - cache read (0.1x)
    - normal write (1x)
    - cache write (1.25x for 5m ttl, 2x for 1h ttl)
  - when Claude Code makes a new request, the Bedrock provider checks if any previous request was a truncated prefix of the current request. If so, it reads from the cache only up to that point.
- Mid-conversation system messages are new:
  - On May 28, 2026, Claude Opus 4.8 shipped as the first model accepting role: "system" entries inside messages (docs). This was documented on the Claude API docs on the same day.
  - Claude Code (v2.1.154) began emitting them on May 28, 2026, with no mention in its changelog.
  - Bedrock documented the same support by June 9, 2026 at the latest (the first archive.org capture; the page may have appeared as early as May 28).
- Bedrock has two Anthropic APIs with different rules:
  - Converse requires all system content in a top-level field; LiteLLM has hoisted it there since December 2024 (#7037).
  - Invoke takes the native Anthropic Messages format, where models older than Opus 4.8 reject mid-conversation system entries with a 400 and newer models accept them.
What went wrong
- After May 28, Claude Code sessions on Bedrock Invoke began failing with 400s mid-session when two things were true:
  - the model was older than Opus 4.8
  - the model is served under an alias
    - Claude Code detects capabilities by looking for version substrings like opus-4-7 or sonnet-4-6 in the model name.
    - For example, an alias like bedrock-claude contains none, so Claude Code assumes the newest feature set and always emits mid-conversation system messages.
- An enterprise customer worked around the 400s with a local patch that hoisted every system entry from messages into top-level system, mirroring the Converse behavior, and asked us to upstream it. We shipped it as #31364 in v1.91.0 on July 4.
- The hoist fixed the 400s but by always hoisting the system entries in messages, that would invalidate the entire messages cache whenever a new mid-conversation system message was written by Claude Code, which we measured to happen every ~3 turns on average.
- This greatly decreased the cache hit rate and increased the cache write rate, increasing spend.
Detection and response
On July 8, an affected customer gave a detailed bug report of this regression. We reproduced it ourselves the same day end-to-end.
Three PRs fixed it, all released July 10 in v1.91.2 after extensive end-to-end testing, with regression tests that fail on pre-fix code:
- #32578 disables mid-conversation system message hoisting on Invoke.
- #32831 re-enables hoisting on models below Opus 4.8.
- #32882 disables hoisting on Sonnet 5 and Fable 5, too.
Why our process did not catch this
- Testing the original patch was not end-to-end. We validated it with single-turn curl requests showing a 400 become a 200 that we assumed was the shape that Claude Code would use. That was not the case. We did not trace the root cause (we did not yet know mid-conversation system messages existed) or its caching implications, and treated it as a harmless edge case fix.
- Review lacked the context to object. The human reviewer saw a small compatibility patch with passing tests and no explanation of why Claude Code started sending these kinds of mid-conversation system messages, and our AI review bots did not flag the caching implication either. Nobody in the loop had the info to connect the hoist to cache invalidation.
- Cost regressions are silent. Every response was a 200 with a correct completion. The only signal was cache-read token counts, which nothing in our CI or monitoring measured.
- The documentation was incomplete. The feature never appeared in the Claude Code changelog, and as of July 13 the Claude API docs still describe it as Opus 4.8 only (without mentioning Sonnet or Fable 5) and unavailable on Bedrock, which contradicts our empirical measurements.
What we are changing
- Our e2e suite will gain a scripted multi-turn Claude Code session growing to roughly 250k tokens of context against real Bedrock, asserting cache reads grow monotonically and never collapse (started in #32963).
- We will set up a weekly automated load test that will flag anomalies in spend, cache reads and writes, turn latency, error rates, etc., so cost and performance regressions are detected and fixed before a release.
  - Update (July 21): done in #34166. CI now runs concurrent Claude Code-shaped sessions weekly against real Anthropic and Bedrock Invoke deployments and fails if error rate, warm-turn cache reads, cache write volume, p95 turn latency, or recorded spend leaves its baseline.
- Daily automated diffs of Anthropic's SDKs and docs alert us to new features that need translation support before customer traffic finds them.
- We dogfood LiteLLM internally and will set up monitoring for new request shapes, such as unknown anthropic-beta headers, and the same anomoly detction, which will alert us ahead of a release.
- Bug fixes now have a higher merge bar: validated means reproduced against the real client's traffic on their exact end-user application end-to-end and a complete understanding of the root cause; synthetic requests are not enough.
Known limitations
- Converse rejects system entries inside messages at any position, so on bedrock_converse we must still hoist, and Claude Code sessions routed through Converse still lose cached prefix on every mid-conversation system message. If you run Claude Code against Bedrock, route it through the Invoke path (bedrock/invoke/<model>). We are raising the API constraint with AWS.
- We are testing whether the Vertex AI and Azure paths need equivalent hoisting and will update this post when we have more info.
  - Update (July 21): they do, and #33807 (merged July 20, in the next stable release) closes the gap. We verified live that both providers enforce the same per-model contract as Bedrock Invoke, so both paths now reuse the model-aware hoisting logic: older models return completions instead of 400s and newer models keep the cached prefix byte-identical. Live e2e tests cover both providers.
To every team whose bill went up because of this: we are sorry. The value of a gateway is that this class of provider change gets absorbed by us instead of reaching you, and the tests, monitoring, and process improvements above are how we intend to keep it that way.
