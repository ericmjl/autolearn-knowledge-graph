---
type: "evergreen"
title: "allowedTools keeps the cache, activeTools breaks it"
created_at: "2026-12-16T12:13:03Z"
updated_at: "2026-12-16T12:13:03Z"
inputs: ["notes-on-openai-ai-sdk", "hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery"]
provenance_urls: ["https://ai-sdk.dev/providers/ai-sdk-providers/openai", "https://developers.openai.com/api/docs/guides/tools-tool-search", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["When should additional_tools be used instead of tool_search, and what breaks the prompt cache when the loaded set changes?"]
---

# allowedTools keeps the cache, activeTools breaks it

Agent synthesis

allowedTools keeps the prompt cache intact because it sends the full tool list and only restricts which tools the model may call, while activeTools removes tools from the request and invalidates the cache whenever the allow-list changes. The distinction is an allow-list of a frozen prefix versus a rewrite of the prefix: a byte-identical tools list keeps the cache key, and any removal re-keys everything from that point forward.

According to [[notes-on-openai-ai-sdk|the AI SDK source]], allowedTools is a Responses-API option that overrides the request-level toolChoice, and its allow-list only sees the eagerly loaded tool list, so the tool search tool, tools marked deferLoading or omitFromRequestTools, and namespace entries cannot be allow-listed. At the other end, client-executed tool search carries discovery that depends on tenant, project, or external-system state, where the hosted mode cannot see the candidate set.

additionalTools adds the point-in-conversation load. In [[notes-on-openai-ai-sdk|the AI SDK source]], an additionalTools entry attached to a tool-result part emits an additional_tools item immediately after it, and replaying the same messages preserves that insertion point. An empty system message with allowSystemInMessages: true places tools at any other point in the conversation, leaving the earlier history and the top-level tool list unchanged, and the control message must have empty content. Entries only select tools registered in the request, so the definition the provider sends is the registered one and not the entry's schema, and a tool with allowedCallers cannot be loaded from history. omitFromRequestTools omits only the top-level definition, forces automatic tool choice, and keeps the function callable through the tool list.

That leaves the loading discipline in [[hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery|the tool-search evergreen]] intact: keep the loaded set stable across turns. Use allowedTools rather than activeTools to tighten which tools the model may call, and additionalTools rather than a re-declared tool list to inject tools mid-conversation.

## Where it comes from

- [[notes-on-openai-ai-sdk|OpenAI | AI SDK]]

## What this builds on

- [[hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery|Hosted mode for known inventories, client-executed for state-dependent discovery]]
