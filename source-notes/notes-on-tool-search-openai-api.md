---
type: "source-note"
title: "Notes on: Tool search | OpenAI API"
raw: "tool-search-openai-api"
url: "https://developers.openai.com/api/docs/guides/tools-tool-search"
created_at: "2026-12-08T17:01:56Z"
updated_at: "2026-12-08T17:01:56Z"
---

# Notes on: Tool search | OpenAI API

- Source: [[tool-search-openai-api]]
- Link: <https://developers.openai.com/api/docs/guides/tools-tool-search>

## What it says

OpenAI's tool search guide explains how to defer large tool surfaces so the model sees only names and descriptions up front, then loads parameter schemas on demand through a tool_search step. It covers the two execution modes, the caching contract (tools are injected at the end of context), namespace sizing, and a client-executed pattern for dynamic discovery.

## Claims drawn from this source

- **Tool search defers parameter schemas, not names.** At the start of a request the model still sees the name and description of whatever is searchable; only the parameter schema is deferred for an individual deferred function. In practice tool search is mostly deferring the parameter schema.
- **Hosted mode for known inventories, client mode for state-dependent discovery.** Start with hosted tool search if the candidate tools are already known when you create the request. Use client-executed tool search when tool discovery depends on project state, tenant state, or another system your application controls.
- **Tools load at the end of context to preserve the cache.** All tools are loaded at the end of the model's context window, in both hosted and client-executed modes; this keeps the model's cache intact across requests, lowering overall costs and boosting speed.
- **Changing the loaded tool set breaks the cache.** If you want to disable a loaded tool, you can remove it from the tool_search_output item, but changing the loaded tool set will break the model's cache from that point forward. In client mode the model can call loaded tools in future turns, so the same tool does not need to be loaded again.
- **Namespace discipline: under 10 functions.** Group deferred functions into namespaces or MCP servers with clear, high-level descriptions. As a best practice, aim to keep each namespace to fewer than 10 functions for better token efficiency and model performance.
- **Client-mode schemas need validation.** Client-executed tool search supports advanced patterns where the application returns tools that were not present in the original request; treat this as an advanced workflow, validate the returned schemas carefully, and only expose trusted tool definitions.
- **additional_tools adds tools at a specific point in the input.** An additional_tools input item with role developer makes tools available at a specific point in the conversation; when you manually round-trip conversation items, preserve the item's position so the model sees the same tools at the same point.
