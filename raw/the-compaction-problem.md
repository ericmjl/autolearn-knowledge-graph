---
type: "raw-source"
title: "The compaction problem"
url: "https://token-optimizer.dev/concepts/compaction-model/"
url_aliases: []
url_sha256: "813fe841f6e3a29d"
fetched_at: "2026-12-21T04:01:53Z"
fetch_status: "ok"
added: "2026-12-21T04:01:53Z"
---

# The compaction problem

- What this is: Web page from Token Optimizer, dated 2026-12-17.
- Topics it supports: [[Loop engineering]], [[Agent security]]
- Why you kept it: When context bloat forces a fold boundary, how does the fold boundary interact with compaction-induced drift detection?
- Link: <https://token-optimizer.dev/concepts/compaction-model/>

---

The compaction problem
When auto-compact fires, the agent replaces your conversation with a summary to free space. That summary keeps the gist and drops the detail. There is no fixed per-compaction loss rate in the quality score. Recovery depends on which details were kept and restored. Details at risk include decisions, error-and-fix sequences, agent state, the reasoning behind the code you are looking at.
Compaction can be a large source of lost detail in long sessions, and it is why compression that does not survive compaction is only half a solution.
Observe recovery after the boundary
Section titled “Observe recovery after the boundary”
Compaction count alone does not establish lost work. Token Optimizer records restore delivery, tool errors, unchanged re-reads, repeated failed calls and loop events in matched windows around each boundary. Normal test/edit cycles are excluded from failure flags.
This release keeps those evaluations shadow-only and shows observing on every surface while thresholds are calibrated. Missing telemetry stays unknown.
Each compaction also re-sends your structural overhead again: the system prompt, tool definitions, skills, and configs all re-enter the fresh context. Recovery and re-sent overhead are separate costs; neither follows from compaction count alone.
Why runtime compression alone does not save you
Section titled “Why runtime compression alone does not save you”
Suppose a command-output compressor saved you 500 tokens on a git status. If the next auto-compact wipes out the decision that made you run git status, you saved 500 tokens and lost the thing that made them worth spending. Compression and continuity are not separate features that happen to ship together. Compression only pays off if the session survives long enough to use what it saved.
What survives a compaction, and how
Section titled “What survives a compaction, and how”
Smart Compaction closes the loop by acting on both sides of the compaction boundary, where the prompt cache is safe to touch because nothing already in your context is being edited.
- Before compaction: it captures a checkpoint of session state, the active task, key decisions, recent errors, agent state, and open work. Progressive checkpoints fire at multiple fill thresholds rather than waiting for an emergency, so the checkpoint is rich, not last-second.
- At compaction: it injects mode-aware PRESERVE and DROP guidance so the summary keeps what matters for what you are actually doing. Debug sessions keep error signals and stack traces; code sessions keep edited files and their tests.
- After compaction: it restores the checkpoint and reminds the model which large tool outputs it already processed, so it does not re-read them from scratch.
The result is that a session picks up where it left off, even after a compaction, a crash, or a /clear.
The cheaper alternative to grinding
Section titled “The cheaper alternative to grinding”
Once a session is deep into the degradation bands, you have a third option besides grinding on or paying full price to resume the whole transcript: let the old session go and reopen it lean. Cold-resume-lean reconstructs a compact context from the checkpoint for almost nothing. See Session continuity and cold resume.
Next steps
Section titled “Next steps”
- Smart compaction: the checkpoint and restore mechanics in detail.
- Quality scoring: how to see a compaction coming.
- Prompt cache economics: the other cost of pausing and resuming.
