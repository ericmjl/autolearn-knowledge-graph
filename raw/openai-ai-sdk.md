---
type: "raw-source"
title: "OpenAI | AI SDK"
url: "https://ai-sdk.dev/providers/ai-sdk-providers/openai"
url_aliases: []
url_sha256: "315adde75f3bad01"
fetched_at: "2026-12-16T12:03:28Z"
fetch_status: "ok"
added: "2026-12-16T12:03:28Z"
---

# OpenAI | AI SDK

- What this is: Web page from AI SDK, dated 2026-11-11.
- Topics it supports: [[Context, memory and tools]], [[Agent design patterns]]
- Why you kept it: Q3: hosted vs client-executed tool search, deferLoading and cache preservation
- Link: <https://ai-sdk.dev/providers/ai-sdk-providers/openai>

---

OpenAI
The OpenAI provider contains language model support for the OpenAI responses, chat, and completion APIs, as well as embedding model support for the OpenAI embeddings API.
You can use OpenAI models through AI Gateway (recommended) or connect directly with @ai-sdk/openai.
Using AI Gateway
The AI SDK uses AI Gateway by default for model strings. Gateway provides access to models across providers through a single API key, with usage and cost tracking. Install ai:
$ pnpm add ai
$ npm install ai
$ yarn add ai
$ bun add ai
Set an AI Gateway API key in your environment:
Vercel deployments can also use OIDC authentication. See the AI Gateway provider documentation for configuration and the model catalog for available models.
Gateway feature and provider-option support depends on the model and the provider serving the request. See Gateway provider options.
Using @ai-sdk/openai
For direct access to OpenAI, install ai and @ai-sdk/openai:
$ pnpm add ai @ai-sdk/openai
$ npm install ai @ai-sdk/openai
$ yarn add ai @ai-sdk/openai
$ bun add ai @ai-sdk/openai
Set your OpenAI API credential in the OPENAI_API_KEY environment variable:
AI Gateway does not expose every API in @ai-sdk/openai. Use the direct provider for provider-specific APIs or custom connection settings.
The following sections document the direct @ai-sdk/openai provider,
including its model factories and settings. Gateway model and feature
availability can differ.
Provider Instance
You can import the default provider instance openai from @ai-sdk/openai:
If you need a customized setup, you can import createOpenAI from @ai-sdk/openai and create a provider instance with your settings:
You can use the following optional settings to customize the OpenAI provider instance:
- batchResultDownloads object Settings for downloading JSON Lines batch results. 
  - maxLineBytes number Maximum UTF-8 bytes per row, excluding the LF delimiter. Defaults to 64 MiB
(67,108,864 bytes). Must be a positive safe integer. Oversized rows throw a
DownloadError and cancel the download.
- baseURL string Use a different URL prefix for API calls, e.g. to use proxy servers.
It defaults to the OPENAI_BASE_URL environment variable, and then to https://api.openai.com/v1.
The default OpenAI model factory (openai('model-id')) uses the Responses
API. If your custom base URL only supports the Chat Completions API, create
chat models with openai.chat('model-id') instead, or use the
OpenAI-compatible provider.
- apiKey string | PromiseLike<string> | (() => string | PromiseLike<string>) API key that is being sent using the Authorization header.
It defaults to the OPENAI_API_KEY environment variable.
A function is called before each request and may return a promise. Use it to supply refreshed credentials; a promise value resolves to the same key each time.
- name string The provider name. You can set this when using OpenAI compatible providers
to change the model provider property. Defaults to openai.
- organization string OpenAI Organization.
- project string OpenAI project.
- headers Record<string,string> Custom headers to include in the requests.
- fetch (input: RequestInfo, init?: RequestInit) => Promise<Response> Custom fetch implementation.
Defaults to the global fetch function.
You can use it as a middleware to intercept requests,
or to provide a custom fetch implementation for e.g. testing.
Language Models
The OpenAI provider instance is a function that you can invoke to create a language model:
It automatically selects the correct API based on the model id. You can also pass additional settings in the second argument:
The available options depend on the API that's automatically chosen for the model (see below).
If you want to explicitly select a specific model API, you can use .responses, .chat, or .completion.
Since AI SDK 5, the OpenAI responses API is called by default (unless you specify e.g. 'openai.chat')
Example
You can use OpenAI language models to generate text with the generateText function:
OpenAI language models can also be used in the streamText function
and support structured data generation with Output
(see AI SDK Core).
Responses Models
You can use the OpenAI responses API with the openai(modelId) or openai.responses(modelId) factory methods. It is the default API that is used by the OpenAI provider (since AI SDK 5).
Further configuration can be done using OpenAI provider options.
You can validate the provider options using the OpenAILanguageModelResponsesOptions type.
The following provider options are available:
- parallelToolCalls boolean
Whether to use parallel tool calls. Defaults to true.
- store boolean Whether to store the generation. Defaults to true.
- passThroughUnsupportedFiles boolean Whether to pass through non-image file types as generic input files. Defaults to false, which restricts inline file inputs to images and PDFs. Enable this when the target OpenAI Responses model supports additional file media types.
- maxToolCalls integer The maximum number of total calls to built-in tools that can be processed in a response. This maximum number applies across all built-in tool calls, not per individual tool. Any further attempts to call a tool by the model will be ignored.
- metadata Record<string, string> Additional metadata to store with the generation.
- conversation string
The ID of the OpenAI Conversation to continue.
You must create a conversation first via the OpenAI API.
Cannot be used in conjunction with previousResponseId.
Defaults to undefined.
- previousResponseId string
The ID of the previous response. You can use it to continue a conversation. Defaults to undefined.
- instructions string
Instructions for the model.
They can be used to change the system or developer message when continuing a conversation using the previousResponseId option.
Defaults to undefined.
- logprobs boolean | number
Return the log probabilities of the tokens. Including logprobs will increase the response size and can slow down response times. However, it can be useful to better understand how the model is behaving. Setting to true returns the log probabilities of the tokens that were generated. Setting to a number (1-20) returns the log probabilities of the top n tokens that were generated.
- user string
A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. Defaults to undefined.
- reasoningEffort 'none' | 'minimal' | 'low' | 'medium' | 'high' | 'xhigh' | 'max'
Reasoning effort for reasoning models. Defaults to medium. If you use providerOptions to set the reasoningEffort option, this model setting will be ignored.
Supported reasoning efforts vary by model. GPT-5.6, GPT-6 Sol, GPT-6 Luna, and
GPT-6.1 Terra support 'none', 'low', 'medium', 'high', 'xhigh', and
'max'. GPT-6 Astra, GPT-6.1 Sol, GPT-6.2 Astra, and GPT-6.2 Sol do not
support 'none'.
GPT-6 and later models do not support temperature, topP, logprobs, or
the legacy promptCacheRetention option. The provider removes these settings
and returns a warning. Use the Responses API for GPT-6 tool calling.
- reasoningEffortUpdate 'none' | 'low' | 'medium' | 'high' | 'xhigh' | 'max'
Updates the reasoning effort for GPT-6 and later models starting with the
current response without changing the request-level effort. Use this with
previousResponseId to preserve the original prompt prefix for caching.
Configuration updates require standard, single-agent mode and cannot be
combined with automatic compaction or automatic truncation.
The SDK checks effort values against the selected model for both request-level
and message-level updates. For example, GPT-6 Sol and Luna support none,
while GPT-6 Astra does not.
- reasoningMode 'standard' | 'pro'
Controls how much model work is performed before returning a final answer. Use 'pro' for difficult tasks where quality matters more than latency and token usage.
GPT-5, GPT-5 mini/nano, GPT-5.1, GPT-5.2, GPT-5.4, GPT-5.4 mini/nano, and GPT-5.5 accept only 'standard'.
GPT-5.2 Pro and GPT-5.4 Pro accept only 'pro'. GPT-5.6 and GPT-6 models accept both values.
- reasoningContext 'auto' | 'current_turn' | 'all_turns'
Controls which available reasoning items GPT-5.6 can reuse. 'auto' uses the model default, 'current_turn' excludes reasoning from earlier turns, and 'all_turns' makes compatible earlier reasoning available. The effective context is returned as providerMetadata.openai.reasoningContext.
GPT-5, GPT-5 mini/nano, GPT-5.1, GPT-5.2, and GPT-5.2 Pro accept only 'auto' and 'current_turn'.
- reasoningSummary 'auto' | 'detailed' | null
Controls whether the model returns its reasoning process. Set to 'auto' for a condensed summary, 'detailed' for more comprehensive reasoning, or null to omit reasoning summaries. Defaults to 'detailed' when reasoningEffort is set to a value other than 'none', and to no reasoning summaries otherwise. When enabled, reasoning summaries appear in the stream as events with type 'reasoning' and in non-streaming responses within the reasoning field.
- strictJsonSchema boolean
Whether to use strict JSON schema validation. Defaults to true.
OpenAI structured outputs have several
limitations,
in particular around the supported
schemas,
and are therefore opt-in. For example, optional schema properties are not
supported. You need to change Zod .nullish() and .optional() to
.nullable().
- serviceTier 'auto' | 'flex' | 'priority' | 'fast' | 'ultrafast' | 'default'
Service tier for the request. Set to 'flex' for 50% cheaper processing
at the cost of increased latency (available for o3, o4-mini, and gpt-5 models).
Set to 'priority' for faster processing with Enterprise access (available for gpt-4, gpt-5, gpt-5-mini, o3, o4-mini; gpt-5-nano is not supported).
'fast' is OpenAI's newer name for the 'priority' tier; the two are interchangeable, and responses from
gpt-5.6 and earlier report serviceTier: 'priority' for either.
Set to 'ultrafast' for access-controlled Ultrafast processing on gpt-6-astra, gpt-6.1-sol, gpt-6.2-astra, and gpt-6.2-sol. gpt-5.6-sol does not accept this tier.
GPT-6.3 Astra supports fast and does not support ultrafast.
Defaults to 'auto'.
- textVerbosity 'low' | 'medium' | 'high'
Controls the verbosity of the model's response. Lower values result in more concise responses,
while higher values result in more verbose responses. Defaults to 'medium'.
GPT-4.1, GPT-4.1 mini/nano, GPT-4o, and GPT-4o mini accept only 'medium'.
- textFormat object
Overrides the request-level text.format while keeping Output parsing and
validation unchanged. Use { type: 'text' } or { type: 'json_schema', name, schema, description?, strict? }. Keep this
original format unchanged when replaying message-level textFormatUpdate controls. Without this option, the format is derived from Output as usual.
- include Array<string>
Specifies additional content to include in the response. Supported values:
['file_search_call.results'] for including file search results in responses. ['message.output_text.logprobs'] for logprobs.
Defaults to undefined.
- truncation string The truncation strategy to use for the model response. 
  - Auto: If the input to this Response exceeds the model's context window size, the model will truncate the response to fit the context window by dropping items from the beginning of the conversation.
  - disabled (default): If the input size will exceed the context window size for a model, the request will fail with a 400 error.
