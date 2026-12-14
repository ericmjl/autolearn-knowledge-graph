---
type: "source-note"
title: "Notes on: Context Compaction Showdown: How Codex CLI, Claude Code, and 5 Other Agents Handle Full Context Windows"
raw: "context-compaction-showdown-how-codex-cli-claude-code-and-5-other-agents-handle-full"
url: "https://codex.danielvaughan.com/2026/04/10/context-compaction-showdown-coding-agents/"
created_at: "2026-12-14T06:04:25Z"
updated_at: "2026-12-14T06:04:25Z"
---

# Notes on: Context Compaction Showdown: How Codex CLI, Claude Code, and 5 Other Agents Handle Full Context Windows

- Source: [[context-compaction-showdown-how-codex-cli-claude-code-and-5-other-agents-handle-full]]
- Link: <https://codex.danielvaughan.com/2026/04/10/context-compaction-showdown-coding-agents/>

## What it says

The article dissects the compaction strategies of seven coding agents: Codex CLI, Claude Code, Gemini CLI, OpenCode, Roo Code, Pi, and OpenHands. Two architectural patterns dominate. Six agents use the Extract pattern, summarising and replacing older turns, which discards original history and compounds information loss across rounds. OpenHands uses an Event Store pattern: an append-only event log, suppression markers instead of deletion, and computed message views that keep compaction reversible. Trigger thresholds differ sharply, from Gemini CLI at 50% of the window to OpenCode at 96-99%, with Claude Code adding five mechanisms including microcompact and thrashing detection, and OpenCode protecting the last 40,000 tokens of tool output before compaction. The hidden cost is KV cache invalidation: a compaction on a 125,000-token context costs about $0.40, roughly 21 cached turns, since the summary is a new prefix that shares nothing with the previous one. A structured pre-compaction checklist raised summary length from 1,643 to 2,455 tokens (49%) for a negligible cost.

## Claims drawn from this source

- **Two architectural patterns dominate compaction.** Six of seven agents (Codex CLI, Claude Code, Gemini CLI, OpenCode, Roo Code, Pi) use the Extract pattern, summarising and replacing older messages with an LLM summary. OpenHands uses the Event Store pattern, an append-only log with suppression markers and computed views that keeps compaction reversible and auditable.
- **Trigger thresholds vary enormously and trade stability against utilisation.** Gemini CLI fires at 50% of the window to trade context utilisation for stability, while OpenCode fires at 96-99% and squeezes every token. Earlier thresholds mean more frequent but smaller information losses; later thresholds mean fewer but more catastrophic compactions.
- **Codex CLI runs two separate compaction paths.** Non-Codex models use a local LLM summarisation with a _summary prefix, while Codex models call the remote /v1/responses/compact endpoint and receive an AES-encrypted blob the server decrypts on the next turn. Reverse-engineering showed the encrypted path uses prompts closely matching the known open-source ones.
- **Claude Code stacks five compaction mechanisms.** Microcompact (inline cleanup without LLM), tool output clearing, full LLM summarisation, cross-session cache reuse, and Compact Instructions that let users guide what the summariser preserves. It also detects thrashing and stops auto-compacting after a few attempts.
- **Gemini CLI summarises then verifies.** A first LLM call summarises the history and a second call self-critiques the summary for completeness. Gemini preserves 30% of the conversation tail verbatim alongside the summary and hardcodes prompt-injection resistance into the compaction prompts.
- **OpenCode protects the recent tool-output tail.** Before full summarisation, OpenCode prunes content older than a protected last 40,000 tokens of tool output, with a minimum prunable threshold of 20,000 tokens, and treats compaction as a last resort.
- **Roo Code tags instead of deletes.** Summarised segments are tagged with a condenseParent UUID rather than discarded, and tree-sitter extracts function signatures from referenced files to keep structural awareness after compaction.
- **Pi tracks file operations across compactions.** Pi uses separate prompt templates for initial and subsequent compactions and accumulates an XML record of which files were modified and how, context that pure summarisation would lose.
- **Compaction destroys KV cache and costs turns.** A compaction on a 125,000-token context costs $0.40, about 21 follow-up turns at cached rates, because the summary is a new prefix that shares nothing with the previous one. Anthropic cache reads cost roughly 92% less than cold reads, $0.019 versus $0.23 for 60,000 tokens.
- **A structured pre-compaction checklist improves summaries at negligible cost.** Injecting a seven-category checklist (file paths, architectural decisions, error states, function signatures, test results, environment variables, pending tasks) before compaction raised summary length from 1,643 to 2,455 tokens, 49% more, at an additional cost of $0.013.
- **Long-horizon work should prefer fresh subagents and track compaction counts.** Spawn fresh agents for tasks exceeding roughly 30 minutes of active conversation, monitor compaction events (Claude Code /context is the exception), treat three or more compactions as a signal to restructure, and factor KV cache costs into workflow decisions.
