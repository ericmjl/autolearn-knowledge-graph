---
type: "source-note"
title: "Notes on: Guide: Dynamic Tool Discovery"
raw: "guide-dynamic-tool-discovery"
url: "https://docs.spring.io/spring-ai/reference/guides/dynamic-tool-search.html"
created_at: "2026-12-28T04:01:44Z"
updated_at: "2026-12-28T04:01:44Z"
---

# Notes on: Guide: Dynamic Tool Discovery

- Source: [[guide-dynamic-tool-discovery]]
- Link: <https://docs.spring.io/spring-ai/reference/guides/dynamic-tool-search.html>

## What it says

A Spring AI guide describing the Tool Search pattern for dynamic tool discovery: the model receives only a search tool at first, calls it with a description of what it needs, and the advisor expands the matching tool definitions into the next request. Tool indexing happens once per session and is rebuilt only when the tool set changes. Benchmarks with 28 tools show tokens per request cut by 34% with OpenAI, 60% with Gemini, and 64% with Anthropic; the guide notes the approach pays off with tens of tools or several MCP servers, not with a few compact ones.

## Claims drawn from this source

- **Sending every tool definition costs tokens and lowers selection accuracy.** Every tool definition is sent to the model with every request, which costs tokens, and models choose less reliably among many similar tools.
- **Tool search expands matching definitions only when requested.** The model receives only the definition of the search tool, calls it with a description of what it needs, and the advisor adds the matching tools' definitions to the tools of the next request.
- **The index is rebuilt only when the tool set changes.** The tools of the request are indexed in a ToolIndex once per session, and they are indexed again only when the set of tools changes.
- **Indexing is session-scoped and requires a session id.** The advisor keeps an index for each session; every call needs a session id, read from the MemoryAdvisor.CONVERSATION_ID parameter, and a call without a session id fails with an IllegalArgumentException.
- **Three interchangeable index types cover the discovery layer.** RegexToolIndex needs nothing more; LuceneToolIndex needs lucene-core; VectorToolIndex needs spring-ai-vector-store. The regex index is the default.
- **Tool search cuts tokens per request by roughly a third to two-thirds on a 28-tool benchmark.** The announcement blog post reports benchmarks with 28 tools in which tool search reduced the tokens per request by 34% with OpenAI, 60% with Gemini and 64% with Anthropic.
- **The extra search round is not worth it for a few compact tools.** Tool search pays off when the tool definitions are large compared with the rest of the request, for example with tens of tools or several MCP servers; with a few compact tools used in every session, the extra search round costs more than it saves.
