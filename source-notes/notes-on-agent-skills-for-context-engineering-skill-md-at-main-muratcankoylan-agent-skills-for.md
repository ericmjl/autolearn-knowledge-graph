---
type: "source-note"
title: "Notes on: Agent-Skills-for-Context-Engineering/SKILL.md at main · muratcankoylan/Agent-Skills-for-Context-Engineering"
raw: "agent-skills-for-context-engineering-skill-md-at-main-muratcankoylan-agent-skills-for"
url: "https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/SKILL.md"
created_at: "2026-12-16T18:02:12Z"
updated_at: "2026-12-16T18:02:12Z"
---

# Notes on: Agent-Skills-for-Context-Engineering/SKILL.md at main · muratcankoylan/Agent-Skills-for-Context-Engineering

- Source: [[agent-skills-for-context-engineering-skill-md-at-main-muratcankoylan-agent-skills-for]]
- Link: <https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/SKILL.md>

## What it says

The source is a context-engineering skill collection for production agents. Its Compaction Control Profiling section says whether a model should control its own compaction is measured per model, not assumed: run harness-driven and model-driven compaction on one harness across a ladder of hard context budgets, log a behavior profile, and calibrate the timing instruction in both directions. It also lays out compression, context degradation, and self-managed context primitives.

## Claims drawn from this source

- **Compaction control must be measured per model and per pressure regime, not assumed.** Run harness-driven and model-driven compaction on one harness across a ladder of hard context budgets. Assign control per model and pressure regime, expose compaction as a reversible collapse with archived originals, and re-qualify when the model or the prompt changes.
- **A behavior profile is the measurement instrument for compaction control.** Log interface uptake, compression factor per call, reopen rate of archived content, context fill at first compaction, and response to pressure warnings.
- **The same timing instruction can restrain one model and coincide with another not compacting at all.** Calibrate the timing instruction in both directions, because the same instruction that restrains an early-compacting model can coincide with another model not compacting at all.
- **The optimization target for compression is tokens per task, not tokens per request.** Structured summarization with explicit sections for files, decisions, and next steps preserves more useful information than aggressive compression. Artifact trail integrity remains the weakest dimension across all compression methods.
- **Self-managed context exposes the editable region as a file the model rewrites with code tools and re-parses each turn.** The harness keeps the invariants (pinned system and task prefix, role folding, edit gate, receipts, deterministic budget readouts, rollback on overflow). Edit cost scales with the text after the edit under prefix caching, so edits are batched and placed with the tail in mind.
- **Context degrades predictably as it grows.** Language models show lost-in-the-middle attention, U-shaped curves that favor beginning and end, context poisoning as errors compound, and context distraction when irrelevant information overwhelms relevant content.
