---
type: "source-note"
title: "Notes on: Harness affects cost more than correctness"
raw: "harness-affects-cost-more-than-correctness"
url: "https://arena.ai/blog/coding-agents-harness-tax"
created_at: "2026-12-06T14:05:35Z"
updated_at: "2026-12-06T14:05:35Z"
---

# Notes on: Harness affects cost more than correctness

- Source: [[harness-affects-cost-more-than-correctness]]
- Link: <https://arena.ai/blog/coding-agents-harness-tax>

## What it says

A study of 21 model-harness pairs across seven models and three harnesses (Claude Code, Codex CLI, Pi) on SWE-bench Lite and Terminal-Bench 2.0. The study compares harness choice effects on task success and cost, sealing SWE-bench Lite from external network access, and finds that harness choice barely moves success rate but shifts cost sharply, that a minimal toolset harness stays competitive, and that models often perform better outside their provider's harness.

## Claims drawn from this source

- **Harness choice barely moves success rate but shifts cost sharply.** Across shared models, the average harness effect on success rate stays within ±2% on SWE-bench Lite and within about ±5% on Terminal-Bench 2.0, using geometric means of cost ratios.
- **Claude Code costs about twice as much as Pi on the same model.** Claude Fable 5 solves 97.8% of attempts in Claude Code versus 96.7% in Codex and 96.7% in Pi on SWE-bench Lite, yet Claude Code costs $1.33 per attempt versus $0.67 for Pi, about 1.1 points of success for roughly double the cost.
- **The cost gap extends across shared models and benchmarks.** Across shared models, Claude Code costs about 2.0× as much as Pi and 1.6× as much as Codex on SWE-bench Lite, and 1.5× as much as Pi on Terminal-Bench 2.0.
- **Pi is a minimal harness that stays Pareto-competitive.** Pi provides just four tools (read, write, edit, bash) and reaches the Pareto frontier on both benchmarks, with similar turn counts to Claude Code at substantially lower cost; Fable 5 averages 15.4 turns in Pi and 15.3 in Claude Code per attempt.
- **The harness tax begins with the first model call.** Across all seven models, Claude Code mean initial context is over 10× Pi's, with longer instructions and larger tool schemas.
- **Models often perform better outside their provider's harness.** Across the six Anthropic and OpenAI models and both benchmarks, an alternative harness achieves the highest observed success rate in nine of twelve comparisons, including Sonnet 4.6 at 68.9% in Codex versus 66.7% in Claude Code and GPT-5.6 Sol at 83.3% in Pi versus 78.9% in Codex on Terminal-Bench 2.0.
- **SWE-bench Lite is scored with the network sealed.** The study blocks external network access from all task containers, disables the default web tools in Claude Code and Codex, and rejects hosted tool declarations at the API request level.
