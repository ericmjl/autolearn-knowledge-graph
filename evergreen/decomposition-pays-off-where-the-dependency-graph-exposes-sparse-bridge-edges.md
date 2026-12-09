---
type: "evergreen"
title: "Decomposition pays off where the dependency graph exposes sparse bridge edges"
created_at: "2026-12-09T14:18:18Z"
updated_at: "2026-12-09T14:18:18Z"
inputs: ["notes-on-when-to-use-subagents", "single-agent-reasoning-wins-on-matched-budgets-until-context-degrades"]
provenance_urls: ["https://arxiv.org/html/2609.19759", "https://arxiv.org/html/2604.02460v1", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"]
refutation_status: "untested"
answers_questions: ["When do structured multi-agent decompositions stop losing to single-agent reasoning under matched thinking budgets, and what role does context corruption play beyond alpha=0.7 token masking?"]
---

# Decomposition pays off where the dependency graph exposes sparse bridge edges

Agent synthesis

Decomposition pays off where a task's dependency graph exposes sparse bridge edges; where a trajectory is tightly coupled, the single agent wins again. The mechanism is structural rather than budgetary. [[notes-on-when-to-use-subagents|the bridge-edge source]] models a trajectory as a dependency graph and defines the bridge edges, the sparse channels whose removal splits the run into independent components, as the points where subagents earn their keep. Context degradation shifts the trade-off in either direction, but the graph shape decides it.

Terminal Bench 2.1 and NL2Repo Bench, code-centric trajectories that are coupled and hold few bridge edges, keep generic multi-agent methods below the single-agent baseline. Deep Research Bench II and AgentIF-OneDay separate into more bridge edges and gain from decomposition, with AgentIF-OneDay averaging roughly 2.82 bridge edges per task. The SAIGE mechanism the authors of [[notes-on-when-to-use-subagents|the bridge-edge source]] propose spawns subagents only at predicted bridge edges and resolves their connections lazily through on-demand retrieval, beating generic decomposition and Graph-of-Agents without token inflation. Performance peaks at a modest agent budget near four agents; expanding the pool or the recursion depth tends to lower scores and raise token use. On diverse tasks a static topology degrades sharply as agent count grows, from 68.93 at four agents to 61.03 at six, while lazy retrieval is not optional, dropping AgentIF-OneDay from 71.80 to 66.22 when disabled.

This sharpens [[single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|the budget-matched note]]: matched thinking budgets separate the sampling effect from the coordination effect, but they do not locate the crossover. The crossover is where the dependency graph changes shape from tightly chained to bridge-edge-rich. The practical rule of [[notes-on-when-to-use-subagents|the bridge-edge source]] is to let decomposition follow the bridge-edge pattern rather than the agent count: spawn only when the trajectory offers a separable component, resolve connections lazily, and keep the agent budget modest. Precision of bridge-edge prediction matters more than recall, because a false-positive bridge edge forces a subagent to await information that never materializes and can deadlock the run.

Start single and escalate to subagents only when the trace shows separable components with few bridges, treating the context window as a secondary signal, not the trigger.

## Where it comes from

- [[notes-on-when-to-use-subagents|When to Use Subagents]]

## What this builds on

- [[single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]]
