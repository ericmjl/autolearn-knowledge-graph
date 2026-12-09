---
type: "evergreen"
title: "Stability of the loaded tool set preserves the prompt cache prefix"
created_at: "2026-12-08T04:08:21Z"
updated_at: "2026-12-08T04:08:21Z"
inputs: ["notes-on-tool-calling", "tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand"]
provenance_urls: ["https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does deferring tool schemas interact with prompt caching and per-schema billing over long conversations, and what is the measured token saving or accuracy cost?"]
links: [{"to": "hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery", "rel": "extends", "why": "Note B builds on Note A’s hosted/client and cache-stability points and adds a new framing/scope: deferred schemas as a caching policy, plus the billing side and the full discipline."}]
---

# Stability of the loaded tool set preserves the prompt cache prefix

Agent synthesis

Stability of the loaded tool set is what keeps the prompt cache prefix intact. Meta's tool search keeps each deferred tool's name and description visible from the start and withholds the parameter schema until the model loads the tool, appending it at the end of context so the earlier turns stay cacheable.

According to [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|the sampled tool-retrieval evergreen]], the billing side of the same saving is that a schema the model loads is billed as input for the rest of the conversation, the same way a tool declared up front is; the saving comes from the schemas that never load. Three concrete rules sharpen that saving in [[notes-on-tool-calling|the new source]]: namespaces shrink the surface the model searches, with the model seeing only the namespace name and description up front and the detail in the deferred function descriptions; hosted mode loads the matching subset in the same response while client-executed mode hands the lookup to the app, which defines exactly what becomes available; and changing the loaded set on a later turn breaks the cache from that point forward, so the loading event is the one moment the prefix can grow safely.

Neither input states the full discipline: deferred schemas are a caching policy, not only a token saving. Load once, hold the set still, and keep namespaces small. A catalog with hundreds of tools should use hosted mode when the full inventory is known, keep namespaces under ten functions, and leave the loaded set identical across every later turn.

## Where it comes from

- [[notes-on-tool-calling|Tool calling]]

## What this builds on

- [[tool-retrieval-keeps-names-and-descriptions-visible-while-schemas-load-on-demand|Tool retrieval keeps names and descriptions visible while schemas load on demand]]

## How it relates

- Extends [[hosted-mode-for-known-inventories-client-executed-for-state-dependent-discovery|Hosted mode for known inventories, client-executed for state-dependent discovery]]: Note B builds on Note A’s hosted/client and cache-stability points and adds a new framing/scope: deferred schemas as a caching policy, plus the billing side and the full discipline.
