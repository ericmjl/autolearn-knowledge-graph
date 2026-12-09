---
type: "source-note"
title: "Notes on: When to Use Subagents"
raw: "when-to-use-subagents"
url: "https://arxiv.org/html/2609.19759"
created_at: "2026-12-09T14:05:03Z"
updated_at: "2026-12-09T14:05:03Z"
---

# Notes on: When to Use Subagents

- Source: [[when-to-use-subagents]]
- Link: <https://arxiv.org/html/2609.19759>

## What it says

The paper reexamines when delegating work to subagents pays off in the era of capable single-agent harnesses. It models a task trajectory as a dependency DAG and identifies bridge edges, edges whose removal splits the trajectory into independent components, and proposes that the orchestration pattern should match that bridge-edge structure. Subagents help sparse bridge-edge structures (search and daily tasks), while tightly coupled trajectories (code-centric tasks) stay better with a single agent. It instantiates the principle as SAIGE, which spawns subagents only at predicted bridge edges and resolves their connections lazily through on-demand retrieval. Scaling agent pools or recursion depth does not reliably improve performance; performance peaks at a modest budget consistent with the task's bridge-edge count.

## Claims drawn from this source

- **Subagent benefits follow the bridge-edge structure of the trajectory.** The authors formalize a trajectory as a dependency DAG whose bridge edges, whose removal increases the number of weakly connected components, partition the task into independent subtasks; the orchestration pattern should mirror that structure.
- **Tightly coupled trajectories stay better with a single agent.** On Terminal Bench 2.1 and NL2Repo Bench, generic multi-agent methods consistently fall below the single-agent baseline because code-centric tasks are inherently more coupled and exhibit fewer bridge edges.
- **Search and daily tasks favor decomposition.** On Deep Research Bench II and AgentIF-OneDay, decomposition appears more beneficial because search and daily tasks offer better separability and contain more bridge edges.
- **SAIGE spawns subagents only at predicted bridge edges.** A candidate bridge edge is identified when a node has out-degree exactly 1 and its removal increases the weakly connected components of the observed graph; if confirmed, SAIGE extracts the downstream subtask and spawns a child agent, otherwise the parent continues monolithically.
- **Lazy, on-demand retrieval beats push-based communication.** Dependencies become active only at the step where they are required rather than being injected into the context at the start of a subtask; disabling lazy retrieval drops AgentIF-OneDay from 71.80 to 66.22 at the default 4-agent setting.
- **Increasing agent budget or recursion depth does not reliably help.** Expanding the agent pool or allowing recursion tends to yield lower scores and higher token consumption; performance generally peaks at N_max=4, plausibly matching the observed average of about 2.82 bridge edges per task on AgentIF-OneDay.
- **Bridge-edge prediction precision correlates with task score more than recall.** A false-positive bridge edge forces sub-agents to await information that never materializes, triggering local deadlock; SAIGE's F1 of 0.66 on DeepSeek-V4-Pro is competitive with the best baseline TDAG, while showing a distinct precision advantage.
- **Dynamic graph construction matters most on volatile tasks.** On Deep Research Bench II, a static topology stays close to SAIGE; on AgentIF-OneDay, a static topology drops from 68.93 at 4 agents to 61.03 at 6, as task structures are highly diverse.
