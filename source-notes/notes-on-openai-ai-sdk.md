---
type: "source-note"
title: "Notes on: OpenAI | AI SDK"
raw: "openai-ai-sdk"
url: "https://ai-sdk.dev/providers/ai-sdk-providers/openai"
created_at: "2026-12-16T12:04:53Z"
updated_at: "2026-12-16T12:04:53Z"
---

# Notes on: OpenAI | AI SDK

- Source: [[openai-ai-sdk]]
- Link: <https://ai-sdk.dev/providers/ai-sdk-providers/openai>

## What it says

AI SDK's OpenAI provider documents tool search as a way to let the model dynamically load tools into context instead of loading every definition up front. Tools are marked searchable with deferLoading: true and run in one of two modes: server-executed (hosted), where OpenAI searches the declared deferred tools and returns the loaded subset in the same response, or client-executed, where the model emits a tool_search_call with execution: 'client' and the application returns the matched tools via the execute callback. The docs also cover additionalTools insertion points in stored conversations, namespaces, the allowedTools cache-preservation contrast with activeTools, and omitFromRequestTools.

## Claims drawn from this source

- **Two execution modes for tool search.** Server-executed (hosted): OpenAI searches across the deferred tools declared in the request and returns the loaded subset in the same response, with tool_search_call and tool_search_output items carrying execution: 'server' and call_id: null. Client-executed: the model emits a tool_search_call with execution: 'client' and a non-null call_id; the SDK calls the execute callback with the search arguments, which returns the discovered tools; the SDK then sends the tool_search_output with the matching call_id back.
- **Hosted for known inventories, client mode for runtime-state discovery.** Use hosted tool search when the candidate tools are already known at request time. Use client-executed tool search when tool discovery depends on runtime state, such as tools that vary per tenant, project, or external system.
- **Namespaces group related function tools.** providerOptions.openai.namespace serializes grouped tools as OpenAI namespace entries in the request. Tools in the same namespace must use the same namespace name and description. For best results, keep namespace descriptions concise and put detailed usage guidance on the individual function tools.
- **additionalTools inserts tools at a chosen point in the conversation.** Attach providerOptions.openai.additionalTools to a tool-result part and the provider emits an additional_tools item immediately after it; replaying the same messages preserves that insertion point. To place tools at any other point, add an empty system message with providerOptions.openai.additionalTools, which emits the item in its place and leaves the earlier history and the top-level tool list unchanged. That requires allowSystemInMessages: true, and the control message must have empty content.
- **Entries only select registered tools; the registered definition is sent.** additionalTools accepts OpenAI-format tool definitions (function, custom, namespace), but each entry only selects a tool that is registered in tools; the description, parameters, strict, defer_loading, and format in an entry are not sent. The provider sends the definition derived from the registered tool instead. Entries for unregistered tools are dropped with a warning. Namespace entries load only the registered tools whose names they list, and a tool with allowedCallers cannot be loaded from history.
- **allowedTools preserves the prompt cache; activeTools does not.** The allowedTools provider option restricts which declared tools the model may call while still sending the full tools list, so the tools list stays byte-identical across requests and the prompt cache is preserved. activeTools removes tools from the request and invalidates the cache whenever the allow-list changes. allowedTools is only supported by the Responses API and overrides the request-level toolChoice.
- **omitFromRequestTools removes only the top-level definition.** Setting omitFromRequestTools: true omits only the function's top-level Responses tool definition; the function stays in tools. Use automatic tool choice for these functions because OpenAI cannot force or allow-list a tool absent from the top-level list.
