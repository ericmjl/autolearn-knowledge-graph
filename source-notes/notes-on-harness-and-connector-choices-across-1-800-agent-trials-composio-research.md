---
type: "source-note"
title: "Notes on: Harness and connector choices across 1,800 agent trials | Composio Research"
raw: "harness-and-connector-choices-across-1-800-agent-trials-composio-research"
url: "https://composio.dev/bench/research/agent-harness-benchmark"
created_at: "2026-12-16T21:02:56Z"
updated_at: "2026-12-16T21:02:56Z"
---

# Notes on: Harness and connector choices across 1,800 agent trials | Composio Research

- Source: [[harness-and-connector-choices-across-1-800-agent-trials-composio-research]]
- Link: <https://composio.dev/bench/research/agent-harness-benchmark>

## What it says

Composio ran 1,800 provider trials across 22 evaluations to measure how harness, planning, and connector choices affect agent outcomes with the model held fixed. Harness choice moved success by 30 points on one model (DeepSeek V4 Pro, 30% to 60%) and 7 points on another (GPT-6 Astra, 66% to 72%), with cost varying 2.5x to 13.1x, and harness rankings did not carry over between models. Skill-based planning cut token use 33.4% at equal success; the Composio connector layer averaged 99% completion against 86% for native connectors, largely through broader tool coverage rather than better execution.

## Claims drawn from this source

- **At fixed model, harness choice swung success 30 points and cost 2.5x to 13.1x.** On DeepSeek V4 Pro (nine harnesses, 30 tasks, 270 trials), success ranged 30% to 60%, token use ranged 2.1x (596,623 to 1,233,872), and cost varied 2.5x. On GPT-6 Astra (six harnesses, 29 shared cases), success ranged 66% to 72% with cost spreading 13.1x, 5 of 6 arms within a 1.4x band.
- **Harness rankings do not carry over between models.** Pi Agent placed joint second on DeepSeek V4 Pro but joint fifth on GPT-6 Astra. Across the six harnesses paired across both evaluations, Spearman rank correlation was 0.48, not statistically distinguishable from zero in either direction.
- **Claude Code is a cost outlier that is not the best scorer.** On GPT-6 Astra, Claude Code cost $15.72 per task, 9.6x the next most expensive arm and 13.1x above the cheapest, while placing fourth on success with the most tokens per task (1,547k) and the most time (194s). OpenCode was the most token-efficient arm at 450k per case, a 3.4x spread.
- **Skill-based planning cut tokens 33.4% at equal success.** With Sonnet 4.5 and harness fixed, skill-based planning matched the no-planning baseline at 100% success while using 33.4% fewer tokens, 21.5% fewer turns, and 21.8% less time. The baseline already passed every case, so the test could not measure whether planning helps on harder tasks; inline planning lost one case.
- **Composio averaged 99% completion against 86% for native connectors.** Across eleven paired application comparisons, Composio averaged 99% success versus 86% for each app's first-party MCP server, CLI, or connector. Slack is the largest gap (94% vs 36%), with the native server able to attempt only 18 of 50 tasks. Two comparisons tied, two favored the native connector on success, and two favored it on token consumption.
- **Connector layer adds about 2.1 points of success across models, but one model declined.** Across five model families on matched cases, three improved with Composio, one tied, and one declined. Mean paired success increase was +2.1 percentage points; the declining model improved on an unpaired set, so compare the same tasks before choosing a setup. Tool calls fell roughly in half on four of five models, for example from 23.6 to 10.0 on MiniMax.
- **Skill-based planning savings track the turn and provider-call reduction.** Fewer turns avoid repeatedly re-reading accumulated history, even when cached. Each model request reads the conversation so far, so the token savings closely tracked fewer turns and provider calls.
