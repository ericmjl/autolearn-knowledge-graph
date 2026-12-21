---
type: "source-note"
title: "Notes on: The compaction problem"
raw: "the-compaction-problem"
url: "https://token-optimizer.dev/concepts/compaction-model/"
created_at: "2026-12-21T04:02:19Z"
updated_at: "2026-12-21T04:02:19Z"
---

# Notes on: The compaction problem

- Source: [[the-compaction-problem]]
- Link: <https://token-optimizer.dev/concepts/compaction-model/>

## What it says

The compaction problem article explains that auto-compact replaces the conversation with a summary that keeps the gist and drops the detail, with no fixed per-compaction loss rate, and that recovery depends on which details were kept and restored: decisions, error-and-fix sequences, agent state, and the reasoning behind the code in view. It argues that compression and continuity are not separate features: a compressor that saves tokens but loses the decision that justified spending them is only half a solution. It describes Smart Compaction as acting on both sides of the boundary (checkpoint before, mode-aware PRESERVE/DROP at compaction, restore after) and shadow-only recovery telemetry (restore delivery, tool errors, unchanged re-reads, repeated failed calls and loop events).

## Claims drawn from this source

- **Auto-compact loses detail without a fixed per-compaction loss rate.** The summary keeps the gist and drops the detail; details at risk include decisions, error-and-fix sequences, agent state, and the reasoning behind the code you are looking at.
- **Compression and continuity are one feature, not two.** Saving 500 tokens on a git status while the next auto-compact wipes the decision that made the command worth running means the session saved tokens and lost the thing that made them worth spending.
- **Recovery telemetry is shadow-only until thresholds are calibrated.** Token Optimizer records restore delivery, tool errors, unchanged re-reads, repeated failed calls and loop events in matched windows around each boundary; normal test/edit cycles are excluded from failure flags, and missing telemetry stays unknown.
- **Checkpoints fire progressively at fill thresholds, not at emergency time.** Smart Compaction captures a checkpoint of session state, the active task, key decisions, recent errors, agent state, and open work, with progressive checkpoints at multiple fill thresholds so the checkpoint is rich, not last-second.
- **Mode-aware PRESERVE and DROP guidance keeps what matters for the task.** Debug sessions keep error signals and stack traces; code sessions keep edited files and their tests.
- **Compaction re-sends structural overhead and restore plus re-sent overhead are separate costs.** Each compaction re-sends the system prompt, tool definitions, skills, and configs again, and neither recovery nor re-sent overhead follows from compaction count alone.
- **Cold-resume-lean reopens a deep session lean instead of grinding or paying full price.** Once a session is deep into degradation bands, reopening it lean reconstructs a compact context from the checkpoint for almost nothing.
