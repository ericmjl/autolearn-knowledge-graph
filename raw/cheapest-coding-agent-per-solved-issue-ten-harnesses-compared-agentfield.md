---
type: "raw-source"
title: "Cheapest coding agent per solved issue: ten harnesses compared | AgentField"
url: "https://agentfield.ai/benchmarks/coding-agent-cost-per-solved-issue"
url_aliases: []
url_sha256: "a7772972cc349671"
fetched_at: "2026-12-16T22:02:13Z"
fetch_status: "ok"
added: "2026-12-16T22:02:13Z"
---

# Cheapest coding agent per solved issue: ten harnesses compared | AgentField

- What this is: Web page from AgentField, by AgentField Engineering, dated 2026-11-21.
- Topics it supports: [[Agent economics]]
- Why you kept it: cost-per-solved-issue comparison across ten harnesses
- Link: <https://agentfield.ai/benchmarks/coding-agent-cost-per-solved-issue>

---

Cheapest coding agent per solved issue: ten harnesses compared
On this page
In short. On DeepSWE with every harness on DeepSeek V4 Flash, CodeAF cost 39.9 cents per solved task, the lowest of ten; the next was 1.9x that. Method and table.
The cheapest coding agent per solved issue on DeepSWE was CodeAF in senior-dev mode: $24.73 of model spend for 62 solved tasks, 39.9 cents per solve. The next cheapest, mini-swe-agent, paid 76.9 cents, 1.9x as much, and Codex CLI 82.8 cents. Every harness ran the same model, deepseek/deepseek-v4-flash-0731 through OpenRouter, on the same 113 tasks.
Cost per task and cost per solve are different measures. An agent that gives up early is cheap per task and expensive per solve. The number that tells you what working code costs is spend divided by the tasks it actually solved.
At a glance
Spend is each harness’s billed OpenRouter spend for the whole 113-task pass, from arms.csv. Each harness had its own OpenRouter key, so the bills do not mix.
Method
The comparison is on the main DeepSWE results page: the full DeepSWE set, the official verifiers at 0b9fabb, 3 hours per task. “Solved” counts tasks the verifier passed. “Per solved task” is total spend divided by tasks solved, so the cost of failed attempts is included in the price of each success, which is what you pay in practice.
Results
CodeAF solved the most tasks. It spent less than mini-swe-agent, Codex CLI and Pi while solving more than any of them.
The model price was the same for everyone. What differs is how many tokens an agent spends before it reaches a correct patch, and how often it reaches one.
Questions people ask
What is the most cost-efficient AI coding agent?
On DeepSWE, with ten harnesses on DeepSeek V4 Flash, CodeAF in senior-dev mode had the lowest cost per solved task: 39.9 cents. mini-swe-agent paid 1.9x that, Codex CLI 2.1x and Claude Code 3.4x.
Why measure cost per solved issue instead of cost per task?
Because a failed attempt still costs money. An agent that stops early looks cheap per task while producing little working code. Dividing total spend by tasks solved prices each success with the failures it took to get there.
How much does CodeAF cost to run?
CodeAF itself is free and open source under Apache 2.0; you pay only your model provider, or nothing with a local model. In this comparison the model bill came to 22 cents a task and 39.9 cents per solved task on DeepSeek V4 Flash.
Is Claude Code cheaper than CodeAF?
Per solved task, no: on DeepSWE, Claude Code solved 16 tasks for $21.72, $1.36 each, against CodeAF’s 39.9 cents. Both ran DeepSeek V4 Flash, so this measures the harness on that model, not Claude Code with Claude models.
Sources
- arms.csv and the campaign README, checked 2026-11-21.
- CodeAF FAQ, for licence and pricing, checked 2026-11-21.
Last updated 2026-11-21. Every figure computed from arms.csv.
