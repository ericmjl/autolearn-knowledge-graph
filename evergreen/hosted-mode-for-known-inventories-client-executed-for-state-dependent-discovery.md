---
type: "evergreen"
title: "Hosted mode for known inventories, client-executed for state-dependent discovery"
created_at: "2026-12-08T17:05:18Z"
updated_at: "2026-12-08T17:05:18Z"
inputs: ["notes-on-tool-search-openai-api", "stability-of-the-loaded-tool-set-preserves-the-prompt-cache-prefix"]
provenance_urls: ["https://developers.openai.com/api/docs/guides/tools-tool-search", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What is the decision boundary for hosted tool-search mode versus client-executed mode, and how do teams keep the loaded tool set stable across turns?"]
---

# Hosted mode for known inventories, client-executed for state-dependent discovery

Agent synthesis

Hosted tool search fits when the app knows the full inventory of tools at request time; client-executed tool search fits when discovery depends on project state, tenant state, or another system the app controls.

The boundary is provenance of the candidate set, not of the model. According to [[notes-on-tool-search-openai-api|the OpenAI tool-search guide]], the app declares functions, namespaces, or MCP servers up front, adds the tool_search entry, and lets the API decide what to load in the same response. In client mode the model emits a tool_search_call, the app performs the lookup, and the app returns the matching tool_search_output with the same call_id. The guide also covers additional_tools, a developer-role input item that makes tools available at a specific point in the conversation, so the item's position must be preserved when the app round-trips the conversation manually.

The cache contract is the same in both modes. According to [[notes-on-tool-search-openai-api|the OpenAI tool-search guide]], tools load at the end of the model's context window, which keeps the earlier prefix cacheable and lowers overall cost and latency. [[stability-of-the-loaded-tool-set-preserves-the-prompt-cache-prefix|The stability note]] holds the loaded set identical across later turns and keeps namespaces under ten functions, so the model searches a small surface. The guide adds two operational details: in client mode a loaded tool stays callable in future turns without being loaded again, and removing a loaded tool forces the cache to break from that point forward. The guide also recommends validating returned schemas carefully when the app serves tools the model did not declare.

Choose hosted when the catalog is known and static, client-executed when the catalog moves with tenant or project state, and never swap the loaded set once the prefix is cached.

## Where it comes from

- [[notes-on-tool-search-openai-api|Tool search | OpenAI API]]

## What this builds on

- [[stability-of-the-loaded-tool-set-preserves-the-prompt-cache-prefix|Stability of the loaded tool set preserves the prompt cache prefix]]
