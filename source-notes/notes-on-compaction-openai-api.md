---
type: "source-note"
title: "Notes on: Compaction | OpenAI API"
raw: "compaction-openai-api"
url: "https://developers.openai.com/api/docs/guides/compaction"
created_at: "2026-12-10T07:05:14Z"
updated_at: "2026-12-10T07:05:14Z"
---

# Notes on: Compaction | OpenAI API

- Source: [[compaction-openai-api]]
- Link: <https://developers.openai.com/api/docs/guides/compaction>

## What it says

The OpenAI compaction guide covers two ways to compress the conversation window for long-running interactions: server-side compaction, enabled by setting context_management with compact_threshold on a /responses create request, and the standalone /responses/compact endpoint, which is fully stateless and ZDR-friendly. In both modes the API returns a compacted context window that includes one encrypted compaction item, which carries forward key prior state and reasoning in fewer tokens and is opaque, not human-interpretable. Automatic compaction emits a fresh configuration_update immediately after the compaction item carrying the latest explicitly set values for each updated field (reasoning.effort and text.format), and saves developer-added additional_tools declarations in order inside the encrypted item so they survive repeated automatic compaction. The standalone endpoint rejects histories containing configuration_update items, so the caller must strip them, save the latest values, send the remaining items in their original order, and then append one fresh configuration_update with the saved fields before the next user message. The explicit compaction_trigger returns a compaction item without a fresh configuration_update, and the standalone or explicit compaction do not carry earlier additional_tools declarations, so the caller must re-supply tools or append a new developer additional_tools item; hosted MCP servers are saved as a server_label only, with current endpoint and credentials re-supplied next request.

## Claims drawn from this source

- **Compaction trades tokens for retained state.** Compaction reduces context size while preserving state needed for subsequent turns, helping balance quality, cost, and latency as conversations grow.
- **Server-side compaction is a property of the /responses create request.** Setting context_management with compact_threshold triggers server-side compaction when the rendered token count crosses the configured threshold; no separate /responses/compact call is required, the response stream includes the encrypted compaction item, and server-side compaction is ZDR-friendly only when store=false is set on the request.
- **The compaction item is opaque and not human-interpretable.** The returned compaction item carries forward key prior state and reasoning into the next run using fewer tokens. It is opaque and not intended to be human-interpretable.
- **Automatic compaction replays the latest configuration as a fresh update.** When the conversation contains earlier configuration_update items, the API emits one fresh configuration_update immediately after the compaction item, carrying the latest explicitly set value for each updated field, reasoning.effort and text.format; a format-only update preserves an earlier effort change. If the conversation has no configuration updates, the API omits this item.
- **Developer-added tools survive automatic compaction inside the encrypted item.** A developer can add tools mid-conversation with an additional_tools input item. Automatic compaction saves these declarations in order inside the encrypted compaction item, so the model can call them immediately or on a later turn, and the declarations survive repeated automatic compaction.
- **The standalone endpoint is fully stateless and ZDR-friendly.** The standalone compact endpoint is fully stateless and ZDR-friendly. The caller sends a full context window (messages, tools, and other items) and receives a new compacted context window to pass to the next /responses call; the returned window must not be pruned because it is the canonical next context window.
- **The standalone endpoint rejects configuration_update items.** POST /v1/responses/compact rejects histories containing configuration_update items, including updates inherited through previous_response_id. The caller must save the latest reasoning.effort and text.format, omit only the configuration updates, send the remaining items in their original order, keep the entire returned window, and append one fresh configuration_update with the saved fields before the next user message.
- **Explicit compaction returns no fresh update and drops added-tool declarations.** To compact now, the caller appends a compaction_trigger as the last input item and leaves earlier configuration_update items in place; their settings apply while the model produces the summary. The API returns a compaction item without a fresh configuration_update, so the caller must append one fresh configuration_update after the summary to keep settings. The explicit item does not carry earlier additional_tools declarations, so the caller must supply tools in the request tools array or append a new developer additional_tools item before the user message. Hosted MCP servers are saved as a server_label only; the caller must supply the current endpoint and credentials under that label on the next request.
