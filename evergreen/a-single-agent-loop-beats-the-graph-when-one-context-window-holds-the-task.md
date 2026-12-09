---
type: "evergreen"
title: "A single agent loop beats the graph when one context window holds the task"
created_at: "2026-12-09T02:06:55Z"
updated_at: "2026-12-09T02:06:55Z"
inputs: ["notes-on-building-agents-when-to-fold-subagents-into-your-main-agent-loop", "focused-decomposition-pays-off-only-while-measured-coordination-stays-below-the-gain"]
provenance_urls: ["https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop", "https://www.ideabosque.com/library/multi-agent-systems-coordination-patterns-failure-modes/", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["What does the 39-70% multi-agent degradation mean in practice: at what task granularity should a team keep a single agent instead of a graph?"]
links: [{"to": "multi-agent-graphs-bottleneck-at-coordination-not-at-decomposition", "rel": "extends", "why": "A builds on B’s coordination/decomposition boundary and adds a concrete working-set/context-window condition, folding procedure, and tool-count threshold."}, {"to": "focused-decomposition-pays-off-only-while-measured-coordination-stays-below-the-gain", "rel": "extends", "why": "Note A explicitly builds on the focused-decomposition note’s measurement-gated escalation rule and adds a concrete folding procedure and boundary criterion."}]
---

# A single agent loop beats the graph when one context window holds the task

Agent synthesis

A single agent loop with progressively disclosed skills beats an orchestrated subagent graph whenever the task fits in one context window, because every split boundary costs a lossy handoff and a separate context window, and work that fits never needed to pay that cost. The unit of granularity is the working set, not the org chart.

According to [[notes-on-building-agents-when-to-fold-subagents-into-your-main-agent-loop|the folding source]], a single agent with skills frequently beat the one-prompt-for-everything design and the subagent design on quality across several enterprise deployments, often at lower cost and latency, and one customer measured a roughly 2x faster runtime with a single loop instead of its orchestrator. Subagents stay the right choice for verification, parallel work with fresh context windows, and modular permissioning. Ordering and domain procedure move into skills, while hard limits and approval gates move into tools.

Per [[focused-decomposition-pays-off-only-while-measured-coordination-stays-below-the-gain|the focused-decomposition note]], the rule is to start single and escalate only when measurement says you must. Per [[notes-on-building-agents-when-to-fold-subagents-into-your-main-agent-loop|the folding source]], the calibration device is one end-to-end eval, even 10 golden examples, with the fold checked on which tasks flipped, and the subagent kept only if the folded version scores worse. Fold one at a time, starting with the subagents that chain on each other's output or touch the same data, so the boundary that survives is a piece that needs little from the rest of the system and can hand back a compact result.

The boundary is set by what one window can hold. Past roughly 30-50 tool definitions the loop selects worse, and when context bloat starts to degrade the loop, or tasks genuinely run in parallel with disposable fresh windows, or tool selection has to survive conflicting instructions, a graph pays. Measure the single-agent baseline first, fold against a task-completion eval that checks the right skill loaded or the right tool called, and set subagent boundaries by context, not by team ownership.

## Where it comes from

- [[notes-on-building-agents-when-to-fold-subagents-into-your-main-agent-loop|Building agents: When to fold subagents into your main agent loop]]

## What this builds on

- [[focused-decomposition-pays-off-only-while-measured-coordination-stays-below-the-gain|Focused decomposition pays off only while measured coordination stays below the gain]]

## How it relates

- Extends [[multi-agent-graphs-bottleneck-at-coordination-not-at-decomposition|Multi-agent graphs bottleneck at coordination, not at decomposition]]: A builds on B’s coordination/decomposition boundary and adds a concrete working-set/context-window condition, folding procedure, and tool-count threshold.
- Extends [[focused-decomposition-pays-off-only-while-measured-coordination-stays-below-the-gain|Focused decomposition pays off only while measured coordination stays below the gain]]: Note A explicitly builds on the focused-decomposition note’s measurement-gated escalation rule and adds a concrete folding procedure and boundary criterion.
