---
type: "source-note"
title: "Notes on: Introducing Tool Retrieval in the Gemini API"
raw: "introducing-tool-retrieval-in-the-gemini-api"
url: "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/"
created_at: "2026-12-07T16:02:34Z"
updated_at: "2026-12-07T16:02:34Z"
---

# Notes on: Introducing Tool Retrieval in the Gemini API

- Source: [[introducing-tool-retrieval-in-the-gemini-api]]
- Link: <https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/>

## What it says

Google ships Tool Retrieval in the Gemini Interactions API. Instead of sending every schema on every request, the model keeps the full tool library on standby and loads parameter schemas only when the current task needs them, cutting input tokens and latency and keeping tool-selection accuracy as the candidate list grows to dozens or hundreds of tools. The model still sees the name and description of every deferred tool; only the parameter schemas stay out of context. It runs in one request (search, load, call), plays well with prefix caching and remote MCP servers, and supports client-side retrieval for own registries, per-user permission filters, and mid-conversation tool injection.

## Claims drawn from this source

- **Sending every schema on every request inflates input tokens, adds latency, and lowers tool-selection accuracy as the candidate list grows.** Google states that when an agent connects to dozens or even hundreds of tools, sending every full parameter schema on every request adds up fast: it inflates input token counts, adds latency, and lowers tool-selection accuracy as the candidate list grows.
- **The model still sees the name and description of every deferred tool.** To turn on Tool Retrieval, the request adds a tool_search tool and sets defer_loading: true on the tools to hold back. The model still sees the name and description of every deferred tool, so it knows what is available, but the parameter schemas stay out of context.
- **Retrieval happens inside a single request.** When the model needs a tool, it asks for it by name, the API loads the full schema, and the model calls the function, all inside the same request. The three steps appear in interaction.steps so a developer can inspect which tools the model considered when debugging tool names or descriptions.
- **Keep the most-used tools loaded up front and defer the long tail.** There is no index to build or host. Gemini runs the search on the server, so the only changes to the code are the new tool and a flag on the tools to defer. The documentation advises keeping frequent tools undeferred and deferring long-tail tools.
- **Deferred schemas leave the prefix cache intact.** Tool Retrieval plays well with prefix caching: deferred schemas stay out of the start of the prompt and the schemas the model loads are added later in the conversation, so the cached prefix stays the same from turn to turn.
- **Remote MCP servers defer on demand.** Tool Retrieval works with remote MCP servers in the Gemini API. Setting defer_loading: true on an mcp_server tool makes every tool that server exposes load on demand, so a large server can be connected without listing its tools one by one.
- **Client-side retrieval supports own registries and permission filters.** If a developer maintains their own tool registry, embedding index, or per-user permission filter, the tool_search is declared with execution: client and the search parameters are defined by the app. Client-side retrieval adds one round trip per search, and tools do not need to be declared upfront, so new tools can be exposed mid-conversation when a user connects an integration.
- **Loaded schemas are billed as input for the rest of the conversation.** Tool Retrieval has no separate charge. Input and output tokens are billed at the standard rates for the model. Turning on tool_search adds a small, fixed block of input tokens, and each schema the model loads is billed as input for the rest of the conversation, the same as a tool declared up front. The saving comes when the schemas never loaded outweigh the ones that are.