- promptCacheKey string A cache key for manual prompt caching control. Used by OpenAI to cache responses for similar requests to optimize your cache hit rates.
- promptCacheOptions object
Configures prompt caching for GPT-5.6 and later models. mode can be 'implicit' or 'explicit'. ttl sets the minimum cache lifetime: '30m' (default) or '12h'. 12-hour writes are billed at a higher rate, and usage.raw.input_tokens_details.cache_write_tokens_details splits cache writes into ttl_30m_tokens and ttl_12h_tokens. Set prewarm to true to write the prompt to the cache without generating output. In explicit mode, only content blocks marked with a prompt cache breakpoint are cached.
Set comparisonResponseId to a recent completed response ID from the same
organization to request cache diagnostics. This requests
a comparison; it does not load the earlier conversation or change caching.
- promptCacheRetention 'in_memory' | '24h'
The legacy prompt cache retention policy. GPT-5.5 and GPT-5.6 models accept only '24h'; 'in_memory' is not supported on those models. GPT-5.6 also supports promptCacheOptions.ttl. For GPT-6 models, use promptCacheOptions.ttl instead.
- safetyIdentifier string A stable identifier used to help detect users of your application that may be violating OpenAI's usage policies. The IDs should be a string that uniquely identifies each user.
- systemMessageMode 'system' | 'developer' | 'remove'
Controls the role of the system message when making requests. By default (when omitted), for models that support reasoning the system message is automatically converted to a developer message. Setting systemMessageMode to system passes the system message as a system-level instruction; developer passes it as a developer message; remove omits the system message from the request.
- forceReasoning boolean
Force treating this model as a reasoning model. This is useful for "stealth" reasoning models (e.g. via a custom baseURL) where the model ID is not recognized by the SDK's allowlist. When enabled, the SDK applies reasoning-model parameter compatibility rules and defaults systemMessageMode to developer unless overridden.
- contextManagement Array<object> Enable server-side context management (compaction). When configured, the server automatically compresses conversation context when token usage crosses a specified threshold. Each object in the array should have: 
  - type: 'compaction'
  - compactThreshold: number — the token count at which compaction is triggered
