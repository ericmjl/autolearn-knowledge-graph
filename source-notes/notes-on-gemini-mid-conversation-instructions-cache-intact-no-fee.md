---
type: "source-note"
title: "Notes on: Gemini mid-conversation instructions: cache intact, no fee"
raw: "gemini-mid-conversation-instructions-cache-intact-no-fee"
url: "https://www.samcodeman.com/writing/gemini-mid-conversation-instructions-keep-prompt-cache"
created_at: "2026-12-27T03:02:56Z"
updated_at: "2026-12-27T03:02:56Z"
---

# Notes on: Gemini mid-conversation instructions: cache intact, no fee

- Source: [[gemini-mid-conversation-instructions-cache-intact-no-fee]]
- Link: <https://www.samcodeman.com/writing/gemini-mid-conversation-instructions-keep-prompt-cache>

## What it says

A 2026-12-08 post from Samir Sengupta on Gemini mid-conversation instructions: a system_input step in the Gemini API Interactions API lets developers change instructions or tools at any turn while keeping the prompt cache valid, billed at standard input rates with no separate fee, and explicitly as an orchestration control rather than a security boundary. The post details the mechanics (previous_interaction_id, one system_input per turn before user_input, append-only history, audit trail via interactions.get), the added_tools/removed_tools tool-change path, precedence against user messages, and the five use cases Google lists. It also notes the feature is a steering control: untrusted content should stay out of system_input and backends must still authorize every function call.

## Claims drawn from this source

- **system_input keeps the cache intact at turn boundaries.** A system_input step sent before user_input carries new instruction text, tool additions or removals, and leaves every earlier token identical, so earlier turns stay eligible for cached-token rates.
- **system_input carries the same authority as the top-level system_instruction.** Google frames system_input as orchestration; when instructions conflict, the model favors the most recent one.
- **Tool changes must go through added_tools and removed_tools.** Top-level tools-list edits still break the prompt cache; only function tools can currently be updated this way, and MCP server tools are not supported.
- **removed_tools are processed before added_tools in one step.** When one system_input includes both fields, the API processes removed_tools before added_tools, letting a caller replace a tool definition in place.
- **No separate fee; tokens billed at standard input rates.** system_input steps are billed at the standard input token rate for the model; the post does not give the cached-token discount.
- **Fork of precedence: user messages do not carry instruction weight.** The post describes the alternative of putting new rules in user messages, which keeps the cache but does not carry the same weight and lets users try to imitate them.
- **system_input is an orchestration control, not an authorization layer.** Google says the application should still authorize every function call on the backend before executing it and keep untrusted external or end-user content out of system_input; removing a tool from the list does not stop the call from running.
- **One system_input per turn, directly before user_input.** The post says you can send one system_input step per turn, directly before user_input.
