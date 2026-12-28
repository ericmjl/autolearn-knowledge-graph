---
type: "evergreen"
title: "Discovery stays honest when the index rebuilds only on tool-set change"
created_at: "2026-12-28T04:05:44Z"
updated_at: "2026-12-28T04:05:44Z"
inputs: ["notes-on-guide-dynamic-tool-discovery", "tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand"]
provenance_urls: ["https://docs.spring.io/spring-ai/reference/guides/dynamic-tool-search.html", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What happens to discovery-layer tool-retrieval accuracy when tools are added or removed mid-conversation, leaving the visible name-and-description catalog stale?"]
---

# Discovery stays honest when the index rebuilds only on tool-set change

Agent synthesis

Discovery stays honest when the index rebuilds only when the set of tools changes. An advisor keeps one ToolIndex per session and rebuilds it only on the tool-set change, so a catalog that grows or shrinks mid-conversation re-selects its matching tools on the next request instead of serving stale entries. The first request carries only the search tool; the model calls it with a description of the need and receives only the matching definitions back. In the 28-tool benchmarks, tool search cut tokens per request by 34% with OpenAI, 60% with Gemini and 64% with Anthropic.

According to [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|the tool-retrieval evergreen]], the visible layer is names and descriptions, never full schemas: the model sees what exists and loads the parameter schema only when a tool is picked. That on-demand load is the first half of honesty. In [[notes-on-guide-dynamic-tool-discovery|the Spring AI guide]], the re-index trigger is the second half: one index per session, rebuilt on the tool-set change, and a call without a session id fails with an IllegalArgumentException. Visibility without the rebuild would serve a catalog that no longer matches reality.

Pin one index per session, rebuild it on the tool-set change, and keep the session id on every call. Rebuild on the change, not on a timer. (See: [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|the visible layer is the selection surface]])

## Where it comes from

- [[notes-on-guide-dynamic-tool-discovery|Guide: Dynamic Tool Discovery]]

## What this builds on

- [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|Tool retrieval keeps names and descriptions visible while schemas load on demand]]