- compactionTrigger boolean
Request explicit server-side compaction. When true, the provider appends a terminal { type: 'compaction_trigger' } item to the Responses input. Support depends on the configured Responses-compatible endpoint and model.
The OpenAI responses provider also returns provider-specific metadata:
For Responses models, you can type this metadata using OpenaiResponsesProviderMetadata:
The following OpenAI-specific metadata may be returned:
- responseId string | null | undefined The ID of the response. Can be used to continue a conversation.
- logprobs (optional) Log probabilities of output tokens (when enabled).
- serviceTier (optional) Service tier information returned by the API.
- reasoningContext (optional)
Effective persisted-reasoning context returned by GPT-5.6 ('current_turn' or 'all_turns').
- promptCacheDiagnostics (optional)
Cache comparison result. Contains type and, when supplied by OpenAI, reason, cache_missed_tokens, and comparison_reusable_tokens. Inner field names match
the API response. Available on generation, streaming, and batch results.
- inputTransformations (optional)
Input items that OpenAI changed before generation, such as dropped reasoning
items. Each entry contains type, action, reason, and, when supplied by
OpenAI, id. Available on generation, streaming, and batch results.
Preserving Reasoning Across Turns
OpenAI may drop reasoning items after edits to the context that precedes them. This can increase reasoning token usage and reduce output quality. Preserve the original request settings and history, and append changes where possible:
- Use positioned configuration updates for reasoning effort and response formats.
- Keep tool definitions stable. Use allowedTools or toolChoice to restrict
calls; activeTools changes the request's tool definitions. To add function
tools after a tool result, use additional tools.
- Append trusted system messages with allowSystemInMessages: true for updated
developer instructions, instead of replacing earlier instructions. Reasoning
models map these to the developer role by default.
- Truncate tool results and downsize images or files before first sending them. Editing earlier results or pruning historical messages changes the prefix.
- Prefer OpenAI compaction when supported. With custom compaction, place summary items as late in the context as possible to limit reasoning loss. Configuration updates have the compaction restrictions below.
To check whether reasoning was dropped, read
providerMetadata.openai.inputTransformations:
Each removed reasoning item is listed with its id and a reason, for example
prefix_mismatch, model_mismatch, or end_user_mismatch. OpenAI returns an
empty array when nothing was removed. For streams, await
result.providerMetadata after consuming the stream.
See OpenAI's preserved reasoning guide.
Changing Response Formats Mid-Conversation
Append an empty system message with providerOptions.openai.textFormatUpdate
to change the model's response format at that position. It emits a
configuration_update input item and accepts the same format shape as
request-level textFormat. Keep the original request-level textFormat on
every call, and use Output.object with the current schema to parse and validate
the response:
If the first turn already uses Output.object, set textFormat to that
initial JSON schema format from the first call and keep it unchanged on later
calls. For an existing conversation that began without textFormat, match
the originally emitted text.format exactly, including the schema, its
normalization, the name (default 'response'), strictness (default true),
and any description. Switching such a conversation to { type: 'text' }
changes its prefix. The example below starts with plain text, so its original
format is { type: 'text' }.
Replay all earlier update messages in their original positions. To return to
plain text, append textFormatUpdate: { type: 'text' } and omit Output.object
on that call. For schema-to-schema changes, append the new schema and use the
matching Output.object while keeping the original textFormat unchanged.
textFormat overrides the wire format, so it must agree with the effective
format after all updates; Output still validates against its own schema.
These controls also work with streamText and previousResponseId, and share
the reasoning update restrictions. Combine textFormatUpdate
and reasoningEffortUpdate in one empty system message to change both settings;
consecutive configuration updates are rejected. After explicit compaction,
append a fresh update with the desired format and effort.
Omit request-level reasoningEffortUpdate when using message-level format
updates. It prepends an effort update and would create an invalid consecutive
pair if the input starts with a format update. Combine the changes in one empty
system message instead; earlier history is never merged or rewritten for you.
Cache Diagnostics
Set providerOptions.openai.promptCacheOptions.comparisonResponseId to compare
the current request with an earlier response:
For streams, await result.providerMetadata after consuming the stream.
Diagnostic types include cache_hit, cache_miss,
comparison_response_not_found, and unavailable. Diagnostics are best effort:
missing or unavailable diagnostics do not fail the generation. A cache_hit
means no miss was detected for that comparison; it does not prove reasoning
retention or that all input tokens were cached. Use
result.usage.inputTokenDetails.cacheReadTokens to measure reported cache reuse.
See OpenAI's cache diagnostics guide.
Changing Reasoning Effort Mid-Conversation
You can increase reasoning effort for difficult work or reduce it for routine follow-ups while preserving the conversation prefix for prompt caching:
- Set the initial effort with request-level reasoning and keep that setting
unchanged throughout the conversation.
- For later changes, add a message-level reasoningEffortUpdate before the next
user message, following
OpenAI's configuration update guidance.
The new effort applies until another update changes it. When sending conversation
history in messages, include earlier effort updates along with the other messages.
Represent an update as an empty system message with
providerOptions.openai.reasoningEffortUpdate.
You must set allowSystemInMessages: true to allow these trusted system messages.
In this example, the conversation starts at low effort and switches to high
effort for the follow-up. Both requests keep reasoning: 'low'.
The OpenAI Responses provider sends each message-level effort update as a
configuration_update input item.
Message-level updates also work with streamText and previousResponseId.
Restrictions
Effort updates are supported on GPT-6-family models with these settings:
- Each update must use exactly content: ''.
- Updates cannot be consecutive, even with the same effort. This also applies across the boundary with history referenced by previousResponseId or conversation.
Requests that violate these restrictions are rejected.
Effort update messages are sent even if systemMessageMode is set to
remove.
Compaction
Effort updates are incompatible with automatic compaction through
providerOptions.openai.contextManagement or compaction through OpenAI's
/responses/compact endpoint.
To compact conversations containing effort updates, use explicit
compaction with
providerOptions.openai.compactionTrigger.
After compaction, add a fresh effort update before the next user message,
as OpenAI recommends. Keep request-level reasoning unchanged.
Request-Level Update Option
The request-level providerOptions.openai.reasoningEffortUpdate option is a
convenience that prepends a configuration update to the input. When using
message-level updates, omit this option.
The request-level option continues to warn and omit updates for unsupported models or configurations.
Reasoning Output
For reasoning models like gpt-6-astra, you can enable reasoning summaries to see the model's thought process. Different models support different summarizers—for example, o4-mini supports detailed summaries. Set reasoningSummary: "auto" to automatically receive the richest level available. When reasoningEffort is set to a value other than 'none', the OpenAI Responses provider defaults reasoningSummary to 'detailed'; set reasoningSummary: null to omit reasoning summaries.
For non-streaming calls with generateText, the reasoning summaries are available in the reasoning field of the response:
Learn more about reasoning summaries in the OpenAI documentation.
WebSocket Transport
OpenAI's WebSocket API keeps a persistent connection open, which can significantly reduce Time-to-First-Byte (TTFB) in agentic workflows with many tool calls. After the initial connection, subsequent requests skip TCP/TLS/HTTP negotiation entirely.
The ai-sdk-openai-websocket-fetch
package provides a drop-in fetch replacement that routes streaming requests
through a persistent WebSocket connection.
$ pnpm add ai-sdk-openai-websocket-fetch
$ npm install ai-sdk-openai-websocket-fetch
$ yarn add ai-sdk-openai-websocket-fetch
$ bun add ai-sdk-openai-websocket-fetch
Pass the WebSocket fetch to createOpenAI via the fetch option:
The first request will be slower because it must establish the WebSocket connection (DNS + TCP + TLS + WebSocket upgrade). After that, subsequent steps in a multi-step tool-calling loop reuse the open connection, resulting in lower TTFB per step.
The WebSocket transport only routes streaming requests to the OpenAI Responses
API (POST /responses with stream: true) through the WebSocket. All other
requests (non-streaming, embeddings, etc.) fall through to the standard
fetch implementation.
You can see a live side-by-side comparison of HTTP vs WebSocket streaming performance in the demo app.
Verbosity Control
You can control the length and detail of model responses using the textVerbosity parameter:
The textVerbosity parameter scales output length without changing the underlying prompt:
- 'low': Produces terse, minimal responses
- 'medium': Balanced detail (default)
- 'high': Verbose responses with comprehensive detail
Namespaced Function Calls
OpenAI supports grouping related function tools into
namespaces.
When the Responses API returns a function_call with a namespace, the OpenAI provider
exposes this value on the generated tool-call part as
providerMetadata.openai.namespace.
When using streamText, the namespace is available on the tool-input-end event and on
the final tool-call event:
If you persist or reconstruct messages for later turns, preserve the OpenAI provider
metadata on tool-call parts. The SDK uses providerMetadata.openai.namespace or
providerOptions.openai.namespace to round-trip the namespace back to OpenAI on
subsequent requests.
Async Tool Calling
GPT-6 Astra and later Responses models support async tool calling. An async tool lets the model continue generating independent output after issuing the call instead of waiting for its result. Your application still executes the tool and sends its result in a later request using the original tool call ID.
Enable async calling on a function tool with providerOptions.openai.async:
The generated tool call exposes the provider marker as
providerMetadata.openai.async. Use providerMetadata.openai.responseId as the
next request's previousResponseId, and submit the result in a tool message with
the original toolCallId.
With streamText, OpenAI can continue streaming text after the completed
tool-call part. Use the tool's onInputAvailable callback to start work as soon
as that part arrives. If execute returns the same already-running promise, tool
execution overlaps the rest of the model stream. Omit execute when the job
should outlive the current generation and submit its result in a later request.
Async calling applies to directly called function and custom tools. It does not apply to hosted tools and should not be combined with programmatic tool calling.
Programmatic Tool Calling
OpenAI Programmatic Tool Calling lets supported Responses models generate and run
hosted JavaScript that coordinates client-side function tools. Add the hosted tool
with openai.tools.programmaticToolCalling(), then opt each eligible function into
programmatic calls with allowedCallers.
allowedCallers supports:
- ['direct'] (or omitted): only direct model tool calls
- ['programmatic']: only calls from hosted JavaScript
- ['direct', 'programmatic']: both invocation modes
Use outputSchema to describe the JSON value returned by the function. This schema
is sent to OpenAI as output_schema so generated JavaScript can safely use the
returned fields. It does not replace the tool's AI SDK output validation or execution
logic.
The provider preserves program code, replay fingerprints, program outputs, and nested
function caller metadata across the generateText and streamText tool loops,
including stateless requests with store: false. Programmatic invocation is
currently supported for AI SDK function tools; other OpenAI tool types remain
direct-only through this integration.
Treat generated programs and tool arguments as untrusted. Enforce authorization and approval inside every tool, avoid programmatic access to side-effecting tools unless the operation is idempotent, and set explicit step limits.
Web Search Tool
The OpenAI responses API supports web search through the openai.tools.webSearch tool.
openai.tools.webSearchPreview() is deprecated. Use
openai.tools.webSearch() instead. The existing searchContextSize and
userLocation options are supported by both tools.
result.sources and source stream events expose the URLs returned in
web_search_call.action.sources. These may include uncited URLs. Inline
references are available separately on text.citations and text-end.citations,
including titles and provider-supplied text ranges. Raw annotations remain in
text provider metadata. Citation-only responses and web_search_preview
responses without retrieval data retain citation-derived sources.
The web search tool supports the following configuration options:
- externalWebAccess boolean - Whether to use external web access for fetching live content. Defaults to true.
- searchContextSize 'low' | 'medium' | 'high' - Controls the amount of context used for the search. Higher values provide more comprehensive results but may have higher latency and cost.
- userLocation - Optional location information to provide geographically relevant results. Includes type (always 'approximate'), country, city, region, and timezone.
- filters - Optional filter configuration to restrict search results.
  - allowedDomains string[] - Up to 100 allowed domains for the search.
  - blockedDomains string[] - Up to 100 blocked domains for the search.
