---
type: "source-note"
title: "Notes on: Where Just-in-Time Context Retrieval Silently Breaks — John Young"
raw: "where-just-in-time-context-retrieval-silently-breaks-john-young"
url: "https://jyoung.dev/blog/jit-context-retrieval-failure/"
created_at: "2026-12-12T09:05:57Z"
updated_at: "2026-12-12T09:05:57Z"
---

# Notes on: Where Just-in-Time Context Retrieval Silently Breaks — John Young

- Source: [[where-just-in-time-context-retrieval-silently-breaks-john-young]]
- Link: <https://jyoung.dev/blog/jit-context-retrieval-failure/>

## What it says

The essay argues that just-in-time (JIT) context retrieval, the pattern of handing an agent references to resolve at runtime instead of preloading payloads, fails silently in production. Runtime retrieval is slower than preloading and only as good as the tooling underneath, and every break in the loop (dead references, wrong tool choice, empty semantic match, no stop rule, low-confidence payloads) defaults to confident fabrication rather than an error. The fix is an honest ledger: loud errors at the resolution boundary, audited tool descriptions, a cut or deferred catalog, legible absence for retrieval, a hard cap on retrieval cycles, and a single fallback that prefers honest abstention over re-injecting raw payloads.

## Claims drawn from this source

- **JIT retrieval is slower than preloading and only as good as the tooling underneath it.** Anthropic states the trade-off plainly: runtime exploration is slower than retrieving pre-computed data, and opinionated engineering is required to give the LLM the right tools and heuristics for its information landscape.
- **Every break in the JIT loop defaults to silent fabrication, not an error.** A dead reference that returns an empty string looks to the model like a fetch that succeeded, so it fills the gap from parametric memory and the answer reads confident. Auth rot is the sharpest version: a token that refreshed an hour ago breaks the loop at 2pm and the renewal fails silently.
- **Tool descriptions are the routing decision surface, not documentation.** A bad one-line description silently routes the agent to the wrong tool. A 2025 study of MCP tool descriptions found 97.1% contain at least one quality issue and more than half (56%) have unclear purpose statements, while augmented descriptions improved task success by 5.85 percentage points.
- **A bloated catalog degrades every selection at once, so cut or defer it.** 58 tools consume roughly 55K tokens before message 1, and Anthropic has seen tool definitions consume 134K tokens before optimization. The Speakeasy team found that at 107 tools both large and small models failed completely, while at 10 tools performance was perfect.
- **Embedding search always returns something, so retrieval needs an absence signal.** A vector search over an answer absent from the corpus returns the nearest semantic neighbor, ranked and confident. Anchoring retrieval in explicit lexical constraints makes failed searches legible: on answer-unavailable questions the refusal rate rose from 0.767 to 0.828 while the hallucination rate fell from 0.128 to 0.083.
- **A retrieval loop without a stop rule is a budget fire.** An agent that can retrieve keeps retrieving because it defaults to get more when uncertain. One team documented agents making 200 LLM calls in 10 minutes, burning $50-$200 before anyone noticed, and another saw costs spike 1,700% during a provider outage as retry logic spiralled.
- **A single fallback path should cap, check for evidence, abstain honestly, and never re-inject the raw payload.** Re-injecting a low-value payload rots the very window JIT kept clean: performance degrades as input length increases across 18 models, and even a single distractor reduces performance relative to the baseline. Dumping the raw resolved blob trades a loud miss for a quiet degradation.
