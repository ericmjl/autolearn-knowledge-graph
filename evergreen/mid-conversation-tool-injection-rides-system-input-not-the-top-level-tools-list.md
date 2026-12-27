---
type: "evergreen"
title: "Mid-conversation tool injection rides system_input, not the top-level tools list"
created_at: "2026-12-27T03:09:11Z"
updated_at: "2026-12-27T03:09:11Z"
inputs: ["notes-on-gemini-mid-conversation-instructions-cache-intact-no-fee", "allowedtools-keeps-the-cache-activetools-breaks-it"]
provenance_urls: ["https://www.samcodeman.com/writing/gemini-mid-conversation-instructions-keep-prompt-cache", "https://ai-sdk.dev/providers/ai-sdk-providers/openai", "https://developers.openai.com/api/docs/guides/tools-tool-search", "https://dev.meta.ai/docs/tool-search", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["When does allowedTools' frozen-prefix cache advantage break down as tools are added mid-conversation?"]
---

# Mid-conversation tool injection rides system_input, not the top-level tools list

Agent synthesis

Mid-conversation tool injection keeps the cache intact when the new tools ride added_tools and removed_tools inside a system_input step, not inside a rewrite of the top-level tools list. Editing the top-level list breaks the cache by re-keying every token after the edit; a system_input step lands at the turn boundary, leaves every earlier token byte-identical, and keeps the earlier turns eligible for cached-token rates.

In [[notes-on-gemini-mid-conversation-instructions-cache-intact-no-fee|the Gemini source]], a system_input step sent directly before user_input carries the same authority as the top-level system_instruction, and when two instructions conflict the model favors the most recent one. The step is append-only and stays in effect for the rest of the session, so removed_tools are processed before added_tools when both appear in one step, letting a caller replace a tool definition in place. Only function tools can currently be updated this way; MCP server tools are not supported.

[[allowedtools-keeps-the-cache-activetools-breaks-it|The allowedTools evergreen]] shows the parallel in the Responses API: allowedTools sends the full frozen tool list and restricts which tools the model may call, while activeTools removes tools from the request and invalidates the cache. The Gemini mechanism adds the mid-conversation case that pattern cannot cover: a frozen top-level list plus a status-dependent tool set that grows or shrinks at the turn boundary. In [[notes-on-gemini-mid-conversation-instructions-cache-intact-no-fee|the Gemini source]], instructions placed in user messages keep the cache but do not carry the same weight and invite imitation; a system_input step stays a real instruction without disturbing the prefix.

The two never substitute for an authorization layer. In [[notes-on-gemini-mid-conversation-instructions-cache-intact-no-fee|the Gemini source]], system_input is a steering and orchestration control, not a security boundary: removing a tool from the model's list does not stop the call from running if the executor still accepts it, and untrusted external text must stay out of the step. Every function call needs backend authorization before it runs.

Keep the top-level tools list byte-identical across turns, inject tool changes via added_tools and removed_tools in a system_input step before user_input, and authorize every side-effecting call on the backend.

## Where it comes from

- [[notes-on-gemini-mid-conversation-instructions-cache-intact-no-fee|Gemini mid-conversation instructions: cache intact, no fee]]

## What this builds on

- [[allowedtools-keeps-the-cache-activetools-breaks-it|allowedTools keeps the cache, activeTools breaks it]]
