---
type: "source-note"
title: "Notes on: Specialize Roles, Mix Deployments: Pushing the Cost–Accuracy Frontier of LLM Agent Teams"
raw: "specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams"
url: "https://arxiv.org/html/2606.20629"
created_at: "2026-12-13T17:02:47Z"
updated_at: "2026-12-13T17:02:47Z"
---

# Notes on: Specialize Roles, Mix Deployments: Pushing the Cost–Accuracy Frontier of LLM Agent Teams

- Source: [[specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams]]
- Link: <https://arxiv.org/html/2606.20629>

## What it says

A role-aware benchmark suite (AgentCARD) evaluates LLM agent teams across role assignment and deployment mode. Heterogeneous teams, where different models fill different roles, consistently occupy the cost-accuracy frontier, beating cost-equivalent homogeneous teams by up to 44% accuracy or matching the strongest homogeneous team at up to 12x lower per-task cost via hybrid deployment. The best role assignment is domain-dependent: some benchmarks are planner-bottlenecked, others executor-bottlenecked, and a Shapley-based diagnostic identifies the bottleneck role and cuts model search to a single role.

## Claims drawn from this source

- **Heterogeneous teams beat homogeneous teams on the cost-accuracy frontier.** Across five benchmarks, the Pareto frontier is occupied by heterogeneous role assignments rather than homogeneous self-play teams, with pairwise synergy gains up to +44% when each model fills its better role, or up to 12x lower per-task cost at matched accuracy through hybrid deployment.
- **Team accuracy is direction-aware.** SWEBench is the most polarized domain: GPT-5.4 planning with MiniMax-M2.7 executing gains +44 over budget-mixed homogeneous teams, while reversing the pair loses -36%; the same pair gives +44/-36 swing across directions.
- **Role-criticality is domain-dependent and transfers across deployment modes.** MedAgentBench is planner-critical (phi_P = 29.0% vs phi_E = 3.0%), while FinanceBench (34.3%), IMO-AnswerBench (28.1%), and MCP-Atlas (12.6%) are executor-critical; the verdict holds across open-weight, API, and hybrid modes.
- **The executor carries asymmetric cost.** The executor reads roughly 200x more input tokens than the planner emits (mostly tool observations) and consumes a median of 6x more dollars per task; routing execution to a cheaper role-competent model reduces total cost.
- **Cheap models reach the frontier with the right partner.** MiniMax-M2.7 as planner with GPT-5.4 execution reaches 48.1% on SWEBench (2.4x its self-play baseline), and Claude-Opus-4.6 with Qwen3.5-27B execution reaches 80.6% on IMO-AnswerBench at 12x lower cost than Claude self-play.
- **A Shapley-based role-criticality diagnostic cuts model search by an order of magnitude.** The diagnostic reduces model search from every planner-executor pair to a single role, identifying the bottleneck role per domain; per-role best models differ from per-task best models in 4 of 5 benchmarks.
- **Verifier value is bounded by its planning competence.** A third agent earns its overhead only when the verifier could plan better than the planner; the strongest team uses GLM-5.1 planner, GPT-5.4 verifier, and MiniMax-M2.7 executor, reaching 83.8% on MCP-Atlas, exceeding the strongest two-agent baseline (80.4%) at lower per-task cost.
