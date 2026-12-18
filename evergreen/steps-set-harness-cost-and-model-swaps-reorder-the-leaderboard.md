---
type: "evergreen"
title: "Steps set harness cost and model swaps reorder the leaderboard"
created_at: "2026-12-18T04:08:35Z"
updated_at: "2026-12-18T04:08:35Z"
inputs: ["notes-on-27-280-agent-runs-prove-your-harness-matters-more-than-your-model", "harness-configuration-is-per-model-across-every-knob"]
provenance_urls: ["https://dev.to/phantom-byte/27280-agent-runs-prove-your-harness-matters-more-than-your-model-57c5", "https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What happens to per-model harness configuration measurements when a model is upgraded or swapped?"]
---

# Steps set harness cost and model swaps reorder the leaderboard

Agent synthesis

The ranking of a harness moves eleven of twenty-two places by cost per task when the model underneath it changes, so a fit measured on one model does not transfer to the next. In [[notes-on-27-280-agent-runs-prove-your-harness-matters-more-than-your-model|the 27,280-run experiment]], the two-way variance put 92.8 percent of the cost spread on the model, 4.9 percent on the pair, and only 2.3 percent on the harness. The rank correlation was 0.71 within one model but only 0.26 across two, so reruns do not explain the swing. Codex CLI went from first on cost per task with GLM-5.3 to sixteenth with Kimi-K3.

Steps, not prompt size, tool count, or cache hit rate, predict cost per pass, at plus 0.51. A trial burns 2.0 to 4.8 million input tokens, and mini-SWE-agent, with the smallest first request at 882 tokens, still ranked seventeenth of twenty-two at 38 steps per pass. The five best-value harnesses shared one shell tool handling 61 to 93 percent of tool calls and appended-only requests keeping 91.1 to 94.0 percent of input from cache.

The cost split shows where the money goes: 64.5 percent of it went to trials that did not pass, 52.7 percent to failures, and 11.8 percent to timeouts. About three in four failed runs ended with a confident final answer rather than a timeout, 68 percent with Pi and 82 percent with Codex CLI. Pass rate and cost per task correlated only from minus 0.39 to plus 0.22, and with four of five models the most expensive harness per pass passed less often than the cheapest.

Per [[harness-configuration-is-per-model-across-every-knob|the per-model harness-fit evergreen]], harness configuration is per-model across every knob, and this measurement adds the discipline on the pair side: keep the pair, not the model. Re-run the eval on every release, record cost per solved task rather than cost per task, and count review minutes and rework rate per pull request, with a solved bar such as under half an hour of rework. A pass the dashboard counts is not a pass the team pays for, so the ranking to trust is the pair measured on your own tasks, refreshed before the model changes underneath it.

## Where it comes from

- [[notes-on-27-280-agent-runs-prove-your-harness-matters-more-than-your-model|27,280 Agent Runs Prove Your Harness Matters More Than Your Model]]

## What this builds on

- [[harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]]
