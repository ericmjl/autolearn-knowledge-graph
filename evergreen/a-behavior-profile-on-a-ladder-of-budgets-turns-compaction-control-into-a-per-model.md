---
type: "evergreen"
title: "A behavior profile on a ladder of budgets turns compaction control into a per-model measurement"
created_at: "2026-12-16T18:11:01Z"
updated_at: "2026-12-16T18:11:01Z"
inputs: ["notes-on-agent-skills-for-context-engineering-skill-md-at-main-muratcankoylan-agent-skills-for", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger"]
provenance_urls: ["https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/SKILL.md", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do you measure the compaction timing and compression factor per model in practice across different budgets, and does the 85% instruction transfer?"]
---

# A behavior profile on a ladder of budgets turns compaction control into a per-model measurement

Agent synthesis

Whether a model should compact its own context is a measured decision, not a fixed harness default. According to [[notes-on-agent-skills-for-context-engineering-skill-md-at-main-muratcankoylan-agent-skills-for|the behavior-profile source]], the check runs per model and per pressure regime: harness-driven and model-driven arms run on one harness across a ladder of hard context budgets, and a behavior profile is logged for each arm.

The profile has five numbers. Interface uptake says whether the model reached for the collapse at all. Compression factor per call says how much text the summary kept. Reopen rate of archived content says how often the agent reached back. Context fill at first compaction and response to pressure warnings say when the model started, and how it reacted to the warning. [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|The per-model compaction measurement note]] already reads tau and compression per model; the behavior profile is the instrument that produces those numbers, and it exists because the same timing instruction restrains one model while a different model ignores it entirely.

Calibration runs in both directions, not once. An 85 percent-style instruction can keep an early-compacting model in check while leaving another model untouched, so the trigger is tuned per model and per pressure regime, on a ladder of budgets, rather than copied from a default. Compaction is a reversible collapse, not a deletion: the editable region is a file the model rewrites with code tools, the harness keeps the invariants (a pinned system and task prefix, role folding, an edit gate, receipts, deterministic budget readouts, rollback on overflow), edits are batched and placed with the tail in mind because edit cost scales with the text after the edit under prefix caching, and control is re-qualified when the model or the prompt changes. [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|The per-model compaction measurement note]] treats the 85 percent instruction as a starting point; the profile turns it into a re-qualified control, and the tokens-per-task target, not the tokens-per-request target, decides whether the compression pays.

Run both arms on the same harness, log the five metrics across the budget ladder, calibrate the instruction in both directions, and re-qualify on every model or prompt change.

## Where it comes from

- [[notes-on-agent-skills-for-context-engineering-skill-md-at-main-muratcankoylan-agent-skills-for|Agent-Skills-for-Context-Engineering/SKILL.md at main · muratcankoylan/Agent-Skills-for-Context-Engineering]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]
