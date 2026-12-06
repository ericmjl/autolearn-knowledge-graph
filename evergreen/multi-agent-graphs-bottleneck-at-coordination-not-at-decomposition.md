---
type: "evergreen"
title: "Multi-agent graphs bottleneck at coordination, not at decomposition"
created_at: "2026-12-05T10:05:55Z"
updated_at: "2026-12-05T10:05:55Z"
inputs: ["notes-on-the-bottleneck-moved-most-teams-have-not-karim-bhalwani", "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays", "focused-agents-outperform-tool-heavy-monoliths"]
provenance_urls: ["https://karim-bhalwani.github.io/writing/2026-03-01-the-bottleneck-moved/", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["What happens to focused multi-agent decomposition as the number of agents and tools grows, and at what point does the graph's own control flow bottleneck?"]
---

# Multi-agent graphs bottleneck at coordination, not at decomposition

Agent synthesis

Multi-agent graphs bottleneck at coordination, not at decomposition: the structure of the graph decides whether decomposition helps. A flat peer-to-peer of well-scoped agents gives up its gains as the number of agents and tools grows, because every extra agent multiplies routing, state management, and control-flow overhead.

The mechanism is structural. [[focused-agents-outperform-tool-heavy-monoliths|The focused-agents note]] shows that decomposition helps when each agent gets its own prompt, LLM, tools, and custom code; [[notes-on-the-bottleneck-moved-most-teams-have-not-karim-bhalwani|the new source]] adds the scaling law. Google DeepMind's December 2025 study ran 180 controlled configurations across five architectures and three model families, and found 39 to 70 percent degradation in sequential-reasoning tasks across every multi-agent setup, coordination costs that scale disproportionately in tool-heavy environments, and 17x error amplification from independent agents, versus over 80 percent gains from centralized coordination on genuinely parallel tasks. The graph's own control flow is where the failure lives: twenty agents where seventeen wait on a shared bottleneck beat three agents with clean boundaries only by accident, and flat teams collapse into the same failure mode as flat human teams, risk-averse agents clustered on easy work with no owner for the hard problems (see: focused agents gain independent evaluation and specialized instructions without a deliberate graph).

[[notes-on-the-bottleneck-moved-most-teams-have-not-karim-bhalwani|The new source]] adds the two-tier pattern that answers this. Tier-1 planners define goals, break down tasks, and track workflow state; tier-2 workers spin up, execute one isolated task, and shut down, kept deliberately blind to the big picture so they do not suffer scope creep, reinterpret assignments, or conflict with each other. On the validation side, StrongDM runs a Level 5 pipeline where holdout behavioral scenarios live outside the codebase and a separate system asks whether a real user got what they came for, rather than pass/fail instruction tests that agents can read and game. The specification gap is the new scarcity, because capability doubles roughly every four months while the ability to specify what must be true does not keep pace.

Read together with [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|the task-properties evergreen]], the boundary reads as a two-stage test: first measure the single-agent baseline and the task's decomposition shape, and only then add coordination, and second give that coordination a control structure that holds. Measure the baseline and the graph's control flow before trusting a multi-agent layout, and keep holdout validation outside the agents' reach.

## Where it comes from

- [[notes-on-the-bottleneck-moved-most-teams-have-not-karim-bhalwani|The Bottleneck Moved. Most Teams Have Not. | Karim Bhalwani]]

## What this builds on

- [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]
- [[focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]]
