---
type: "source-note"
title: "Notes on: Managing Context & Compaction"
raw: "managing-context-compaction"
url: "https://docs.docker.com/ai/docker-agent/guides/compaction"
created_at: "2026-12-08T01:01:52Z"
updated_at: "2026-12-08T01:01:52Z"
---

# Notes on: Managing Context & Compaction

- Source: [[managing-context-compaction]]
- Link: <https://docs.docker.com/ai/docker-agent/guides/compaction>

## What it says

Docker's documentation on managing context and compaction for long-running agent sessions. It covers automatic compaction (triggered at a threshold of the model window, default 90%), on-demand compaction and inspection via /compact and /context, trimming oversized tool results with max_tool_result_tokens and max_old_tool_call_tokens, reading a color-escalating context gauge, and how compaction interacts with session cost tracking.

## Claims drawn from this source

- **Docker Agent auto-compacts at 90% of the model context window by default.** Every agent proactively compacts its session once estimated token usage crosses 90% of the model window, with no configuration needed. Setting compaction_threshold (e.g. 0.8) lowers the trigger to compact earlier and earlier requests stay smaller and cheaper, or raises it to keep more verbatim history before the first summary.
- **Compaction is the most expensive call in a session and can be routed to a cheaper model.** Compaction feeds the full conversation to a model and asks for a summary, and it runs when context is largest. Pointing compaction_model at a smaller model (e.g. claude-haiku-4-5) keeps every other call on the primary model while shrinking the compaction cost.
- **A smaller compaction model window caps the actual compaction trigger.** If compaction_model has a smaller context window than the primary model, Docker Agent triggers compaction against the smaller window so the summary call can ingest the full conversation. The /context header shows a second line reading 'compaction cap: <model> • <N> tokens' and the sidebar shows a 'capped' marker.
- **On-demand compaction works on the main session and on sub-agent sessions.** The /compact command summarizes and compacts the current session immediately regardless of fill level. From /context, any live session (including a background sub-agent's session) can be selected with the arrow keys and compacted explicitly; the request is queued onto the target session's run loop and applied at the next safe point between model turns.
- **Oversized tool results can be capped before compaction sees them.** max_tool_result_tokens caps each result at a token budget (approximated as len/4, the ~4 characters per token rule of thumb), and max_old_tool_call_tokens reclaims space from stale calls; both are disabled by default (0). Truncation preserves the beginning and end of the content with a marker showing what was removed.
- **The context gauge escalates in color before failure, scaled by the configured threshold.** The sidebar token-usage section and the lean TUI status bar color-escalate as a session approaches its compaction threshold, with thresholds scaled by the configured compaction_threshold. A 0.8 threshold turns orange at 60% usage instead of 67.5%.
- **Session cost tracking is monotonic across compaction.** Compaction shrinks the summarized conversation but never resets what the session has cost; the running total only goes up, and /cost shows the breakdown at any point.
