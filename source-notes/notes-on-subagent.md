---
type: "source-note"
title: "Notes on: Subagent"
raw: "subagent"
url: "https://gptme.org/docs/tools/subagent.html"
created_at: "2026-12-15T05:05:46Z"
updated_at: "2026-12-15T05:05:46Z"
---

# Notes on: Subagent

- Source: [[subagent]]
- Link: <https://gptme.org/docs/tools/subagent.html>

## What it says

The gptme Subagent doc describes how a parent agent spawns, monitors, and audits child agents. Children start with fresh context rather than inheriting the parent's conversation, and the parent receives a truncated result while the full child conversation log lives at the child's logdir path. The parent can read that log with subagent_read_log(), check live status with subagent_status(), wait explicitly with subagent_wait(), and list owner-scoped snapshots with subagent_snapshots().

## Claims drawn from this source

- **Subagents never inherit the parent's conversation history.** Subagents do NOT inherit the parent's conversation history - they always start with a fresh context. What they inherit (in context_mode=full) is only workspace files listed in gptme.toml [prompt], dynamic context_cmd output, and user-level config files from ~/.config/gptme.
- **The parent sees a truncated result, not the child's full work.** subagent_wait() truncates result text to max_result_chars (default 2000) to keep the parent's context clean; long outputs require subagent_read_log() to read the full output.
- **The full child transcript is retrievable at the logdir path.** The full conversation log is available at the logdir path, and subagent_read_log(agent_id, max_messages=50, include_system=False, message_filter=None) reads it with a formatted log output.
- **The parent can poll status and take explicit snapshots.** subagent_list() returns each subagent's status (running/success/failure/clarification_needed), model, execution_mode, elapsed_s, and prompt_preview; subagent_snapshots() is owner-scoped to the parent_logdir and never drains completion or progress queues.
- **The doc separates completion states into nine statuses.** The ReturnType status field is a Literal of running, success, failure, clarification_needed, timeout, budget_exceeded, cancelled, blocked_external, and cleanup_required, so the parent can tell a finished child apart from one still running, blocked, or cancelled.
- **Continuation and registry state persist across restarts.** subagent_continue() reuses a finished non-isolated child so it keeps its full conversation/session context, and registry metadata is persisted in the child's logdir so status/wait/continue still work after a gptme restart.
- **Isolation depth is a tunable knob.** context_window=0 gives the strongest isolation (only agent identity and tool descriptions, no workspace files), context_window=N limits inherited context to at most N messages in thread mode, and context_turns forwards the last N turns of the parent conversation.
- **Secrets are redacted before a subagent inherits context.** redact_secrets=True (default) redacts API keys, tokens, and passwords from workspace context; redact_secrets=False disables it when legitimate config values are incorrectly redacted.
