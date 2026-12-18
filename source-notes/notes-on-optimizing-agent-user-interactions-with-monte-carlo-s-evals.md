---
type: "source-note"
title: "Notes on: Optimizing Agent-user Interactions With Monte Carlo's Evals"
raw: "optimizing-agent-user-interactions-with-monte-carlo-s-evals"
url: "https://montecarlo.ai/blog-optimizing-agents-through-evals"
created_at: "2026-12-18T15:02:58Z"
updated_at: "2026-12-18T15:02:58Z"
---

# Notes on: Optimizing Agent-user Interactions With Monte Carlo's Evals

- Source: [[optimizing-agent-user-interactions-with-monte-carlo-s-evals]]
- Link: <https://montecarlo.ai/blog-optimizing-agents-through-evals>

## What it says

Monte Carlo describes conversation-level evals for production agents. Grading individual LLM spans misses what happens across a multi-turn exchange. With Entire-conversation evaluation, whole multi-turn transcripts score against built-in templates (task completion, helpfulness, clarity, prompt adherence). A Satisfaction preset scores every conversation 1-5 with a defined rubric, anchors, and bias guardrails, making measured conversation quality a default feature rather than a hand-built eval.

## Claims drawn from this source

- **Span-level grading misses whole-conversation quality.** Grading each LLM call on its own can tell you every response was technically fine and still miss the fact that the interaction, taken as a whole, did not play out as intended.
- **Conversation-level eval criteria.** Whole conversations can be graded against criteria like whether the agent actually completed the task, whether its answer was relevant and helpful, whether it stayed on topic, or whether the user ended up frustrated.
- **Entire-conversation evaluation.** Agent Evaluation Monitors can score a full multi-turn transcript as a whole, not just individual spans, using built-in templates like task completion, helpfulness, clarity, and prompt adherence.
- **Built-in satisfaction score.** A Satisfaction preset scores every conversation 1-5 (5 = composed and constructive, 1 = extreme frustration) with a defined rubric, scoring anchors, and bias guardrails, so you no longer have to write that eval yourself.
- **Evaluation inline on the conversation page.** Frustration score, task completion, and other eval results show directly on the conversation itself, so you can scan a conversation's quality without leaving the page, and alerts surface the low-scored conversations that triggered them.
- **Clusters and accountability.** A Clusters panel automatically groups a workflow's conversations into named topics, each with a description and share of traffic, and the conversation detail page resolves the customer account from trace metadata automatically.
- **Hand-built eval became a default.** Several teams at Monte Carlo independently hand-built their own satisfaction eval before it became a default feature, which motivated making it available to all customers.
