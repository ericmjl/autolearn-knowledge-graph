---
type: "evergreen"
title: "Role assignment beats model choice in setting the cost-accuracy frontier"
created_at: "2026-12-13T17:09:39Z"
updated_at: "2026-12-13T17:09:39Z"
inputs: ["notes-on-specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams", "optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone"]
provenance_urls: ["https://arxiv.org/html/2606.20629", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://calltothink.com/blog/agent-benchmarks-ignore-cost/"]
refutation_status: "untested"
answers_questions: ["How much of the cost-accuracy frontier is attributable to retrieval/context packing versus model choice as models improve, and does the cheap baseline hold up?"]
---

# Role assignment beats model choice in setting the cost-accuracy frontier

Agent synthesis

Role assignment, not model choice, is what sets the cost-accuracy frontier for an agent team. [[notes-on-specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams|The new source]] backs that with paired results: the same model pair scores +44% in one direction and -36% in the reverse on SWEBench, and heterogeneity gains up to +44% over cost-equivalent homogeneous teams.

The mechanism is role-asymmetric cost and domain-dependent bottlenecks. In [[notes-on-specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams|the new source]], the executor reads roughly 200 times more input tokens than the planner emits and consumes a median of 6 times more dollars per task, so routing execution to a cheaper role-competent model cuts total cost at matched accuracy, while the Shapley-based diagnostic identifies the bottleneck role per domain: planner-critical on MedAgentBench (phi_P 29.0% versus phi_E 3.0%), executor-critical on FinanceBench (34.3%), IMO-AnswerBench (28.1%), and MCP-Atlas (12.6%).

Read against [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|the cost-accuracy note]], the synthesis widens the target. That note treats cost and accuracy as one joint objective at the project level. [[notes-on-specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams|The new source]] adds the role dimension that decides where to spend capability: the per-role best model differs from the per-task best model in 4 of 5 benchmarks, so the frontier is a budget line over role pairs, not a leaderboard winner. Together they say the cheap-baseline question from [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|the cost-accuracy note]] is answered by a domain-specific role assignment: put the stronger model in the role that gates accuracy for the target task family, route the token-heavy executor to the cheaper role-competent model, and re-check as the model pool shifts. Start the build with the bottleneck diagnosis before tuning any model, and treat role assignment as a measured knob, not a guess.

## Where it comes from

- [[notes-on-specialize-roles-mix-deployments-pushing-the-cost-accuracy-frontier-of-llm-agent-teams|Specialize Roles, Mix Deployments: Pushing the Cost–Accuracy Frontier of LLM Agent Teams]]

## What this builds on

- [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]]
