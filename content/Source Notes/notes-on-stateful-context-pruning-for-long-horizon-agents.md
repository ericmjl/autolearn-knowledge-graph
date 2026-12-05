---
type: "source-note"
title: "Notes on: Stateful context pruning for long-horizon agents"
raw: "stateful-context-pruning-for-long-horizon-agents"
url: "https://www.knackline.com/reports/stateful-context-pruning-long-horizon-agents"
created_at: "2026-12-05T01:01:34Z"
updated_at: "2026-12-05T01:01:34Z"
created: "2026-12-05T01:01:34Z"
date: "2026-12-05"
---
- Archived full text: [[stateful-context-pruning-for-long-horizon-agents|Full archived text, with credits]]
- Link: <https://www.knackline.com/reports/stateful-context-pruning-long-horizon-agents>

## What it says

Context bloat turns long-horizon agents slow and expensive. The piece argues that inference latency roughly doubles as the window fills with redundant history, and that the fix is stateful, budgeted pruning rather than a single summarizing pass. The authors recommend splitting raw logs, semantic summaries, and vector stores so compression runs off the critical path and precision questions still fall back to the raw log.

## Claims drawn from this source

- **Inference time roughly doubles as the window fills with redundant history.** Production logs show inference times doubling as the context window fills with redundant history; token counts climb, latency spikes, and expectations break.
- **Compression must leave the critical path.** Waiting on semantic summary generation inside the main loop blocks the user; sliding-window truncation keeps responses running while the agent still has headroom.
- **Semantic summaries lose precision.** Compression can erase dates, IDs, and exact error codes; a summary of a transaction cannot replace the transaction ID, so a hybrid store pairs narrative summaries with an append-only raw log for precision.
- **Trigger asynchronous summarization around 70% capacity, not at 100%.** A background summarizer that compresses the oldest chunk and writes to a vector store leaves headroom for the main reasoning loop; triggering at full capacity means the agent is already late.
- **One pruning policy rarely fits every domain.** Coding agents need exact stack traces and symbols preserved verbatim, while support agents need policy citations kept while chit-chat is summarized; aggressive code pruning loses repo context while thin support pruning keeps noise.
- **Validate summarization in shadow mode before pruning.** Generate the summary alongside raw history and compare it first; this lightweight check flags contradicted facts and dropped constraints before the prune happens.
- **Retrieval failure needs a raw-log fallback.** Vector search can miss relevant chunks or return noise, so when confidence is low the agent must fall back to the raw log rather than trust the index alone.
- **Vector entries need TTL and raw logs need cold storage.** Without expiry, summaries accumulate and retrieval gets slower and more expensive; setting TTL on entries and cold-archiving raw logs keeps the hot index lean.

## Entities mentioned

- [[Entities/Concept/context-bloat|context bloat]] (Concept)
- [[Entities/Concept/long-horizon-agents|long-horizon agents]] (Concept)
- [[Entities/Concept/raw-log-fallback|raw-log fallback]] (Concept)
- [[Entities/Concept/retrieval-failure|retrieval failure]] (Concept)
- [[Entities/Concept/shadow-mode|shadow mode]] (Concept)
- [[Entities/Method/background-summarizer|Background summarizer]] (Method)
- [[Entities/Method/semantic-summary-generation|semantic summary generation]] (Method)
- [[Entities/Method/single-summarizing-pass|single summarizing pass]] (Method)
- [[Entities/Method/sliding-window-truncation|Sliding-window truncation]] (Method)
- [[Entities/Method/stateful-budgeted-pruning|stateful, budgeted pruning]] (Method)
- [[Entities/Tool/vector-store|Vector store]] (Tool)