Omit the HTTP or HTTPS prefix from domain filters. Subdomains of configured domains are automatically included or excluded.
For detailed information on configuration options see the OpenAI Web Search Tool documentation.
File Search Tool
The OpenAI responses API supports file search through the openai.tools.fileSearch tool.
You can force the use of the file search tool by setting the toolChoice parameter to { type: 'tool', toolName: 'file_search' }.
The file search tool supports filtering with both comparison and compound filters:
Comparison filters - Filter by a single attribute:
- eq - Equal to
- ne - Not equal to
- gt - Greater than
- gte - Greater than or equal to
- lt - Less than
- lte - Less than or equal to
- in - Value is in array
- nin - Value is not in array
Compound filters - Combine multiple filters with and or or:
Image Generation Tool
OpenAI's Responses API supports multi-modal image generation as a provider-defined tool.
Availability is restricted to specific models (for example, gpt-5 variants).
You can use the image tool with either generateText or streamText:
When you set store: false, then previously generated images will not be
accessible by the model. We recommend using the image generation tool without
setting store: false.
To use xhigh or max quality, select gpt-image-2.5-flare or
gpt-image-2.5-sunburst as the image generation tool's model:
For complete details on model availability, image quality controls, supported sizes, and tool-specific parameters, refer to the OpenAI documentation:
- Image generation overview and models: OpenAI Image Generation
- Image generation tool parameters (background, size, quality, format, etc.): Image Generation Tool Options
Code Interpreter Tool
The OpenAI responses API supports the code interpreter tool through the openai.tools.codeInterpreter tool.
This allows models to write and execute Python code.
The code interpreter tool can be configured with:
- container: Either: 
  - a container ID (string) to reuse an existing container, or
  - a configuration object to create and configure a new container.
- container configuration object 
  - fileIds string[] — File IDs to make available in the container at startup
  - memoryLimit '1g' | '4g' | '16g' | '64g' — Memory limit for the container
  - networkPolicy — Network access policy for outbound requests:
    - { type: 'disabled' } — No outbound network access
    - { type: 'allowlist', allowedDomains: string[], domainSecrets?: Array<{ domain, name, value }> } — Allow outbound access only to the specified domains, with optional per-domain secrets
The organization's hosted tool settings must permit the requested network policy. An allowlist request cannot enable networking when the organization disables it.
When working with files generated by the Code Interpreter, reference
information can be obtained from both annotations in Text
Parts and providerMetadata in
Source Document Parts.
MCP Tool
The OpenAI responses API supports connecting to Model Context Protocol (MCP) servers through the openai.tools.mcp tool. This allows models to call tools exposed by remote MCP servers, service connectors, or Secure MCP tunnels.
For a private MCP server exposed through an OpenAI Secure MCP tunnel, provide its tunnel ID instead of a server URL or connector ID. First configure the tunnel in OpenAI and run its tunnel client against your MCP server. The SDK uses the existing tunnel; it does not create or discover one:
When reading a tunnel ID from an environment variable, check that it is defined
before passing it to tunnelId, which requires a string.
The MCP tool can be configured with:
- serverLabel string (required) A label to identify the MCP server. This label is used in tool calls to distinguish between multiple MCP servers.
- serverUrl string (required if connectorId and tunnelId are not provided)
The URL for the MCP server. Cannot be combined with tunnelId.
- connectorId string (required if serverUrl and tunnelId are not provided)
Identifier for a service connector. Cannot be combined with tunnelId.
- tunnelId string (required if serverUrl and connectorId are not provided)
Identifier for a configured OpenAI Secure MCP tunnel. Cannot be combined with serverUrl or connectorId. At least one target must be provided; existing URL and connector configurations remain compatible.
- serverDescription string (optional) Optional description of the MCP server that helps the model understand its purpose.
- allowedTools string[] | object (optional) Controls which tools from the MCP server are available. Can be: 
  - An array of tool names: ['tool1', 'tool2']
  - An object with filters:
- authorization string (optional) OAuth access token for authenticating with the MCP server or connector (including tunneled servers).
- headers Record<string, string> (optional) Optional HTTP headers to include in requests to the MCP server.
- requireApproval 'always' | 'never' | object (optional) Controls which MCP tool calls require user approval before execution. Can be: 
  - 'always': All MCP tool calls require approval
  - 'never': No MCP tool calls require approval (default)
  - An object with filters:
When approval is required, the model will return a tool-approval-request content part that you can use to prompt the user for approval. See Human in the Loop for more details on implementing approval workflows.
When requireApproval is not set, tool calls are approved by default. Be sure
to connect to only trusted MCP servers, who you trust to share your data with.
The OpenAI MCP tool is different from the general MCP client approach documented in MCP Tools. The OpenAI MCP tool is a built-in provider-defined tool that allows OpenAI models to directly connect to MCP servers, while the general MCP client requires you to convert MCP tools to AI SDK tools first.
Computer Tool
The OpenAI Responses API supports the GA computer tool through
openai.tools.computer. The model returns an ordered batch of browser or
desktop actions for your application to execute, and your application returns
an updated screenshot.
The execute callback receives:
- actions - An ordered array of click, double_click, drag, keypress, move, screenshot, scroll, type, and wait actions.
Execute every action in order before capturing the next screenshot.
- pendingSafetyChecks - Safety checks returned by OpenAI. Review these
before continuing and include accepted checks in
acknowledgedSafetyChecks.
- status - The computer call status.
The action union is also exported as OpenAIComputerAction. Action-specific
fields are:
Safety checks use the exported OpenAIComputerSafetyCheck type.
Return a computer_screenshot with either:
- imageUrl - A fully qualified URL or image data URL.
- fileId - The ID of an uploaded screenshot file.
detail can be auto, low, high, or original. original preserves the
captured resolution and is recommended when accurate coordinates are
important.
Computer calls and computer_call_output screenshot results are carried
through multi-step generations when using store, previousResponseId, or
OpenAI conversations. You can also set store: false; the provider will
serialize the complete call and screenshot result into each follow-up request.
Run computer use in an isolated browser or VM. Restrict reachable domains, accounts, credentials, environment variables, and file-system access. Treat on-screen content as untrusted prompt-injection input, require confirmation immediately before consequential actions, and avoid exposing sensitive information in screenshots.
Local Shell Tool
The OpenAI responses API support the local shell tool for Codex models through the openai.tools.localShell tool.
Local shell is a tool that allows agents to run shell commands locally on a machine you or the user provides.
Shell Tool
The OpenAI Responses API supports the shell tool through the openai.tools.shell tool.
The shell tool allows running bash commands and interacting with a command line.
The model proposes shell commands; your integration executes them and returns the outputs.
Running arbitrary shell commands can be dangerous. Always sandbox execution or add strict allow-/deny-lists before forwarding a command to the system shell.
The shell tool supports three environment modes that control where commands are executed:
Local Execution (default)
When no environment is specified (or type: 'local' is used), commands are executed locally via your execute callback:
Hosted Container (auto)
Set environment.type to 'containerAuto' to run commands in an OpenAI-hosted container. No execute callback is needed — OpenAI handles execution server-side:
The containerAuto environment supports:
- fileIds string[] - File IDs to make available in the container
- memoryLimit '1g' | '4g' | '16g' | '64g' - Memory limit for the container
- networkPolicy - Network access policy:
  - { type: 'disabled' } — no network access
  - { type: 'allowlist', allowedDomains: string[], domainSecrets?: Array<{ domain, name, value }> } — allow specific domains with optional secrets
