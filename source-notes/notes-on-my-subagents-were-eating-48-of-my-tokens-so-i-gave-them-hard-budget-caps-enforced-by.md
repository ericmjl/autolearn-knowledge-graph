---
type: "source-note"
title: "Notes on: My Subagents Were Eating 48% of My Tokens. So I Gave Them Hard Budget Caps — Enforced by Hooks, Not Dashboards"
raw: "my-subagents-were-eating-48-of-my-tokens-so-i-gave-them-hard-budget-caps-enforced-by"
url: "https://dev.to/haoli/my-subagents-were-eating-48-of-my-tokens-so-i-gave-them-hard-budget-caps-enforced-by-hooks-not-9e0"
created_at: "2026-12-09T01:03:14Z"
updated_at: "2026-12-09T01:03:14Z"
---

# Notes on: My Subagents Were Eating 48% of My Tokens. So I Gave Them Hard Budget Caps — Enforced by Hooks, Not Dashboards

- Source: [[my-subagents-were-eating-48-of-my-tokens-so-i-gave-them-hard-budget-caps-enforced-by]]
- Link: <https://dev.to/haoli/my-subagents-were-eating-48-of-my-tokens-so-i-gave-them-hard-budget-caps-enforced-by-hooks-not-9e0>

## What it says

The author reports a month of Claude Code usage in which subagents quietly consumed 48.1% of all tokens across 455 sessions and 2,631 subagent runs, with a median first request of 47,117 tokens, and builds subagent-budget to cap that spend: per-agent-type token and dollar budgets enforced by Claude Code hooks at subagent launch, so an over-budget subagent is refused before it runs. The tool adds a cross-session ledger, built-in price tables for dollar caps, glob-based budget rules matched to agent description and type, and compatibility with resume-budget-guard so a resumed session cannot silently reset a cap. The author is honest about the limits: backfill from transcripts is estimated, dollar figures are price-table estimates, enforcement only sees subagents launched through the Task tool, and the ledger is per-machine.

## Claims drawn from this source

- **Subagents consumed 48.1% of all tokens in one month of Claude Code usage.** A developer logged 455 sessions and 2,631 subagent runs; subagents took 48.1% of all tokens, and the median subagent's first request alone was 47,117 tokens. Nobody approved that spend.
- **Budget caps must be enforced at subagent launch, not displayed after the fact.** Subagent-budget enforces per-agent-type token and dollar budgets with a hook, so an over-budget subagent is refused at launch with the reason shown to the agent. A dashboard that cannot stop a launch is a suggestion.
- **Prompt-level instructions do not survive an agent mid-task, but a hook below the prompt layer does.** One PreToolUse block in the settings file matches the Task tool; under budget the hook prints the remaining headroom, and over budget it exits with Claude Code's blocking-hook signal (exit code 2), and Claude sees exactly why.
- **A display is not a cap.** subagent-ledger is honest about being a display: it shows token counts, clears at session end, and cannot stop anything. Subagent-budget adds tokens plus dollars, a cross-session ledger under ~/.config/subagent-budget/ledger.jsonl, and hard-blocking hooks, so a budget that resets every session stops being a budget.
- **Budget rules are globs matched against the agent description and type, first match wins.** Explore* can get a tight shared pool while everything else falls back to the default; either dimension can be left unlimited.
- **A resumed session must not silently reset subagent caps.** The ledger formats are compatible with resume-budget-guard (ts, kind, cost_usd records); import-rbg folds resume spend into the same caps, idempotently.
- **Backfill is estimated and enforcement only sees what it can block.** A parent transcript does not contain a subagent's own token usage, so sync records one estimated entry per Task call (default 47,117, the measured median); dollars are price-table estimates; the pre-launch hook reads Claude Code's hook stdin, so subagents spawned outside the Task tool need a manual record; and enforcement is per-machine.
