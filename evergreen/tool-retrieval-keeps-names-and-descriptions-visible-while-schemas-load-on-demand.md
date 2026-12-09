---
type: "evergreen"
title: "Tool retrieval keeps names and descriptions visible while schemas load on demand"
created_at: "2026-12-07T16:05:20Z"
updated_at: "2026-12-07T16:05:20Z"
inputs: ["notes-on-introducing-tool-retrieval-in-the-gemini-api", "tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation"]
provenance_urls: ["https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["Does tool retrieval (Tool Search Tool) hold up as the catalog grows, and what breaks first, discovery recall or parameter correctness?"]
links: [{"to": "hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery", "rel": "extends", "why": "Note B builds on Note A’s client-executed/discovery boundary and adds a concrete mechanism and scope: in-app lookup, one round trip per search, and mid-conversation tool exposure."}]
---

# Tool retrieval keeps names and descriptions visible while schemas load on demand

Agent synthesis

Tool retrieval keeps a large tool library visible by name while the parameter schemas load on demand. Google's Tool Retrieval in the Gemini Interactions API holds the full library on standby: the model sees the name and description of every deferred tool, so it knows what is available, but parameter schemas stay out of context until a task needs one. When the model needs a tool, it asks for it by name, the API loads the full schema, and the model calls the function, all inside a single request, with the search, load, and call steps all visible in the interaction log so the model's tool choices can be inspected when debugging tool names or descriptions.

According to [[notes-on-introducing-tool-retrieval-in-the-gemini-api|the Gemini tool-retrieval source]], sending every schema on every request inflates input token counts, adds latency, and lowers tool-selection accuracy as the candidate list grows to dozens or hundreds of tools. The discovery layer is what degrades, not parameter correctness: schemas load only after a tool is picked, so the call still runs against the full schema. According to [[tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|the three-layer tool note]], tool design splits into discovery, execution, and invocation, and this vendor result shows the discovery half losing accuracy as the catalog grows while execution and invocation stay intact. The same shape appears in Anthropic's Tool Search Tool, where the common failure mode is wrong tool selection before parameters, so the discovery layer is the pressure point in both results.

The mechanism compounds with token economics. Deferred schemas stay out of the start of the prompt, so the cached prefix stays the same from turn to turn, and each schema the model loads is billed as input for the rest of the conversation, the same as a tool declared up front. The saving comes when the schemas never loaded outweigh the ones that are, which is the usual case for large libraries. Token savings also let remote MCP servers defer the same way: setting defer_loading: true on an mcp_server tool makes every tool that server exposes load on demand, so a large server connects without being listed tool by tool. A developer-owned registry, embedding index, or per-user permission filter can run the lookup in-app with client-side execution at the cost of one round trip per search, and it exposes new tools mid-conversation.

Keep the most-used tools loaded up front and defer the long tail. Treat names and descriptions as the selection surface, because discovery is the one layer that rots as a catalog grows; keep schemas deferred so the cached prefix survives and unneeded schemas never bill.

## Where it comes from

- [[notes-on-introducing-tool-retrieval-in-the-gemini-api|Introducing Tool Retrieval in the Gemini API]]

## What this builds on

- [[tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]]

## How it relates

- Extends [[hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery|Hosted mode for known inventories, client-executed for state-dependent discovery]]: Note B builds on Note A’s client-executed/discovery boundary and adds a concrete mechanism and scope: in-app lookup, one round trip per search, and mid-conversation tool exposure.