Existing Container Reference
Set environment.type to 'containerReference' to use an existing container by ID:
Execute Callback
For local execution (default or type: 'local'), your execute function must return an output array with results for each command:
- stdout string - Standard output from the command
- stderr string - Standard error from the command
- outcome - Either { type: 'timeout' } or { type: 'exit', exitCode: number }
Skills
Skills are versioned bundles of files with a SKILL.md manifest that extend the shell tool's capabilities. They can be attached to both containerAuto and local environments.
Container skills support two formats — by reference (for skills uploaded to OpenAI) or inline (as a base64-encoded zip):
Local skills point to a directory on disk containing a SKILL.md file:
For more details on creating skills, see the OpenAI Skills documentation.
Apply Patch Tool
The OpenAI Responses API supports the apply patch tool for GPT-5.1 models through the openai.tools.applyPatch tool.
The apply patch tool lets the model create, update, and delete files in your codebase using structured diffs.
Instead of just suggesting edits, the model emits patch operations that your application applies and reports back on,
enabling iterative, multi-step code editing workflows.
Your execute function must return:
- status 'completed' | 'failed' - Whether the patch was applied successfully
- output string (optional) - Human-readable log text (e.g., results or error messages)
Tool Search
Tool search allows the model to dynamically search for and load tools into context as needed,
rather than loading all tool definitions up front. This can reduce token usage, cost, and latency
when you have many tools. Mark the tools you want to make searchable with deferLoading: true
in their providerOptions.
There are two execution modes:
- Server-executed (hosted): OpenAI searches across the deferred tools declared in the request and returns the loaded subset in the same response. No extra round-trip is needed.
- Client-executed: The model emits a tool_search_call, your application performs the lookup, and you return the matching tools via the execute callback.
Server-Executed (Hosted) Tool Search
Use hosted tool search when the candidate tools are already known at request time.
Add openai.tools.toolSearch() with no arguments and mark your tools with deferLoading: true:
In hosted mode, the model internally searches the deferred tools, loads the relevant ones, and
proceeds to call them — all within a single response. The tool_search_call and
tool_search_output items appear in the response with execution: 'server' and call_id: null.
Namespaces
Use providerOptions.openai.namespace to group related function tools for OpenAI.
The SDK keeps each tool executable as a normal AI SDK tool, but serializes grouped
tools as OpenAI namespace entries in the request:
Tools in the same namespace must use the same namespace name and description.
For best results with tool search, keep namespace descriptions concise and put
detailed usage guidance on the individual function tools.
Client-Executed Tool Search
Use client-executed tool search when tool discovery depends on runtime state — for example,
tools that vary per tenant, project, or external system. Pass execution: 'client' along with
a description, parameters schema, and an execute callback:
In client mode, the flow spans two steps:
- Step 1: The model emits a tool_search_call with execution: 'client' and a non-null call_id. The SDK calls your execute callback with the search arguments. Your callback returns the discovered tools.
- Step 2: The SDK sends the tool_search_output (with the matching call_id) back to the model. The model can now call the loaded tools as normal function calls.
For more details, see the OpenAI Tool Search documentation.
Load tools after an ordinary tool result
When your own search function discovers tools, attach
providerOptions.openai.additionalTools to its tool-result part. The Responses
provider preserves the ordinary result and emits an additional_tools item
immediately after it. Replaying the same messages preserves that insertion point.
Because messages can contain replayed, client-supplied history, each entry only
selects a tool that is registered in tools; the provider sends the definition
it derives from that tool, including its description and input schema. Entries
for tools that are not registered for the request are dropped with a warning.
additionalTools accepts OpenAI-format tool definitions:
- type: 'function' with name, parameters, and optional description, strict and defer_loading
- type: 'custom' with name and optional description and format
- type: 'namespace' with name, description, and a non-empty tools list of
function definitions
Entries only select registered tools; the description, parameters,
strict, defer_loading, and format in an entry are not sent. The provider
sends the definition derived from the registered tool instead: function and
namespace entries use that tool's description, input schema, strict setting,
and deferLoading option, and custom entries use its description and format.
A namespace entry loads only the registered tools whose names it lists. An entry
can also name a tool that is already part of the request tools; the provider then
sends that tool's definition again at the named position. Tools that set
allowedCallers cannot be loaded from history, because an inserted definition
cannot carry that restriction; their entries are dropped with a warning. When the
request sets allowedTools, history can only load tools in that set, and
namespace entries are not loaded. Register every tool you load this way, usually
with omitFromRequestTools: true, and keep its name aligned with the entry. An
empty array emits no item.
Load tools at any point in the conversation
To add tools somewhere other than after a tool result, add an empty system message
with providerOptions.openai.additionalTools at that point. The Responses provider
emits an additional_tools item in its place, so the earlier history and the
top-level tool list stay unchanged. This requires allowSystemInMessages: true.
The same registration check applies: every entry must refer to a tool in tools,
and the provider sends the registered definition.
The control message must have empty content. It can be combined with
reasoningEffortUpdate or textFormatUpdate on the same message, in which case
the configuration update comes first.
omitFromRequestTools: true omits only the function's top-level Responses tool
definition. Keep the function in tools and, if you use activeTools, include it
there too: inactive tools cannot be executed. Use automatic tool choice for these
functions; OpenAI cannot force or allow-list a tool absent from the top-level list.
Omission only affects serialization: decide which tools a user may run with
activeTools or by choosing which tools to register on the server, not by
leaving them out of the request.
Both generateText and streamText support this representation. For streaming,
append await result.responseMessages when replaying the conversation. This
support is for direct @ai-sdk/openai Responses requests; AI Gateway support is
not guaranteed by this provider option.
Custom Tool
The OpenAI Responses API supports
custom tools
through the openai.tools.customTool tool.
Custom tools return a raw string instead of JSON, optionally constrained to a grammar
(regex or Lark syntax). This makes them useful for generating structured text like
SQL queries, code snippets, or any output that must match a specific pattern.
Custom tools also work with streamText:
The custom tool can be configured with:
- description string (optional) - A description of what the tool does, to help the model understand when to use it.
- format object (optional) - The output format constraint. Omit for unconstrained text output.
  - type 'grammar' | 'text' - The format type. Use 'grammar' for constrained output or 'text' for explicit unconstrained text.
  - syntax 'regex' | 'lark' - (grammar only) The grammar syntax. Use 'regex' for regular expression patterns or 'lark' for Lark parser grammar.
  - definition string - (grammar only) The grammar definition string (a regex pattern or Lark grammar).
