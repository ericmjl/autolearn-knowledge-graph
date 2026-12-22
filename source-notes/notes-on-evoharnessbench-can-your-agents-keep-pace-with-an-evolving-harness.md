---
type: "source-note"
title: "Notes on: EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness?"
raw: "evoharnessbench-can-your-agents-keep-pace-with-an-evolving-harness"
url: "https://arxiv.org/html/2609.04280"
created_at: "2026-12-22T16:02:48Z"
updated_at: "2026-12-22T16:02:48Z"
---

# Notes on: EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness?

- Source: [[evoharnessbench-can-your-agents-keep-pace-with-an-evolving-harness]]
- Link: <https://arxiv.org/html/2609.04280>

## What it says

EvoHarnessBench evaluates agents under outer harness evolution, where the externally supplied tools, skills, and specialist agents grow stage by stage while the underlying model stays fixed. It builds 17 deterministic harness streams (3 to 6 stages each) from EnterpriseOps-Gym and Agents' Last Exam, covering 802 unique tasks instantiated as 1,510 axis-specific evaluation examples across 520 tools, 42 latent reference skills, and 62 specialist agents. Two complementary settings expose the central challenges: deployment evaluation (no experience carried across stages) and self-evolving adaptation evaluation (persistent memories, skills, or prompts carried across stages and evaluated on a held-out split). The three persistent limitations the authors find: harness expansion alone degrades previously solved tasks through harness-induced forgetting, self-evolving adaptation gains vary across stages, axes, and environments, and retention and adaptation can be in tension - preserving earlier competence does not necessarily improve adaptation to newly introduced capabilities.

## Claims drawn from this source

- **Harness expansion alone causes harness-induced forgetting.** In deployment evaluation with inner adaptation disabled, representative frontier agents (ReAct, Codex) lose competence on previously solved tasks simply because the externally supplied harness expands; deployment BWT is negative on both EOG and ALE, even though the required capabilities remain available.
- **Benchmark structure spans tools, skills, and agents.** 17 controlled harness streams, each comprising 3 to 6 cumulative stages, 802 unique tasks instantiated as 1,510 axis-specific evaluation examples across 520 executable tools, 42 latent reference skills, and 62 specialist agents; each task is assigned to the earliest stage at which all its required capabilities are available, requiring at least one newly introduced capability.
- **Broader tool exposure improves accuracy but raises cost.** Exposing frontier agents to the full cumulative tool catalog improves pass rate on both EOG and ALE versus the task-specific reference, but substantially increases token usage.
- **Self-evolving adaptation gains are inconsistent across environments.** On EOG, MemToolAgent reaches 38.6% pass rate, followed by ReasoningBank (36.9%) and Meta-Harness (35.2%), versus 30.2% without adaptation; on ALE, most methods remain close to or below the deployment baseline.
- **Retention and adaptation are in tension.** GEPA and Meta-Harness achieve positive BWT over the tools axis but their FWT on ALE falls to -28.5% and -11.1% respectively, showing that improving retention on earlier tasks can come with worse adaptation to newly introduced capabilities.
- **Agent-pool expansion is the most fragile axis.** On ALE, deployment Codex reaches -34.7% BWT from agent-pool expansion alone - the strongest forgetting across the three harness axes - while EOG improves under adaptation (Meta-Harness 8.8% to 18.5%). Forgotten tasks show substantially more delegation drift (13% to 25% without adaptation).
- **Adaptation-time harness exposure shapes learning efficiency.** Restricting MemToolAgent to task-specific tools during adaptation leaves final performance nearly unchanged on EOG while cutting adaptation time from 23.9 hours to 17.9 hours.
- **Adaptation and retention must be measured separately.** The authors report relative Forward Transfer and relative Backward Transfer across the harness trajectory, warning that a system may improve overall while becoming less effective either at exploiting new capabilities or at preserving prior competence.
