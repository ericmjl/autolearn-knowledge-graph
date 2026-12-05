---
type: "source-note"
title: "Notes on: Multi Agent Coordination Drift: The Cheapest Fix Is Not Fanning Out"
raw: "multi-agent-coordination-drift-the-cheapest-fix-is-not-fanning-out"
url: "https://mk0r.com/t/multi-agent-coordination-drift"
created_at: "2026-12-03T21:03:05Z"
updated_at: "2026-12-03T21:03:05Z"
created: "2026-12-03T21:03:05Z"
date: "2026-12-03"
---
- Archived full text: [[multi-agent-coordination-drift-the-cheapest-fix-is-not-fanning-out|Full archived text, with credits]]
- Link: <https://mk0r.com/t/multi-agent-coordination-drift>

## What it says

According to the source, coordination drift is a property of architectures that route work across multiple LLM contexts, not of LLMs themselves: each handoff compresses a rich, current view of a task into prose for the next agent, the next agent decompresses that prose into its own (wrong in small ways) model, and the small ways compound across three or four handoffs. The cheapest fix is structural, one agent per session with one git tree and one commit per turn, but when handoffs are genuinely required, the medium must be machine-generated artifacts (commit SHAs, file paths, test results, structured records) rather than agent-written prose. It also argues that apparent parallelism is often fictitious when subtasks depend on each other, and that truly independent work can be handled with parallel tool calls inside one agent instead of separate agents.

## Claims drawn from this source

- **Coordination drift is structural, not a model defect.** Coordination drift is the slow divergence of two or more agents' working models of a shared task as work passes between them; it is one of three drift modes (coordination, semantic, behavioral) described in the 2026 paper Agent Drift, and it lives in the handoff step, not in the agents.
- **Agent-written prose drifts within 3-4 handoffs, machine-generated state does not.** A quote from the source citing Redis: agent-written prose drifts from reality within 3-4 handoffs, but machine-generated state (test counts, git status, automated snapshots) does not. Each handoff loses the part of the world the next agent would have needed to read directly.
- **Single-agent design removes the drift class entirely.** mk0r runs one Claude Code subprocess per session inside the E2B sandbox, reusing it across turns, with one git tree at /app and one commit per turn via commitTurn in src/core/e2b.ts:1759 (git add -A, commit -q -m, rev-parse HEAD). The context that edits a file in turn 3 reads that file in turn 4, so there is no compression/decompression step.
- **Parallelism does not require separate agents.** The strongest case for fan-out is parallelism, but independent work (ten reads, ten searches) can run as parallel tool calls in one agent, with no handoff and no summary. Separate agents are warranted only for genuinely hard isolation: different runtimes, different secrets, different hosts.
- **Dependent subtasks make multi-agent parallelism fictitious.** Coordination drift shows up when subtasks depend on each other and each step's output is interpreted by a different agent; in that case the parallelism gain is fictitious because agents spend their tokens re-reading each other's notes instead of doing the work.
- **Where handoffs are unavoidable, pass artifacts, not prose.** The guide's first check for any multi-agent setup: whether agents pass each other prose or artifacts. Artifacts are pointers (commit SHA, file path, test name, stored object) that the next agent can inspect with the same tools the writer used, so the medium is no longer lossy.

## Entities mentioned

- [[Entities/Concept/agent-written-prose|Agent-written prose]] (Concept)
- [[Entities/Concept/coordination-drift|Coordination drift]] (Concept)
- [[Entities/Concept/handoff-patterns|handoff patterns]] (Concept)
- [[Entities/Concept/machine-generated-state|Machine-generated state]] (Concept)
- [[Entities/Concept/separate-agents|separate agents]] (Concept)
- [[Entities/Method/committurn|commitTurn]] (Method)
- [[Entities/Method/parallel-tool-calls|parallel tool calls]] (Method)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/e2b|E2B]] (Tool)
- [[Entities/Tool/git|git]] (Tool)
- [[Entities/Tool/mk0r|mk0r]] (Tool)