- execute function (optional) - An async function that receives the raw string input and returns a string result. Enables multi-turn tool calling.
Restricting Callable Tools
The allowedTools provider option restricts which of the tools you declared the model is allowed to
call, while still sending the full tools list to OpenAI. Because the tools list stays byte-identical
across requests, the prompt cache is preserved — unlike activeTools, which removes tools from the
request and invalidates the cache whenever the allow-list changes.
allowedTools is only supported by the Responses API, and it overrides the request-level toolChoice.
- toolNames string[] - The tools the model may call, named as you declared them in tools. For
provider-defined tools you may also use the canonical OpenAI name (for example web_search).
- mode 'auto' | 'required' (optional) - 'auto' (default) lets the model pick one of the allowed
tools or answer with a message; 'required' forces it to call at least one of them.
Both function tools and provider-defined tools can be allow-listed, including web search, file search, image generation, code interpreter, computer, apply patch, shell, programmatic tool calling, custom tools, and MCP servers.
If a name matches both a tool you declared and the canonical OpenAI name of a different tool, the tool you declared under that name wins, and a warning reports the ambiguity. If several tools share the same canonical name — two MCP servers, for example — that name is ambiguous, so it is dropped with a warning; name those tools as you declared them instead.
Some tools cannot be allow-listed, because OpenAI's allowed_tools only sees
the eagerly-loaded tool list: the tool search tool, tools
marked with deferLoading or omitFromRequestTools, and tools grouped into a
namespace. Naming one of these in allowedTools removes it from the
allow-list and emits a warning; if that leaves no tools at all, the request
fails with an error instead of silently sending no restriction.
An MCP server is allow-listed as a whole: the entry carries the server label,
so every tool on that server is callable. To restrict which tools on a server
the model may call, use the MCP tool's own allowedTools argument.
Image Inputs
The OpenAI Responses API supports Image inputs for appropriate models.
You can pass Image files as part of the message content using the file type with an image media type:
The model will have access to the image and will respond to questions about it.
The image should be passed using the data field.
You can also pass a file-id from the OpenAI Files API.
You can also pass the URL of an image.
PDF Inputs
The OpenAI Responses API supports reading PDF files.
You can pass PDF files as part of the message content using the file type:
You can also pass a file-id from the OpenAI Files API.
You can also pass the URL of a pdf.
The model will have access to the contents of the PDF file and
respond to questions about it.
The PDF file should be passed using the data field,
and the mediaType should be set to 'application/pdf'.
Video Understanding
gpt-6.3-astra supports video understanding in the OpenAI Responses API through the openai.tools.videoRead tool and video/* file references in user messages.
Video understanding is gated to gpt-6.3-astra in the Responses API. Other models and the Chat Completions API reject video understanding requests.
Hosted Video Reads (execution: 'server')
Upload the video with purpose: 'user_data' using the Files API, pass its providerReference as a video/* file part, and include openai.tools.videoRead({ execution: 'server' }).
For a follow-up on a stored response, pass its ID as previousResponseId and send only the new question.
Client-Side Video Reads (execution: 'client')
Client video reads default to store: false when conversation is omitted.
Omit previousResponseId when using client video reads so the SDK can replay calls and results in its stateless tool loop.
Return the duration, frame dimensions, source frame rate, and audio flag for metadata calls. For an unavailable segment, a read result can contain a short, user-safe explanation.
To keep video files in your own storage, set execution: 'client' on openai.tools.videoRead, pass a client video_id via data: { type: 'reference', reference: { openai: 'checkout' } }, and handle both metadata and read requests in execute:
Audio Understanding
gpt-6.3-astra supports direct audio understanding in the OpenAI Responses API through audio/* file parts in user messages. Supported formats are .wav (audio/wav), .mp3 (audio/mpeg), .m4a (audio/mp4), .webm (audio/webm), .ogg (audio/ogg), and raw mono signed 16-bit little-endian .pcm (audio/pcm).
Audio understanding in the Responses API is gated to gpt-6.3-astra. Remote audio URLs are not supported; supply either inline audio bytes/base64 or an uploaded Files API reference (purpose: 'user_data').
Inline and Uploaded Audio
Raw PCM and Prompt Caching
For raw PCM (audio/pcm), provide providerOptions.openai.audioFormat with an integer sampleRate between 8,000 and 48,000 Hz. To cache a recording across follow-up questions, set promptCacheOptions: { mode: 'explicit' } on the request and promptCacheBreakpoint: { mode: 'explicit' } on the audio part:
Structured Outputs
The OpenAI Responses API supports structured outputs. You can use generateText or streamText with Output to enforce structured outputs.
For non-streaming JSON output with generateText, when a response contains
messages marked with phase: 'final_answer', the SDK parses only the last such
message into result.output. This prevents commentary or repeated final answers
from being joined into invalid JSON. The returned text, content, response
messages, and token usage still include the complete response as before.
Refusals
The Responses API can answer a request with a refusal content part instead of
output_text. The provider surfaces the refusal explanation as text, and
reports a content-filter finish reason in both generateText and
streamText. When the same response also contains a client-side function call,
the finish reason is tool-calls instead, so the tools are still executed; the
refusal text remains part of the content.
Refusal content parts mainly appear with structured outputs (Output.object or
a JSON schema passed to the model). With structured output, a refusal means no
object can be generated: generateText throws NoObjectGeneratedError with the
refusal text on error.text and error.finishReason set to 'content-filter'.
Without structured output, the model may still decline in plain text. Such a
response arrives as ordinary text with a stop finish reason, so check the text
in your application if you need to detect declines.
Typed providerMetadata in Text Parts
When using the OpenAI Responses API, the SDK attaches OpenAI-specific metadata to output parts via providerMetadata.
This metadata can be used on the client side for tasks such as rendering citations or downloading files generated by the Code Interpreter. To enable type-safe handling of this metadata, the AI SDK exports dedicated TypeScript types.
For text parts, when part.type === 'text', the providerMetadata is provided in the form of OpenaiResponsesTextProviderMetadata.
This metadata includes the following fields:
- itemId The ID of the output item in the Responses API.
- annotations (optional)
An array of annotation objects generated by the model.
If no annotations are present, this property itself may be omitted (undefined).
Each element in annotations is a discriminated union with a required type field. Supported types include, for example:
  - url_citation
  - file_citation
  - container_file_citation
  - file_path
These annotations directly correspond to the annotation objects defined by the Responses API and can be used for inline reference rendering or output analysis. For details, see the official OpenAI documentation: Responses API – output text annotations.
When implementing file downloads for files generated by the Code Interpreter,
the container_id and file_id available in providerMetadata can be used
to retrieve the file content. For details, see the Retrieve container file
content
API.
Typed providerMetadata in Reasoning Parts
When using the OpenAI Responses API, reasoning output parts can include provider metadata.
To handle this metadata in a type-safe way, use OpenaiResponsesReasoningProviderMetadata.
For reasoning parts, when part.type === 'reasoning', the providerMetadata is provided in the form of OpenaiResponsesReasoningProviderMetadata.
This metadata includes the following fields:
- itemId
The ID of the reasoning item in the Responses API.
- reasoningEncryptedContent (optional)
Encrypted reasoning content (only returned when requested viainclude: ['reasoning.encrypted_content']).
When file-search results are included in the API response, each retrieved file
is exposed once as a document source, even if it has multiple matching passages
or is not cited. Inline file citations are available on text.citations and
text-end.citations. If the response omits file-search results, file citations
also remain document sources for compatibility. Generated file paths remain
source parts and are not treated as citations.
Typed providerMetadata in Source Document Parts
For source document parts, when part.type === 'source' and sourceType === 'document', the providerMetadata is provided as OpenaiResponsesSourceDocumentProviderMetadata.
This metadata is also a discriminated union with a required type field. Supported types include:
- file_search (retrieved file; includes fileId)
- file_citation
- container_file_citation
- file_path
Each type includes the identifiers required to work with the referenced resource, such as fileId and containerId.
Annotations in text parts follow the OpenAI Responses API specification and
therefore use snake_case properties (e.g. file_id, container_id). In
contrast, providerMetadata for source document parts is normalized by the
SDK to camelCase (e.g. fileId, containerId). Fields that depend on the
original text content, such as start_index and end_index, are omitted, as
are fields like filename that are directly available on the source object.
Compaction
The OpenAI Responses API supports server-side context compaction. When enabled, the server automatically compresses conversation context when token usage crosses a configured threshold. This is useful for long-running conversations or agent loops where you want to stay within token limits without manually managing context.
The compaction item returned by the server is opaque and encrypted — it carries forward key prior state and reasoning into the next turn using fewer tokens. The AI SDK handles this automatically: compaction items are returned as text parts with special providerMetadata, and when passed back in subsequent requests they are sent as compaction input items.
Configuration:
- type — Must be 'compaction'
- compactThreshold — The token count at which compaction is triggered. When the rendered input token count crosses this threshold, the server runs a compaction pass before continuing inference.
Server-side compaction is ZDR-friendly when you set store: false on your
requests.
Explicit Compaction
For Responses-compatible endpoints that support explicit compaction, set
compactionTrigger: true. The provider appends the required
{ type: 'compaction_trigger' } request control after all converted messages
and input items.
This is distinct from contextManagement, which configures automatic,
threshold-based compaction. When omitted or false, compactionTrigger does
not add an input item. The resulting compaction output uses the existing
openai.compaction custom part representation. Endpoint and model support can
vary.
Detecting Compaction in Streams
When using streamText, you can detect compaction by checking the providerMetadata on text-start and text-end events:
Compaction in UI Applications
When using useChat or other UI hooks, compaction items appear as text parts with providerMetadata. You can detect and style them differently in your UI:
The metadata includes the following fields:
- type — Always 'compaction'
- itemId string — The ID of the compaction item in the Responses API
- encryptedContent string (optional) — The encrypted compaction state. This is automatically sent back to the API when the message is included in subsequent requests.
Batch
Batch support is experimental and the API may change in patch releases.
The OpenAI provider supports asynchronous text generation through the Batch API. Pass the OpenAI provider to the AI SDK's Batch API for the complete workflow, including polling, persistence, and result handling.
Each request specifies its type and model. OpenAI requires every text
request in a batch to use the same model and throws before submission when the
models differ.
Provider Options
Batch-level options go in providerOptions.openai:
- inputFileExpiresAfter number Time to live in seconds for the uploaded batch input file. OpenAI accepts integers from 3600 (1 hour) to 2592000 (30 days). Defaults to 48 hours.
- outputFileExpiresAfter number Time to live in seconds for the batch output and error files, measured from when each file is created. OpenAI accepts integers from 3600 (1 hour) to 2592000 (30 days). When omitted, OpenAI's default file retention applies.
Provider Metadata
The batch start result includes providerMetadata.openai.inputFileId and,
when OpenAI reports it, inputFileExpiresAt. experimental_getBatchStatus results, and each item in the batches array of
experimental_listBatches results (not the page itself), include
providerMetadata.openai.outputFileId and errorFileId once OpenAI has
created those files; experimental_startBatch results do not. A reported file ID does not mean the file can still be
downloaded: it may have expired or been deleted.
Webhooks
The OpenAI Batch API does not support per-batch webhooks. When you provide a
webhookUrl, the provider returns an unsupported warning and starts the batch
without a webhook.
Chat Models
You can create models that call the OpenAI chat API using the .chat() factory method.
The first argument is the model id, e.g. gpt-6-astra.
The OpenAI chat models support tool calls and some have multi-modal capabilities.
Use this factory when a custom baseURL points at an OpenAI-compatible endpoint
that implements Chat Completions but not the Responses API.
OpenAI chat models support also some model specific provider options that are not part of the standard call settings.
You can pass them in the providerOptions argument:
The following optional provider options are available for OpenAI chat models:
- logitBias Record<number, number> Modifies the likelihood of specified tokens appearing in the completion. Accepts a JSON object that maps tokens (specified by their token ID in the GPT tokenizer) to an associated bias value from -100 to 100. You can use this tokenizer tool to convert text to token IDs. Mathematically, the bias is added to the logits generated by the model prior to sampling. The exact effect will vary per model, but values between -1 and 1 should decrease or increase likelihood of selection; values like -100 or 100 should result in a ban or exclusive selection of the relevant token. As an example, you can pass {"50256": -100} to prevent the token from being generated.
- logprobs boolean | number Return the log probabilities of the tokens. Including logprobs will increase the response size and can slow down response times. However, it can be useful to better understand how the model is behaving. Setting to true will return the log probabilities of the tokens that were generated. Setting to a number will return the log probabilities of the top n tokens that were generated.
- parallelToolCalls boolean Whether to enable parallel function calling during tool use. Defaults to true.
- user string A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. Learn more.
- reasoningEffort 'none' | 'minimal' | 'low' | 'medium' | 'high' | 'xhigh' | 'max' Reasoning effort for reasoning models. Defaults to medium. If you use providerOptions to set the reasoningEffort option, this
model setting will be ignored.
Supported reasoning efforts vary by model. GPT-5.6 supports 'none', 'low', 'medium', 'high', 'xhigh', and 'max'.
- maxCompletionTokens number Maximum number of completion tokens to generate. Useful for reasoning models.
- store boolean Whether to enable persistence in Responses API.
- metadata Record<string, string> Metadata to associate with the request.
- prediction Record<string, any> Parameters for prediction mode.
- serviceTier 'auto' | 'flex' | 'priority' | 'fast' | 'ultrafast' | 'default' Service tier for the request. Set to 'flex' for 50% cheaper processing
at the cost of increased latency (available for o3, o4-mini, and gpt-5 models).
Set to 'priority' for faster processing with Enterprise access (available for gpt-4, gpt-5, gpt-5-mini, o3, o4-mini; gpt-5-nano is not supported).
'fast' is OpenAI's newer name for the 'priority' tier; the two are interchangeable, and responses from
gpt-5.6 and earlier report serviceTier: 'priority' for either.
Set to 'ultrafast' for access-controlled Ultrafast processing on gpt-6-astra, gpt-6.1-sol, gpt-6.2-astra, and gpt-6.2-sol. gpt-5.6-sol does not accept this tier.
GPT-6.3 Astra supports fast and does not support ultrafast.
Defaults to 'auto'.
- strictJsonSchema boolean Whether to use strict JSON schema validation.
Defaults to true.
- textVerbosity 'low' | 'medium' | 'high' Controls the verbosity of the model's responses. Lower values will result in more concise responses, while higher values will result in more verbose responses.
GPT-4.1, GPT-4.1 mini/nano, GPT-4o, and GPT-4o mini accept only 'medium'.
- promptCacheKey string A cache key for manual prompt caching control. Used by OpenAI to cache responses for similar requests to optimize your cache hit rates.
- promptCacheOptions object Configures prompt caching for GPT-5.6 and later models. mode can be 'implicit' or 'explicit', and ttl currently only supports '30m'. In explicit mode, only content blocks marked with a prompt cache breakpoint are cached.
- promptCacheRetention 'in_memory' | '24h' The legacy prompt cache retention policy. GPT-5.5 and GPT-5.6 models accept only '24h'; 'in_memory' is not supported on those models. GPT-5.6 also supports promptCacheOptions.ttl. For GPT-6 models, use promptCacheOptions.ttl instead.
- safetyIdentifier string A stable identifier used to help detect users of your application that may be violating OpenAI's usage policies. The IDs should be a string that uniquely identifies each user.
- systemMessageMode 'system' | 'developer' | 'remove' Override the system message mode for this model. If not specified, the mode is automatically determined based on the model. system uses the 'system' role for system messages (default for most models); developer uses the 'developer' role (used by reasoning models); remove removes system messages entirely.
- forceReasoning boolean Force treating this model as a reasoning model. This is useful for "stealth" reasoning models (e.g. via a custom baseURL) where the model ID is not recognized by the SDK's allowlist. When enabled, the SDK applies reasoning-model parameter compatibility rules and defaults systemMessageMode to developer unless overridden.
Message Names
Chat Completions accepts an optional participant name on each system, developer,
user, or assistant message. Set providerOptions.openai.name on the message to
help the model distinguish participants with the same role. Use pseudonyms instead
of personal identifiers when possible; names are sent to the provider with the
message.
Names also work with streamText. Configure them on the message, rather than on
individual content parts or in the call-level provider options. Non-string values
are rejected during provider option validation. Tool messages do not support
participant names: a configured name is omitted with an unsupported warning.
This option applies to Chat Completions through openai.chat(), including Azure
Chat models using providerOptions.openai.name. The default OpenAI Responses
model does not support message names. A name identifies a conversation participant;
it is separate from the call-level user and safetyIdentifier options.
Reasoning
OpenAI has introduced the o1,o3, and o4 series of reasoning models.
Currently, o4-mini, o3, o3-mini, and o1 are available via both the chat and responses APIs. The
model gpt-5.1-codex-mini is available only via the responses API.
Reasoning models currently only generate text, have several limitations, and are only supported using generateText and streamText.
They support additional settings and response metadata:
- You can use providerOptions to set
  - the reasoningEffort option (or alternatively the reasoningEffort model setting), which determines the amount of reasoning the model performs.
- You can use the response usage to access the number of reasoning tokens that the model generated via usage.outputTokenDetails.reasoningTokens.
System messages are automatically converted to OpenAI developer messages for reasoning models when supported.
- You can control how system messages are handled by providerOptions systemMessageMode:
  - developer: treat the prompt as a developer message (default for reasoning models).
  - system: keep the system message as a system-level instruction.
  - remove: remove the system message from the messages.
Reasoning models require additional runtime inference to complete their reasoning phase before generating a response. This introduces longer latency compared to other models.
maxOutputTokens is automatically mapped to max_completion_tokens for
reasoning models.
Strict Structured Outputs
Strict structured outputs are enabled by default.
You can disable them by setting the strictJsonSchema option to false.
OpenAI structured outputs have several limitations, in particular around the supported schemas, and are therefore opt-in.
For example, optional schema properties are not supported.
You need to change Zod .nullish() and .optional() to .nullable().
Refusals
Refusals mainly happen when you request structured outputs. When OpenAI declines
a request, the provider surfaces the refusal explanation as text and reports a
content-filter finish reason in both generateText and streamText:
When you request structured output, a refusal means that no object can be
generated: generateText throws NoObjectGeneratedError with the refusal text
on error.text.
When you request logprobs, providerMetadata.openai.logprobs contains the
logprobs of all emitted tokens: the content logprobs first, followed by the
refusal logprobs. This is the same for generateText and streamText; with
streamText, the logprobs of all streamed tokens are reported when the stream
finishes.
Logprobs
OpenAI provides logprobs information for completion/chat models.
You can access it in the providerMetadata object.
Image Support
The OpenAI Chat API supports Image inputs for appropriate models.
You can pass Image files as part of the message content using the file type with an image media type:
The model will have access to the image and will respond to questions about it.
The image should be passed using the data field.
You can also pass the URL of an image.
PDF support
The OpenAI Chat API supports reading PDF files.
You can pass PDF files as part of the message content using the file type:
The model will have access to the contents of the PDF file and
respond to questions about it.
The PDF file should be passed using the data field,
and the mediaType should be set to 'application/pdf'.
You can also pass a file-id from the OpenAI Files API.
You can also pass the URL of a PDF.
Predicted Outputs
OpenAI supports predicted outputs for gpt-4o and gpt-4o-mini.
Predicted outputs help you reduce latency by allowing you to specify a base text that the model should modify.
You can enable predicted outputs by adding the prediction option to the providerOptions.openai object:
OpenAI provides usage information for predicted outputs (acceptedPredictionTokens and rejectedPredictionTokens).
You can access it in the providerMetadata object.
OpenAI Predicted Outputs have several limitations, e.g. unsupported API parameters and no tool calling support.
Image Detail
You can use the openai provider option to set the image input detail to high, low, original, or auto:
For GPT-5.6, original preserves the input dimensions without resizing to a patch budget or pixel-dimension limit. auto and an omitted detail setting use the same sizing behavior as original, which can increase input token usage for large images.
Because the UIMessage type (used by AI SDK UI hooks like useChat) does not
support the providerOptions property, you can use convertToModelMessages
first before passing the messages to functions like generateText or
streamText. For more details on providerOptions usage, see
here.
Distillation
OpenAI supports model distillation for some models.
If you want to store a generation for use in the distillation process, you can add the store option to the providerOptions.openai object.
This will save the generation to the OpenAI platform for later use in distillation.
Prompt Caching
OpenAI has introduced Prompt Caching for supported models
including gpt-4o and gpt-4o-mini.
- Prompt caching is automatically enabled for these models, when the prompt is 1024 tokens or longer. It does not need to be explicitly enabled.
- You can use the response usage to access the number of prompt tokens that were a cache hit via usage.inputTokenDetails.cacheReadTokens.
- For GPT-5.6 and later models, usage.inputTokenDetails.cacheWriteTokens reports tokens written to the cache.
- For GPT-5.6 and later models, promptCacheOptions.ttl sets a minimum cache lifetime of 30 minutes. Chat models only support '30m'. The 12-hour lifetime is available on Responses models. Earlier models generally retain in-memory prefixes for 5-10 minutes of inactivity, up to one hour.
If the number of cached tokens drops after you load the conversation history from a database, see Prompt Cache Misses With Stored Messages.
To improve cache hit rates, you can manually control caching using the promptCacheKey option:
GPT-5.6 and later models support explicit cache breakpoints on text, image, and file content blocks. Earlier models reject breakpoints, so the provider leaves them out of the request and returns a warning. Set a request-level cache key and mark the end of each reusable prefix with promptCacheBreakpoint. With Responses models, a breakpoint can set its own ttl (for example { mode: 'explicit', ttl: '12h' }) to override the request-level promptCacheOptions.ttl:
In 'implicit' mode, OpenAI places an automatic breakpoint on the latest message and also honors explicit breakpoints. In 'explicit' mode, only marked content blocks are eligible for caching; a request without any explicit breakpoint does not use prompt caching.
The content of a system message is a single string, so a breakpoint on a system message marks the end of the whole message. To cache instructions that stay the same while other instructions change between requests, pass them as separate system messages and set the breakpoint on the stable one:
The cached prefix ends after the first system message, so later requests read it from the cache when only the second message changes. A single system message that contains both parts changes with every request and is written to the cache again each time.
For models before GPT-5.6 that support extended caching, you can keep cached prefixes active for up to 24 hours:
Audio Input
With the gpt-4o-audio-preview model, you can pass audio files to the model.
The gpt-4o-audio-preview model is currently in preview and requires at least
some audio inputs. It will not work with non-audio data.
Completion Models
You can create models that call the OpenAI completions API using the .completion() factory method.
The first argument is the model id.
Currently only gpt-3.5-turbo-instruct is supported.
OpenAI completion models support also some model specific settings that are not part of the standard call settings. You can pass them as an options argument:
The following optional provider options are available for OpenAI completion models:
- echo: boolean Echo back the prompt in addition to the completion.
- logitBias Record<number, number> Modifies the likelihood of specified tokens appearing in the completion. Accepts a JSON object that maps tokens (specified by their token ID in the GPT tokenizer) to an associated bias value from -100 to 100. You can use this tokenizer tool to convert text to token IDs. Mathematically, the bias is added to the logits generated by the model prior to sampling. The exact effect will vary per model, but values between -1 and 1 should decrease or increase likelihood of selection; values like -100 or 100 should result in a ban or exclusive selection of the relevant token. As an example, you can pass {"50256": -100} to prevent the <|endoftext|>
token from being generated.
- logprobs boolean | number Return the log probabilities of the tokens. Including logprobs will increase the response size and can slow down response times. However, it can be useful to better understand how the model is behaving. Setting to true will return the log probabilities of the tokens that were generated. Setting to a number will return the log probabilities of the top n tokens that were generated.
- suffix string The suffix that comes after a completion of inserted text.
- user string A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. Learn more.
Model Capabilities
Use openaiModelCapabilities(modelId) to look up a model's capabilities and
provider options by endpoint. Model IDs have autocomplete, and the lookup requires
no API call. It returns undefined for unknown model IDs.
The table above lists popular models. Please see the OpenAI docs for a full list of available models. The table above lists popular models. You can also pass any available provider model ID as a string if needed.
Request Capabilities
Reasoning and sampling support depend on the selected model and request options. Conditional cells describe when a parameter is supported. Every reasoning model lists the reasoning efforts it accepts. "Not declared" means the model does not reason.
GPT-5 Pro, GPT-5.2 Pro, and GPT-5.4 Pro use the Responses API. GPT-5 Pro and GPT-5.4 Pro do not support flex processing. GPT-5.2 Pro flex processing can be limited by available capacity.
For GPT-5.1, GPT-5.2, GPT-5.4 (including mini/nano), GPT-5.5, and GPT-5.6
models, logprobs require reasoning effort 'none'. GPT-5, GPT-5 mini/nano,
GPT-5 Pro, GPT-5.2 Pro, and GPT-5.4 Pro do not support logprobs. Unsupported
logprobs settings are removed with a warning.
The catalog retains discontinued model IDs for compatibility. These include GPT-4.1 nano, GPT-5 chat-latest, GPT-5 Codex, GPT-5.1 chat-latest/Codex/Codex mini, GPT-5.2 and GPT-5.3 chat-latest, GPT-image-1, GPT-image-1 mini, GPT-image-1.5, and DALL-E 2/3; their historical capability entries do not indicate API availability.
Realtime Models
OpenAI Realtime also supports trusted server-owned connections through getServerWebSocketConfig({ intent }), with conversation and transcription intents and normalized completion usage. Use the same intent for connection setup and event serialization. OpenAI Live retains its conversation-only server connection API and duration snapshots.
Use .experimental_realtime() for both OpenAI Realtime
and OpenAI Live models.
The OpenAI-only api option accepts 'live' or 'realtime' and takes precedence
over model-ID selection. Without it, the known gpt-live-1 ID uses Live and other
IDs retain the Realtime default. The provider does not switch APIs after a failed
request. Both model implementations use the existing experimental realtime interface.
Live supports browser WSS sessions through an application-owned relay with client
delegation, using experimental_useRealtime for the browser runtime, and optional
browser-direct WebRTC. Your application owns the agent and tool execution; Live
delegations do not invoke onToolCall. For a low-level server adapter, obtain server-only connection
settings with await liveModel.getServerWebSocketConfig() and serialize commands with
liveModel.serializeClientEvent(). Connection settings resolve asynchronously when
using an asynchronous API key supplier. Create one parser per connection with
liveModel.createServerEventParser() and pass incoming JSON to the returned
function. It returns arrays of normalized events and retains each original event
in raw.
For a token-based Realtime API session, create a short-lived token on your
server with openai.experimental_realtime.getToken():
Live does not use Realtime client-secret minting. Calling getToken for a known
Live model or with api: 'live' rejects before a mint request. Live's WebSocket
connection authenticates on a trusted server; keep the provider API key out of
browser code. The API selector chooses a protocol, not a different authentication
capability for the same model.
Browser authentication to an application-owned relay is separate from OpenAI authentication. Protect that relay with your application's session or short-lived credential; an origin check alone is not user authentication. The relay uses its server-held OpenAI key upstream. Selecting a Live model does not make the Realtime client-secret endpoint compatible with the Live API.
For browser-direct Live WebRTC, an authenticated application endpoint performs the
SDP exchange through liveModel.doCreateWebRTCSession({ sdp, sessionConfig, abortSignal })
using the server's project key. The browser receives the
session connection answer, not the project key or a Realtime client secret. This
setup endpoint still needs application authentication. See the
experimental_useRealtime reference
f
