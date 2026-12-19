---
type: "source-note"
title: "Notes on: Compaction at a token threshold"
raw: "compaction-at-a-token-threshold"
url: "https://platform.claude.com/docs/en/build-with-claude/compaction-threshold"
created_at: "2026-12-19T09:02:51Z"
updated_at: "2026-12-19T09:02:51Z"
---

# Notes on: Compaction at a token threshold

- Source: [[compaction-at-a-token-threshold]]
- Link: <https://platform.claude.com/docs/en/build-with-claude/compaction-threshold>

## What it says

The Claude Platform Docs describes compaction as an automatic mechanism: when the input reaches a threshold you set, the API summarizes older context inside the ordinary request. It is supported alongside on-demand compaction. The summary replaces older content so response quality does not degrade as the conversation grows. Cache continuity is the controlling cost: a compaction summary is new content, so without a cache_control breakpoint at the end of the system prompt, the summary also invalidates the cached system prompt. The request's max_tokens caps the summary, and too low a limit silently cuts or drops the summary with no error.

## Claims drawn from this source

- **Compaction triggers automatically when input tokens reach a set threshold.** The compact_20260112 edit (with beta header compact-2026-01-12) makes the API detect the trigger threshold, generate a summary, create a compaction block, and continue the response with the compacted context. The default threshold is 150,000 input tokens and can be set via trigger type input_tokens with value 150000.
- **The summary is capped by max_tokens and can be cut off silently.** The request's max_tokens also caps the summary. If the limit is too low, the summary can be cut off or missing, and the API returns no error.
- **A cache_control breakpoint on the system prompt keeps it cached across compaction.** Without a breakpoint, the summary re-caches and invalidates the cached system prompt. Adding a cache_control breakpoint at the end of the system prompt keeps the system prompt cached separately, so when compaction occurs the system prompt cache remains valid and only the compaction summary is written as a new cache entry.
- **Custom summarization instructions replace the default prompt entirely and can drop thinking-block details.** Setting instructions replaces the default prompt. On some models, summarize from the visible conversation alone, so details found only in earlier thinking blocks don't reach the summary; keep the default prompt if those details are needed.
- **Thinking blocks before a compaction block are not carried forward.** After a compaction block, the summary is all the model has of the earlier work; the summary is the only continuity for that earlier context.
- **pause_after_compaction allows inserting blocks before the API continues, and may pause even with no summary.** Setting pause_after_compaction to true pauses the API after generating the compaction summary so additional content blocks (such as preserving recent messages) can be added before the response continues. The API pauses even if it writes no summary; the block's content is then null and kept as original messages.
