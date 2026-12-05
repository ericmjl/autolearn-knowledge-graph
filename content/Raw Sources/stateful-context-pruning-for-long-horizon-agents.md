---
title: "Stateful context pruning for long-horizon agents"
type: "raw-source"
url: "https://www.knackline.com/reports/stateful-context-pruning-long-horizon-agents"
author: "Knackline (no individual author named)"
publication: "Knackline"
published: "2026-09-27"
archived: "2026-12-05T01:01:18Z"
created: "2026-12-05T01:01:18Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** Knackline (no individual author named)  
> **Title:** Stateful context pruning for long-horizon agents  
> **Published in:** Knackline  
> **Date:** 2026-09-27  
> **Original:** <https://www.knackline.com/reports/stateful-context-pruning-long-horizon-agents>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-stateful-context-pruning-for-long-horizon-agents|Source note]]
Themes: [[Context, memory and tools]]
Why it was archived: What is the practical latency and overhead cost of deferring compression in long-horizon agents, and how does it compare to upfront summaries?

## Archived text

Key takeaways

- Context bloat causes latency spikes and token-cost explosions in multi-step reasoning chains
- Your agent's memory is killing its latency budget.
- The demo looked fast, but production logs show inference times doubling as the context window fills with redundant history.
- You must decide whether to build semantic summarization middleware or stick to rigid sliding-window truncation.

Your agent's memory is eating the latency budget. The demo looked fast; production logs show inference time doubling as the context window fills with redundant history.

You choose between semantic summarization middleware and rigid sliding-window truncation. That choice determines whether long-horizon workloads stay stable or collapse under token growth.

You want lower inference overhead and steady response times. Instead token counts climb, latency spikes, and user expectations break.

The failure mode is stateful context bloat. Multi-step chains grow; the model reprocesses irrelevant history and wastes compute on tokens it no longer needs for the current step.

How do you stop the latency spike before it breaks the user session?

Move compression off the critical path. When the window is full, waiting on semantic summary generation blocks the user.

Use sliding-window truncation first. It is deterministic and low latency: drop oldest raw tokens to make room. You lose immediate access to very old turns, which is acceptable if you can retrieve them elsewhere.

The agent keeps responding in real time. The tradeoff is stale verbatim detail unless a secondary store holds it.

What is the cost of losing verbatim facts in the summary?

Semantic summarization is lossy. Compression can erase dates, IDs, and exact error codes. An agent that must reference a specific transaction ID cannot work from "user discussed a recent transaction."

Use a hybrid store: append-only raw log plus semantic summary for navigation. When detail matters, query the raw log, using the summary as a pointer.

Summary carries narrative; raw log carries precision. That split limits hallucinated detail after compression.

When should the system trigger asynchronous summarization?

Summarize on every turn and cost explodes. Wait until the window is full and you are already late. Trigger around 70% buffer capacity.

That leaves headroom while a background summarizer compresses the oldest chunk, writes to a vector store, and prunes raw tokens.

The main reasoning loop stays unblocked. Heavy work runs in another process so latency stays flatter as history grows.

Why does one-size-fits-all pruning fail in production?

Domains stress memory differently. Coding agents need exact stack traces and symbols; support agents need tone and policy citations. One pruning policy rarely fits both.

Tailor strategy per task type: preserve code blocks verbatim where needed; summarize chit-chat but keep policy citations for support.

Over-aggressive summarization on code loses repo context; under-pruning on support keeps noise that bloats the window.

How do you validate that the compression logic is safe?

Do not trust the summarizer blindly. Run shadow mode: generate summary alongside raw history and compare. Flag missing facts before you prune on that summary.

That is a lightweight consistency check, not a full eval suite, but it catches contradictions and dropped constraints early.

What happens when the vector store retrieval fails?

Vector search can miss relevant chunks or return noise. If history lives only in vectors, one bad retrieval breaks the agent.

Keep fallback to the raw log when retrieval confidence is low. Slower, but you retain ground truth for edge cases.

Loading diagram…

How do you manage growth in the vector database?

Summaries accumulate without TTL and retrieval gets slower and more expensive.

Set TTL on vector entries (for example 30 days) and archive raw logs to cold storage if policy requires retention. Keep the hot vector index lean.

What is the practitioner method for building this system?

Measure token count over time and where growth spikes. Model when the window fills. Build hybrid pruning with validation and fallbacks. Revisit thresholds as agent complexity changes.

Start this week by charting token usage, finding where latency inflects, and wiring async summarization at that threshold. Prove it in shadow before enabling in production.

FAQ

- How do you stop the latency spike before it breaks the user session?
- Move compression off the critical path. When the window is full you cannot wait on semantic summary generation. Use rigid sliding-window truncation as the first line of defense.
- What is the cost of losing verbatim facts in the summary?
- Summaries can drop dates, IDs, and exact error codes. If the agent must cite a transaction ID from hours ago, vague summary text is useless.
- When should the system trigger asynchronous summarization?
- Not every turn, and not only at 100% capacity. Trigger when the raw buffer hits a threshold such as 70% so summarization runs in the background while the agent still has headroom.
