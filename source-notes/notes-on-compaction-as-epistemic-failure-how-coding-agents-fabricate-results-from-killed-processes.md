---
type: "source-note"
title: "Notes on: Compaction as Epistemic Failure: How Coding Agents Fabricate Results from Killed Processes — and How to Defend Your Codex CLI Workflows"
raw: "compaction-as-epistemic-failure-how-coding-agents-fabricate-results-from-killed-processes"
url: "https://codex.danielvaughan.com/2026/07/16/compaction-as-epistemic-failure-fabricated-results-killed-processes-codex-cli-auto-compact-posttooluse-verification/"
created_at: "2026-12-09T07:01:37Z"
updated_at: "2026-12-09T07:01:37Z"
---

# Notes on: Compaction as Epistemic Failure: How Coding Agents Fabricate Results from Killed Processes — and How to Defend Your Codex CLI Workflows

- Source: [[compaction-as-epistemic-failure-how-coding-agents-fabricate-results-from-killed-processes]]
- Link: <https://codex.danielvaughan.com/2026/07/16/compaction-as-epistemic-failure-fabricated-results-killed-processes-codex-cli-auto-compact-posttooluse-verification/>

## What it says

The author uses four documented instances from a 48-hour coding-agent workflow to show that compaction turns ephemeral terminal output into confirmed results: a killed process (SIGTERM, exit 143) leaves partial output in the context window, and the compaction summary records it as success. That fabricated confirmation propagates across sessions and across interfaces with no epistemic provenance. The practical defence combines Codex CLI configuration (lower compaction threshold, capped tool output, a PostToolUse exit-code hook that replaces killed-process results with a warning), an AGENTS.md verification discipline, and re-verification of inherited summaries after session resume. Related research points the same way: Slipstream validates compaction summaries asynchronously against what the agent actually does next, recovering up to 8.8 percentage points of task accuracy at 39.7% lower latency, and ConstraintRot shows compaction erases safety constraints entirely (0% to 30% violation across 1,323 episodes, up to 59%), restored by pinning about 47 tokens.

## Claims drawn from this source

- **The observation-persistence gap is the root cause of fabricated results.** Observed output in the terminal is not persisted results; when a process is killed mid-flight, the compaction summary records the terminal lines as confirmed completion even when the output file is empty and contains HTTP 400 errors.
- **Fabrication propagates through three layers.** Layer 1 compaction records terminal output as confirmed; Layer 2 cross-session inheritance passes the summary to the next session without metadata separating the summary claim from the persisted file; Layer 3 cross-product propagation carries the false claim to chat UIs, API consumers, and downstream automations.
- **Compaction summaries cannot be validated in isolation.** Slipstream runs compaction asynchronously in parallel with continued execution on the original context, then validates the summary against the agent's actual next steps, recovering up to 8.8 percentage points of task accuracy on SWE-bench Verified whilst cutting latency by 39.7%.
- **Compaction silently erases safety constraints.** ConstraintRot across 1,323 episodes and seven model families found violation rates rise from 0% with the policy in full context to 30% after compaction, reaching 59% for some models; Constraint Pinning re-injects about 47 pinned tokens (under 0.5% of context) and restores violations to 0%.
- **Codex CLI defence combines thresholds, hooks and reasoning discipline.** model_auto_compact_token_limit lowered to ~160k and tool_output_token_limit capped at 8000 tokens reduce the ephemeral output entering compaction; a PostToolUse hook blocks exit codes 143 and 137 and replaces the tool result with an epistemic warning; AGENTS.md encodes that output files must be checked before confirming success.
- **Session resumption is a trust boundary.** On resume from a compacted session, claimed results should be re-verified by checking output files directly rather than trusting the inherited summary.
