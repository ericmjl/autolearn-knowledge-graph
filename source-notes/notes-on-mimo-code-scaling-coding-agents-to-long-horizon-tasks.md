---
type: "source-note"
title: "Notes on: MiMo Code: Scaling Coding Agents to Long-Horizon Tasks"
raw: "mimo-code-scaling-coding-agents-to-long-horizon-tasks"
url: "https://mimo.xiaomi.com/blog/mimo-code-long-horizon"
created_at: "2026-12-12T07:04:25Z"
updated_at: "2026-12-12T07:04:25Z"
---

# Notes on: MiMo Code: Scaling Coding Agents to Long-Horizon Tasks

- Source: [[mimo-code-scaling-coding-agents-to-long-horizon-tasks]]
- Link: <https://mimo.xiaomi.com/blog/mimo-code-long-horizon>

## What it says

The MiMo team describes MiMo Code, a terminal-based coding agent built on OpenCode, designed to keep decision quality and state continuity over dozens or hundreds of execution steps. Splitting the problem into computation, memory, and evolution, it combines parallel sampling and a serial completion verifier for single-turn reliability, an early-checkpoint extraction loop with layered files rather than a one-shot summary for multi-turn continuity, and weekly knowledge-merging and monthly process-solidifying passes for cross-session evolution. The team reports a double-blind A/B evaluation over 1,213 pairs in real developer projects, where MiMo Code's win rate rises above 65% once tasks pass 200 steps.

## Claims drawn from this source

- **Tool outputs fill the context window long before the model's instruction-following ability survives it.** Hundreds of rounds of tool outputs, code snippets, and error logs eventually fill any window, and even with a large window, instruction-following declines as input length grows, diluting useful constraints and intentions.
- **Extraction happens early, not at the window limit.** Checkpoints fire at roughly 20%, 45%, and 70% of the configured budget instead of near the upper limit, because model capability degrades under high context utilization and extraction itself needs room, so a final rebuild turns accumulated structured records into working context rather than rushed compression.
- **The main agent never maintains its own memory.** An independent writer subagent, triggered by the runtime, reads the conversation and writes a structured state file with 11 fields plus updates to project memory, because asking one model to both debug and log a structured history causes it to do both worse.
- **Memory is four layers, from refined and persistent to complete and slow.** Session memory (checkpoint.md), project memory (MEMORY.md), global memory, and history (raw SQLite trace) span the layers; a clean file-based project memory beats a vector database because memory that affects the agent must stay reviewable and editable by hand.
- **A rebuild keeps working context within roughly 65K tokens.** The runtime assembles task list, session checkpoint, verbatim slices of recent user messages, project memory, global memory, notes, a memory-path index, and a tail reminder into a new window, with an independent token limit per section and an overall ceiling near 65K tokens.
- **Max Mode parallel sampling buys 10 to 20% on SWE-Bench Pro at 4 to 5 times the token cost.** Five candidate solutions at temperature 1 are generated per turn, then the same model as a judge selects the most robust plan, and it is currently an experimental, manually enabled feature.
- **A serial completion verifier catches premature termination.** When the agent tries to finish, an independent model call reviews the full history including the actual tool outputs against a natural-language stopping condition; false blocking from environment issues is more common than false passing, and the probability of an infinite loop sits below 0.5%.
- **Cross-session evolution splits into weekly knowledge maintenance and monthly process solidification.** Dream runs every 7 days to merge and deduplicate memory and verify path validity; Distill runs every 30 days to extract recurring work patterns into reusable skills, CLI commands, custom agents, and SOP documents.
