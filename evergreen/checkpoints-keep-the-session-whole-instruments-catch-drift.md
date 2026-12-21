---
type: "evergreen"
title: "Checkpoints keep the session whole, instruments catch drift"
created_at: "2026-12-21T04:10:38Z"
updated_at: "2026-12-21T04:10:38Z"
inputs: ["notes-on-the-compaction-problem", "three-surface-instruments-detect-compaction-induced-agent-drift", "typed-invariants-turn-compaction-boundaries-into-testable-checkpoints"]
provenance_urls: ["https://token-optimizer.dev/concepts/compaction-model/", "https://github.com/agent-morrow/compression-monitor", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://www.truefoundry.com/blog/trueforge-context-compaction-explained", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://pydantic.dev/docs/ai/capabilities/compaction/"]
refutation_status: "untested"
answers_questions: ["When context bloat forces a fold boundary, how does the fold boundary interact with compaction-induced drift detection?"]
---

# Checkpoints keep the session whole, instruments catch drift

Agent synthesis

Checkpoint restore and surface drift detection cover opposite sides of the fold boundary: the checkpoint layer preserves what continuity the summary would drop, while the instrument layer decides whether the boundary was clean.

According to [[notes-on-the-compaction-problem|the compaction source]], auto-compact keeps the gist and drops the detail (decisions, error-and-fix sequences, agent state, reasoning behind the code in view), and there is no fixed per-compaction loss rate. Smart Compaction acts on both sides of the boundary: a progressive checkpoint of session state, active task, key decisions, recent errors, agent state, and open work fires at multiple fill thresholds instead of at emergency time, the summary is injected with mode-aware PRESERVE and DROP guidance (debug sessions keep error signals and stack traces; code sessions keep edited files and their tests), and the checkpoint is restored after the boundary along with a reminder of large tool outputs already processed. Compression and continuity are not separate features: a compressor can save 500 tokens on a git status while the next compaction wipes the decision that made the call worth running.

Ghost lexicon, behavioral footprint, and semantic embedding distance read what the agent emits after the boundary, per [[three-surface-instruments-detect-compaction-induced-agent-drift|the three-surface-instruments note]], and turn the 41.9% operator-correction spike against a 17.7% baseline into a scored signal, but they measure surface drift, not lost detail. In [[typed-invariants-turn-compaction-boundaries-into-testable-checkpoints|the typed-invariants note]], typed invariants (active objective, open operations, artifact digests, next allowed transition) let the application verify the boundary instead of trusting prose. The two layers are complementary: the checkpoint guarantees continuity is restored, and the instruments and invariants decide whether the boundary was safe.

Shadow recovery telemetry fills the gap between them: restore delivery, tool errors, unchanged re-reads, repeated failed calls, and loop events recorded in matched windows around each boundary, with normal test/edit cycles excluded from failure flags and missing telemetry left unknown. That reading is supporting evidence that the fold was clean, not proof. Pair the three instruments with the progressive checkpoint and the typed invariant check, and the fold boundary becomes a process with a recovery layer on the inside and a detection layer on the outside (see: [[typed-invariants-turn-compaction-boundaries-into-testable-checkpoints|typed invariants turn compaction boundaries into testable checkpoints]]).

Before forcing a fold, checkpoint early, require restoration confirmation, and re-run the instruments and invariants on the post-boundary session rather than trusting the transcript.

## Where it comes from

- [[notes-on-the-compaction-problem|The compaction problem]]

## What this builds on

- [[three-surface-instruments-detect-compaction-induced-agent-drift|Three surface instruments detect compaction-induced agent drift]]
- [[typed-invariants-turn-compaction-boundaries-into-testable-checkpoints|Typed invariants turn compaction boundaries into testable checkpoints]]
