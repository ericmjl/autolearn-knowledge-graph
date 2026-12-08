---
type: "raw-source"
title: "Tool calling"
url: "https://dev.meta.ai/docs/tool-search"
url_aliases: []
url_sha256: "f9ecef76eb6a4e2e"
fetched_at: "2026-12-08T04:03:51Z"
fetch_status: "ok"
added: "2026-12-08T04:03:51Z"
---

# Tool calling

- What this is: Web page from Meta Model API.
- Topics it supports: [[Context, memory and tools]]
- Why you kept it: How deferred tool schemas interact with prompt caching and per-schema billing over long conversations
- Link: <https://dev.meta.ai/docs/tool-search>

---

Tool calling
Ship agents that call your services mid-conversation. You define the functions, you run them, and the model uses the results to decide what to do next. That loop lets you build multi-turn agents that gather live information, take actions, and adapt based on outcomes.
This page covers developer-defined tools: functions you describe in tools and execute in your own code. The API also offers two built-in tools that run server-side: web_search (see search grounding) and tool_search, which loads your tools on demand (see Tool search below). You can combine built-in and developer-defined tools in a single request.
How it works
- You send a request withtools containing one or more tool definitions.
- The model evaluates the user message and decides whether to use a tool.
- If a tool is needed, the model returns atool_calls array on the assistant message. The array can hold multiple calls, each with a function name and arguments.
- You execute each call locally and return one result per call as atool message.
- The model incorporates those results into its next response.
The model does not execute developer-defined tools itself. Your app handles execution for every tool you define in tools. The built-in web_search tool used by search grounding is the exception: it runs server-side and returns results directly to the model.
When to use tool calling
Finding information
Give the model access beyond its training data:
- Real-time data: Weather, stock prices, sports scores, news headlines.
- Calculations: Arithmetic, financial projections, or domain-specific computations.
- Database access: Query your own data for pricing, inventory, or customer records.
- Web search: Search engines or knowledge bases for general information retrieval.
For web search, search grounding is a built-in alternative that requires no custom tool implementation.
Performing actions
Let the model trigger side effects on the user's behalf:
- Sending messages: Emails, notifications, chat messages.
- Triggering jobs: Background workflows, CI/CD pipelines, batch processing.
- Calling APIs: External services, payment processors, third-party integrations.
Defining tools
Define tools in tools using the function or custom type. Each function tool specifies a name, description, and JSON Schema for its parameters. A custom tool takes freeform text input instead of structured JSON parameters — use it when your tool accepts arbitrary text rather than a typed schema.
With the recommended Responses API, these fields sit at the top level of the tool object:
Chat Completions uses the same fields but nests them under a function key — see Tool calling with Chat Completions.
Write clear, specific descriptions for the tool and for each parameter. The model uses them to decide when and how to call the tool.
Custom tools
A custom tool is a client-defined, client-executed tool that takes freeform text input instead of structured JSON parameters. Use it when your tool accepts arbitrary text rather than a typed schema. Custom tools are Responses-API-only; sending {"type": "custom", ...} to Chat Completions returns HTTP 400.
A custom tool carries the same name, description, strict, and defer_loading fields as a function tool, but omits parameters:
Custom tools follow the same parallel_tool_calls and tool_choice behavior as function tools, and their names are exempt from the single-dot restriction described in Function name rules.
Function name rules
Function tool names must match ^[a-zA-Z0-9_.-]+$ (alphanumeric, underscores, hyphens, and dots) and contain at most one dot. Names with two or more dots return HTTP 400.
If your tooling uses multi-segment namespaced names, common in MCP and Agents SDK integrations, use a namespace tool instead of encoding dots in the function name. The namespace tool groups related functions under a shared prefix: the outer name must contain zero dots, while inner function name values may contain up to one dot. For a full example of defining and calling a namespace tool, see Defer tools and group them into namespaces.
Tool calling with the Responses API
Define tools in the flat format shown in Defining tools. When the model calls a tool, the response output array contains a function_call item with the name, arguments, call_id, and status. status is "in_progress" while streaming and "completed" on the final output_item.done event. Return the result in a follow-up request with previous_response_id and a function_call_output input item referencing call_id.
The example below calls the Responses API, executes the returned function call, and returns the result with previous_response_id.
Key differences from chat completion tool calling:
- Flat tool definitions:name, description, and parameters sit at the top level, not nested under function.
- function_call output items: instead of tool_calls on the assistant message, the Responses API returns function_call items in the output array.
- function_call_output input items: instead of appending a tool message, you send a function_call_output item with call_id and the result.
- previous_response_id for context: you don't rebuild message history. The server reconstructs the conversation from the prior response.
Tool calling with Chat Completions
If your application or agent harness is built on Chat Completions, tool calling is fully supported there too — use the pattern below. Chat Completions uses the nested tool definition format (function metadata under a function key, as shown in Defining tools). The model returns tool calls as a tool_calls array on the assistant message, and you return each result as a tool message.
Single-turn tool call
Send a request with tools. When the model needs a tool, it returns a tool_calls array on the assistant message.
Example response
When the model requests tool calls, finish_reason is "tool_calls" and message.content is typically null or empty. The array can contain multiple calls in one turn; execute each one and return a tool result per call as shown in multi-turn tool results.
Multi-turn tool results
After executing the tool, send the result back so the model can produce a final answer. This is the core pattern for agentic tool use.
The steps:
- Append the full assistant message (includingtool_calls) to the history.
- Append atool message with tool_call_id and the result as content.
- Send the updated history in the next request.
Strict tool schemas
Function tools accept an optional strict flag. Today it controls only schema validation: whether the server checks your parameters against the supported strict subset.
- strict defaults to false: when you omit strict or set it to false, the schema is accepted as-is. A schema that omits a root type is normalized rather than rejected (see the tip under Defining tools).
- Setstrict: true: the server validates your schema against the strict subset, for example additionalProperties: false and every property listed in required. A schema that violates the subset returns HTTP 400, but only when strict: true; the same schema with strict omitted is accepted. See Structured output → Strict mode for the full subset rules.
This strict default applies to both Responses and Chat Completions API function tools.
Tool search
Build agents with hundreds of tools without loading the whole library on every turn. Tool search keeps deferred definitions out of the prompt until the model needs them, so you cut input tokens and keep the cache prefix intact.
How tool search works
By default every tool in tools loads into context up front and you pay for those definitions each turn. Tool search defers that cost: you mark tools as deferred and the model loads only what it decides it needs.
Turn it on with two changes:
- Add{"type": "tool_search"} to your tools array.
- Mark each tool you want to defer withdefer_loading: true.
A deferred tool's name and description stay visible from the start; only its parameter schema is withheld until tool search loads it. When the model loads a tool, the API appends it at the end of the context, preserving the cache prefix from earlier turns and keeping cost and latency low.
There are two execution modes:
- Hosted: the API searches the deferred tools you declared and loads the matching subset in the same response. Use this when you know the full inventory at request time.
- Client-executed: the model issues a search request, your app performs the lookup, and you return the tools to load. Use this when availability depends on project or tenant state the API can't see.
Defer tools and group them into namespaces
You can defer standalone function tools, but grouping them into a namespace gives the model a cleaner surface to search and saves more tokens. For a namespace the model sees only the namespace name and description up front; the functions inside load through tool search.
Set defer_loading: true on the functions inside the namespace, not on the namespace object itself. A namespace can mix deferred and non-deferred functions: non-deferred functions are callable immediately, deferred ones load on demand.
Write clear, high-level namespace descriptions. The model uses them to decide which namespace to load. Keep each namespace focused, aim for fewer than 10 functions, and put richer detail in the deferred function descriptions that load only when needed.
Hosted tool search
Hosted tool search is the simplest option when you know the full set of tools up front. Declare your tools, add {"type": "tool_search"}, and let the API decide what to load.
If the model needs a deferred tool, output contains two items before the final function call:
- tool_search_call: records the search the model ran, including the paths it searched.
- tool_search_output: the loaded definitions, now callable.
In hosted mode execution is "server" and call_id is null. The API runs the search and load step for you; you handle the resulting function_call the same way you handle ordinary tool calling.
Client-executed tool search
Client-executed tool search hands the lookup to your app. Use it when available tools depend on state the API can't see at request time, such as which integrations a tenant has enabled.
Set execution: "client" on the tool_search tool and provide a description and parameters schema for the search arguments your app expects. The model emits a tool_search_call and stops; you run the search and return a tool_search_output with the tools to load.
On the first turn the model returns only the search request:
Return the tools to load in a tool_search_output that echoes the same call_id. On the next turn the loaded tool is callable like any other function. The tools array in your tool_search_output defines exactly what becomes available; anything you omit stays unavailable. Changing the loaded set on a later turn breaks the cache from that point forward, so keep it stable once loaded.
Tool search constraints
- Responses and Messages APIs only: tool search is not available on the Chat Completions API. On the Messages API, add{"type": "tool_search"} to tools and set defer_loading: true on the tools to defer; hosted searches come back as server_tool_use blocks.
- Onetool_search tool per request: declaring more than one returns HTTP 400.
- Hosted tool search needs at least one deferred tool: a{"type": "tool_search"} tool with no tool marked defer_loading: true returns HTTP 400.
- Deferred tools need atool_search tool: marking a tool defer_loading: true without adding tool_search returns HTTP 400.
- tool_search is a reserved name: you cannot also declare a function tool named tool_search.
- Not combinable with structured output: a request that uses tool search cannot also set ajson_schema response format (text.format); the combination returns HTTP 400. This applies to both hosted and client-executed modes.
- Needs reasoning: a request that uses tool search cannot setreasoning.effort to "none"; the combination returns HTTP 400.
Guidelines
- Handle parallel tool calls: The model may return multiple calls intool_calls in one turn, for example looking up three cities at once. Execute every call, then append one tool message per call, each with its own tool_call_id, before the next request. The multi-turn example above already loops over tool_calls to do this. To limit the model to one call per turn, set parallel_tool_calls: false (default true). This flag takes effect only when you provide function tools; with no function tools it is accepted but has no effect, matching OpenAI. It applies to both Chat Completions and the Responses API.
- max_tool_calls limits built-in tools only: max_tool_calls caps the model's built-in tool calls (such as web_search), counted across all built-in tools; the model ignores calls beyond the limit. It has a minimum of 1 and no enforced maximum. It does not limit client-side function-tool calls. To bound function-tool calls, set parallel_tool_calls: false or cap turns in your own loop.
- tool_choice must be "auto": Only "auto" (the default) is supported on both Chat Completions and the Responses API; "none", "required", and named function choices return HTTP 400 ("only "auto" is supported for tool_choice"). With "auto", the model decides whether to call a tool, so your app should handle both a tool call and a plain text response.
- Tool-call arguments stream: Withstream: true, the model streams arguments incrementally. On Chat Completions, accumulate tool_calls deltas across chunks by index; on the Responses API, consume response.function_call_arguments.delta events and finalize on response.function_call_arguments.done.
- Always include the full assistant message: When returning tool results, include the complete assistant message with itstool_calls array before the tool message. Omitting it returns HTTP 400.
- Matchtool_call_id / call_id to the originating call: On Chat Completions, each tool message must carry the tool_call_id of the call it answers. On the Responses API, when you construct input manually without previous_response_id, every function_call_output.call_id must match a function_call.call_id in the same request; a mismatch returns HTTP 400. With previous_response_id, the server resolves these from stored history.
- Keepcall_id within 1–64 characters: Every call_id on both function_call and function_call_output items must be 1 to 64 characters. An empty or overlength call_id returns HTTP 400.
- Tool name validation applies only to the most recent assistant turn: When you provide atools array, the server validates that tool_calls[].function.name matches a defined tool name. Historical assistant messages with tool calls that reference tools no longer in the current tools array do not cause validation errors, as long as those calls already have corresponding tool results in history.
- Usetools, not deprecated fields: functions and function_call are deprecated. Use tools and tool_choice.
- Use structured output for complex arguments: If you need strict control over tool argument formats, combine tool calling with structured output viaresponse_format.
- Defer large tool sets: When you have many tools, front-loading every definition wastes tokens. Mark tools withdefer_loading: true and add the tool_search tool so the model loads only what it needs on demand. See tool search.
Next steps
Now that you can call tools, keep your agent fast and reliable.
- Lock argument shapes with structured output for predictable parsing. With tool search, pair a loaded tool with structured output on a follow-up turn, once tool search is out of the loop.
- Check the full request and response schema in the Chat Completions API reference.
- Check the Responses API reference for the fulltool_search, tool_search_call, and tool_search_output schemas.
