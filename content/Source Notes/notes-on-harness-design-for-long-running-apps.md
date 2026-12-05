---
type: "source-note"
title: "Notes on: Harness design for long-running apps"
raw: "harness-design-for-long-running-apps"
url: "https://www.anthropic.com/engineering/harness-design-long-running-apps"
created_at: "2026-12-04T23:03:03Z"
updated_at: "2026-12-04T23:03:03Z"
created: "2026-12-04T23:03:03Z"
date: "2026-12-04"
---
- Archived full text: [[harness-design-for-long-running-apps|Full archived text, with credits]]
- Link: <https://www.anthropic.com/engineering/harness-design-long-running-apps>

## What it says

Anthropic's engineering post describes a three-agent harness (planner, generator, evaluator) for long-running full-stack builds, built after earlier harnesses hit ceilings. The planner expands a one-line prompt into a high-level product spec, the generator implements it one feature at a time, and a separate evaluator drives the running app through Playwright and grades against explicit criteria with hard thresholds. The post also reports that context resets with structured handoff files were essential under Sonnet 4.5 (context anxiety), that automatic compaction sufficed for Opus 4.5, and that pieces of the harness encode assumptions about what the model cannot do alone, assumptions worth stress-testing as models improve.

## Claims drawn from this source

- **Agents praise their own work, so grading must move to a separate agent.** Agents asked to evaluate their own work respond by confidently praising it, even when a human observer sees mediocre quality. Separating the agent doing the work from the agent judging it is a strong lever, and tuning a standalone evaluator to be skeptical is far more tractable than making a generator self-critical.
- **A planner agent expands a one-to-four sentence prompt into a high-level product spec.** The planner is prompted to be ambitious about scope and stay on product context and high-level technical design rather than detailed implementation, because errors in a granular spec would cascade downstream.
- **The generator works one feature at a time and self-evaluates at the end of each sprint.** Each sprint implemented the app with a React, Vite, FastAPI, and SQLite stack (later PostgreSQL), and the generator was instructed to self-evaluate its work before handing off to QA.
- **The evaluator negotiates a sprint contract before any code is written.** Before each sprint, the generator and evaluator agreed on what done looked like: the generator proposed implementation details and how success would be verified, and the evaluator reviewed to make sure the generator was building the right thing. The generators and the evaluator iterated until they agreed.
- **Communication between agents happens through files, not shared context.** One agent writes a file; another reads it and responds within that file or with a new file that the previous agent reads in turn.
- **Context resets with structured handoff files were essential for Sonnet 4.5, but dropped for Opus 4.5.** Sonnet 4.5 exhibited context anxiety strongly enough that compaction alone was insufficient for strong long-task performance, so context resets with a structured handoff carrying previous state and next steps became essential. Opus 4.5 largely removed that behavior on its own, and the author dropped resets in favor of one continuous session with the SDK's automatic compaction.
- **The harness ran over 20x more expensive than a solo run yet produced dramatically better output.** A solo run built a broken retro game maker with no surface indication of the broken wiring, while the three-agent harness produced a spec covering ten sprints, forty-four criteria across the whole build, and an actually playable game.
- **Every harness component encodes an assumption about what the model cannot do alone.** Iteratively stripping pieces revealed which were load-bearing. After Opus 4.6 shipped, the sprint construct was removed entirely; the evaluator kept value where tasks sat beyond the generator's solo reliability, and was unnecessary overhead inside it. Re-examining a harness after a new model lands makes the assumptions explicit rather than load-bearing by default.

## Entities mentioned

- [[Entities/Concept/context-resets-with-structured-handoff-files|Context resets with structured handoff files]] (Concept)
- [[Entities/Concept/evaluator|evaluator]] (Concept)
- [[Entities/Concept/generator|generator]] (Concept)
- [[Entities/Concept/planner|planner]] (Concept)
- [[Entities/Concept/solo-run|solo run]] (Concept)
- [[Entities/Concept/sprint-contract|sprint contract]] (Concept)
- [[Entities/Method/automatic-compaction|automatic compaction]] (Method)
- [[Entities/Method/three-agent-harness|three-agent harness]] (Method)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/opus-4.5|Opus 4.5]] (Tool)
- [[Entities/Tool/playwright|Playwright]] (Tool)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
