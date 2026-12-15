---
type: "source-note"
title: "Notes on: WildClawBench: A Benchmark for Real-World, Long-Horizon Agent Evaluation"
raw: "wildclawbench-a-benchmark-for-real-world-long-horizon-agent-evaluation"
url: "https://arxiv.org/html/2605.10912"
created_at: "2026-12-15T19:03:23Z"
updated_at: "2026-12-15T19:03:23Z"
---

# Notes on: WildClawBench: A Benchmark for Real-World, Long-Horizon Agent Evaluation

- Source: [[wildclawbench-a-benchmark-for-real-world-long-horizon-agent-evaluation]]
- Link: <https://arxiv.org/html/2605.10912>

## What it says

WildClawBench builds native-runtime long-horizon agent evaluation: 60 human-authored bilingual, multimodal tasks run inside Docker containers hosting real CLI harnesses (OpenClaw, Claude Code, Codex, Hermes Agent), with ground-truth data mounted only after the agent exits. Grading mixes deterministic rule checks, environment-state auditing of side effects, and an LLM/VLM judge for semantic checks. Across 19 frontier models the best (Claude Opus 4.7, 62.2%) leaves every other model below 60%, and harness choice alone shifts a model by up to 18 points.

## Claims drawn from this source

- **WildClawBench runs agents inside the real CLI harness, not a synthetic sandbox.** Each task runs in an isolated Docker container hosting OpenClaw, Claude Code, Codex, or Hermes Agent with access to real tools such as shells, web browsers, file systems, email clients, and extensible skills rather than mock-service APIs.
- **Tasks average roughly 8 minutes wall-clock and 20+ tool calls.** The 60 human-authored bilingual tasks span six categories with per-task budgets of 300 to 1200 seconds (mean 881s); on Claude Opus 4.6 the average wall-clock runtime is 8.5 minutes and 26 tool calls per task.
- **Grading is hybrid, mixing deterministic checks with semantic judgment.** Rule-based checks verify artifacts and patterns, environment-state auditing confirms side effects via instrumented-service audit logs, and an LLM/VLM judge (GPT 5.4) scores outputs that exact matching cannot capture; grading-only assets enter the container only after the agent exits.
- **The best frontier model clears only 62.2% and sits far from saturation.** Across 19 frontier models under OpenClaw, Claude Opus 4.7 reaches 62.2% overall while every other model stays below 60%; scores span a 43-point range from 19.3% to 62.2%.
- **Harness choice alone can shift a model by up to 18 points.** MiMo V2 Pro swings 18 points between Claude Code and Hermes Agent; harness choice changes both score and efficiency, since control-loop design, tool schemas, and context management all shape how a trajectory yields a gradeable artifact.
- **More reasoning compute does not buy completion in agentic settings.** Moving GPT 5.4 from low to medium thinking improves the score only marginally (50.40% to 52.63%), while high thinking drops it to 45.02% with a rise in timeout failures from 6 to 15 tasks.
- **Skill augmentation helps, unevenly.** Adding category-selected skills lifts GPT 5.4 overall by 5.2 points with a +22.4 jump on Code Intelligence, and every model improves on Code Intelligence and Creative Synthesis from added skills.
- **Multimodal tasks trail pure text, and cost varies wildly.** GPT 5.4 scores 40.2% multimodal vs 58.0% pure-text, and Claude Opus 4.7 scores 58.5% vs 65.0%; Claude Opus 4.7 reaches 62.2% at $1.29 per task while GPT 5.5 reaches 58.2% at $0.63 and DeepSeek V4 Pro reaches 43.7% at $0.20.
