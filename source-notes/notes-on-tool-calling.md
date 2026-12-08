---
type: "source-note"
title: "Notes on: Tool calling"
raw: "tool-calling"
url: "https://dev.meta.ai/docs/tool-search"
created_at: "2026-12-08T04:04:23Z"
updated_at: "2026-12-08T04:04:23Z"
---

# Notes on: Tool calling

- Source: [[tool-calling]]
- Link: <https://dev.meta.ai/docs/tool-search>

## What it says

Meta's tool-calling documentation describes how a model loads tool definitions on demand through the built-in tool_search tool. Marking tools with defer_loading: true keeps only name and description visible; the parameter schema ships only when the model calls the tool, which cuts input tokens and preserves the prompt cache prefix. Two execution modes exist: hosted (the API searches and loads the subset in the same response) and client-executed (your app performs the lookup and returns the tools to load). Grouping tools into namespaces makes the search surface cleaner: the model sees only the namespace name and description up front, with fewer than 10 functions per namespace recommended. Changing the loaded set on later turns breaks the cache from that point forward, so the loaded set should stay stable once loaded. Tool search carries constraints: Responses and Messages APIs only, a single tool_search per request, at least one deferred tool, no structured output with tool search, and reasoning effort cannot be set to "none".

## Claims drawn from this source

- **Deferred schemas cut input tokens and preserve the cache prefix.** Marking tools defer_loading: true and adding {"type": "tool_search"} keeps only the name and description in the initial prompt; when the model loads a tool, the API appends it at the end of the context, preserving the cache prefix from earlier turns and keeping cost and latency low.
- **Tool search has hosted and client-executed modes.** Hosted mode lets the API search the declared tools and load the matching subset in the same response (tool_search_call and tool_search_output items before the final function call); client-executed mode hands the lookup to the app via {execution: "client"} for availability that depends on tenant or project state.
- **Namespaces shrink the search surface.** A deferred namespace exposes only the namespace name and description up front; functions inside load through tool search, and the docs recommend fewer than 10 functions per namespace with richer detail in the deferred function descriptions.
- **Changing the loaded set breaks the cache.** Changing the loaded set on a later turn breaks the cache from that point forward, so the loaded tools should stay stable once loaded.
- **Tool search has hard constraints.** Responses and Messages APIs only; one tool_search per request; hosted search needs at least one deferred tool; deferred tools require the tool_search tool; tool_search is a reserved name; not combinable with json_schema structured output or reasoning.effort "none".
- **Unloaded tools stay unavailable.** In client-executed mode, the tools array in the tool_search_output defines exactly what becomes available; anything omitted stays unavailable.
