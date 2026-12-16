---
type: "evergreen"
title: "Cut the candidate surface before the readout layer commits"
created_at: "2026-12-16T03:13:03Z"
updated_at: "2026-12-16T03:13:03Z"
inputs: ["notes-on-tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but", "tool-selection-is-a-selectivity-problem-not-a-coverage-problem"]
provenance_urls: ["https://codex.danielvaughan.com/2026/07/04/tool-selection-failures-llm-agents-readout-bottleneck-codex-cli-minimal-tool-filtering-enabled-tools/", "https://iclr-blogposts.github.io/2026/blog/2026/bits-over-random/", "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/", "https://www.anthropic.com/research/advanced-tool-use", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does the selectivity collapse boundary (lambda) apply when agents pick tools across multi-step plans rather than single-turn selection?"]
---

# Cut the candidate surface before the readout layer commits

Agent synthesis

Cut the candidate surface before the readout layer commits: the gold tool is usually the most-attended segment in a real failure and still gets mis-committed at output, so fewer candidates at decision time beats better descriptions. In [[notes-on-tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but|the readout-bottleneck source]], Chen's attention-segment analysis across ten 3 to 32B models on 198 Berkeley Function Calling Leaderboard failures finds the gold tool most-attended 80% of the time against a 21% random baseline, and gold tools under-attended in only 10% of failures. Input-side prompt engineering recovers at most 23% of failures; readout-side interventions (attention-logit bias, residual-stream steering) recover 59 to 91%, overlapping with Jaccard 0.865. A training-free confidence-gated selector with per-segment attention closes 11.9 points on BFCL and 14.9 points on Seal-Tools at roughly 15ms overhead against 226 to 283ms generation, with the effect concentrated in the final quarter of transformer layers.

In [[tool-selection-is-a-selectivity-problem-not-a-coverage-problem|the selectivity note]], the failure is a ratio: lambda (displayed tools x relevant items / pool) at 3 to 5 marks the collapse zone where even a perfect selector scores about 0.02 bits over chance. The mechanism sharpens the view: the model attends correctly but fails at the logit level, so candidate count, not description quality, sets the ceiling. In [[notes-on-tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but|the readout-bottleneck source]], causal minimal tool filtering cuts visible tools from 100 to 1 per step across 102 tasks, four backends and 2,448 runs, with ~90% lower token usage versus all-tools exposure, and still matches the strongest causal baseline by exposing the minimal next-step frontier instead of the most relevant tools.

The boundary is per-step, not a single-turn property. An agent re-faces it at every step of the plan, and the frontier must be re-derived per step from precondition-effect contracts, since a related-but-premature tool is exactly the plausible distractor that drives the collision. The confidence-gated selector does not transfer to multi-turn scenarios, where readout dynamics change, and hard name-forcing drops argument scores 19.1 points below free generation, so name-level control is not a substitute for per-step candidate reduction. Audit the surface, filter per server, defer schemas behind tool search, gate destructive tools, and re-apply the filter at every step of the plan.

## Where it comes from

- [[notes-on-tool-selection-failures-and-the-readout-bottleneck-why-your-agent-sees-the-right-tool-but|Tool-Selection Failures and the Readout Bottleneck: Why Your Agent Sees the Right Tool but Picks the Wrong One — and How Codex CLI’s Filtering Stack Closes the Gap]]

## What this builds on

- [[tool-selection-is-a-selectivity-problem-not-a-coverage-problem|Tool selection is a selectivity problem, not a coverage problem]]
