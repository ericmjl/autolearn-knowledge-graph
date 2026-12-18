---
type: "evergreen"
title: "Whole-conversation evals catch the frustration that span-level checks miss"
created_at: "2026-12-18T15:13:04Z"
updated_at: "2026-12-18T15:13:04Z"
inputs: ["notes-on-optimizing-agent-user-interactions-with-monte-carlo-s-evals", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes", "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits"]
provenance_urls: ["https://montecarlo.ai/blog-optimizing-agents-through-evals", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does an eval that scores the full interaction look like in practice, and how does it catch a plausible shortcut before it ships?"]
---

# Whole-conversation evals catch the frustration that span-level checks miss

Agent synthesis

Whole-conversation evals catch the frustration and failed tasks that per-span checks miss, because a user who re-explains three times or pushes back on a wrong answer only surfaces when the whole exchange is scored. In [[notes-on-optimizing-agent-user-interactions-with-monte-carlo-s-evals|the Monte Carlo source]], Agent Evaluation Monitors score a full multi-turn transcript as a whole, not just individual spans, using built-in templates for task completion, helpfulness, clarity, and prompt adherence. Scoring the final database state over k identical episodes, per [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|the pass^k note]], still misses whether the user felt heard.

The mechanism is whole-transcript scoring. A per-span eval grades each call as a self-contained unit, so every response can score technically fine while the interaction never played out as intended. A Satisfaction preset scores every conversation 1-5 (5 = composed and constructive, 1 = extreme frustration) with a defined rubric, anchors, and bias guardrails. The results display inline on the conversation page, the breached conversations surface on the alert, and a Clusters panel groups a workflow's conversations into named topics with a share of traffic. A customer account resolves automatically from trace metadata so the same page scopes quality and debugging to a real customer.

[[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|The public-eval-headlines note]] gives the aggregate-side version: average pass rate hides pass^k tails, grader noise, and single-shot limits, and a public score stays a shortlist screen rather than a capability verdict. Whole-conversation scoring closes the loop on the user side. Where reliability-aware suites report pass^k next to the average, conversation-level evals report whether the user came out satisfied. Together, a trustworthy score needs both the repeat-attempt number and the user-experience number (see: [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|reliability-aware evals score pass^k and end-state outcomes]]).

Score whole transcripts with task-completion and satisfaction templates, keep the score inline on the conversation, and read the alert samples before trusting a green per-call light.

## Where it comes from

- [[notes-on-optimizing-agent-user-interactions-with-monte-carlo-s-evals|Optimizing Agent-user Interactions With Monte Carlo's Evals]]

## What this builds on

- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]
- [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]
