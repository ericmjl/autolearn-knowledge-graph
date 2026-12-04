---
type: "evergreen"
title: "Focused agents hold together through artifacts, not prose"
created_at: "2026-12-03T21:04:33Z"
updated_at: "2026-12-03T21:04:33Z"
inputs: ["notes-on-multi-agent-coordination-drift-the-cheapest-fix-is-not-fanning-out", "focused-agents-outperform-tool-heavy-monoliths"]
provenance_urls: ["https://mk0r.com/t/multi-agent-coordination-drift", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["When focused agents are linked into a graph, how do teams detect and prevent emergent protocol drift between agents, such as dialects and observability gaps, over long-running sessions?"]
links: [{"to": "focused-agents-outperform-tool-heavy-monoliths", "rel": "extends", "why": "Note A builds on Note B’s focused-agents claim and adds a new condition/mechanism: decomposition gains depend on artifact-based handoffs rather than prose."}]
created: "2026-12-03T21:04:33Z"
date: "2026-12-03"
---
Agent synthesis

Focused agents keep their decomposition gains only when handoffs pass machine-generated artifacts, not prose. An orchestrator-worker graph loses fidelity at every prose handoff: each agent compresses a rich, accurate view of the task into a summary, the next agent decompresses that summary into a model of the world that is wrong in small ways, and after three or four handoffs the team no longer agrees on what was decided, what was tried, or the current state of the artifact. According to the focused-agents note, splitting tools and prompts across agents beats one tool-heavy monolith; the cost of that argument comes from the drift evidence. The focused graph fails quietly when the medium between agents is agent-written prose, because the summary is lossy while the tools the agents already share are not.

The new source gives the mechanism and the contract. Coordination drift is a property of architectures that route work across multiple LLM contexts, not of the models themselves; it is one of three named drift modes in the 2026 Agent Drift paper, alongside semantic drift and behavioral drift. Agent-written prose drifts from reality within 3-4 handoffs, but machine-generated state (test counts, git status, automated snapshots) does not. mk0r writes the contract into its source: one Claude Code subprocess per session, one git tree at /app, one commit per turn via commitTurn in src/core/e2b.ts:1759 that runs git add -A, commit -q -m, and rev-parse HEAD, so the whole working tree is the unit and the context that edited a file in turn 3 reads that file in turn 4. Where parallelism is the real need, independent work runs as parallel tool calls inside one agent, no handoffs, no summaries, no drift; separate agents earn their keep only for hard isolation (different secrets, hosts, runtimes).

Dependent subtasks are the trap. When each step's output must be interpreted by another agent, the parallelism gain is fictitious because agents spend their tokens re-reading each other's notes instead of doing the work. The fix is structural, not stylistic: rewrite every handoff to reference an artifact (a commit SHA, a file path, a test name, a stored object) that the next agent can inspect with the same tools the writer used, so the medium is no longer lossy. If you find a third agent summarizing the conversation between the first two, you have rediscovered why one agent was the right answer. Start with the simplest split that matches the actual context-isolation requirements; when handoffs are unavoidable, pass artifacts and make the shared state machine-generated.

## Where it comes from

- [[notes-on-multi-agent-coordination-drift-the-cheapest-fix-is-not-fanning-out|Multi Agent Coordination Drift: The Cheapest Fix Is Not Fanning Out]]

## What this builds on

- [[focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]]

## How it relates

- Extends [[focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]]: Note A builds on Note B’s focused-agents claim and adds a new condition/mechanism: decomposition gains depend on artifact-based handoffs rather than prose.

## Entities mentioned

- [[Entities/Concept/agent-written-prose|Agent-written prose]] (Concept)
- [[Entities/Concept/coordination-drift|Coordination drift]] (Concept)
- [[Entities/Concept/focused-agents|Focused agents]] (Concept)
- [[Entities/Concept/machine-generated-artifacts|Machine-generated artifacts]] (Concept)
- [[Entities/Concept/machine-generated-state|Machine-generated state]] (Concept)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/git|git]] (Tool)
- [[Entities/Tool/mk0r|mk0r]] (Tool)
- [[Entities/Paper/2026-agent-drift-paper|2026 Agent Drift paper]] (Paper)
