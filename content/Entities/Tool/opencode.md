---
title: "OpenCode"
---

OpenCode is a human-designed agent harness evaluated on Terminal-Bench-2 and general-task benchmarks, where it leads mean score at 66.3.

**Type:** Tool  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/compaction-summaries-recycle-instructions-into-trusted-state|Compaction summaries recycle instructions into trusted state]] — "Claude Code, Codex, and OpenCode send their own summaries the same way."
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "AHE beats human-designed harnesses (OpenCode, Terminus-2, Codex) on Terminal-Bench-2 except in the Hard tier"
- [[Source Notes/notes-on-compaction-laundering-provenance-destruction-in-context-compacting-coding-agents|Notes on: Compaction Laundering: Provenance Destruction in Context-Compacting Coding Agents]] — "five flattening harnesses (pi, opencode, Cline, Aider, OpenHands)"
- [[Source Notes/notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Notes on: Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows]] — "OpenCode exceeds Codex by 13.5 points in full-credit attainment with GLM-5.3."
- [[Evergreen Notes/re-measure-per-model-harness-fit-when-models-or-the-task-mix-change|Re-measure per-model harness fit when models or the task mix change]] — "OpenCode leads mean score at 66.3"

## Relations

- contrasts with [[Entities/Tool/openclaw|OpenClaw]] — "The delivery objective moves the ranking: OpenCode leads mean score at 66.3, while OpenClaw leads full-credit attainment at 27.1 and the lowest API cost at $0.153 per task." ([[Evergreen Notes/re-measure-per-model-harness-fit-when-models-or-the-task-mix-change|Re-measure per-model harness fit when models or the task mix change]])
- improves on [[Entities/Tool/codex|Codex]] — "OpenCode exceeds Codex by 13.5 points in full-credit attainment with GLM-5.3." ([[Source Notes/notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Notes on: Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows]])
- measured by [[Entities/Metric/mean-score|mean score]] — "OpenCode leads mean score at 66.3" ([[Evergreen Notes/re-measure-per-model-harness-fit-when-models-or-the-task-mix-change|Re-measure per-model harness fit when models or the task mix change]])
- contrasts with [[Entities/Tool/qwen-goose|Qwen-Goose]] — "Qwen-Goose eventually reads the controller and queries the database for certificate recovery but writes no plan and leaves six artifacts absent. OpenCode writes its plan by request 8 and executes the recovery." ([[Source Notes/notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Notes on: Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
