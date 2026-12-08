---
type: "source-note"
title: "Notes on: Agentic Context Management for Multi-Turn Human-AI Conversations"
raw: "agentic-context-management-for-multi-turn-human-ai-conversations"
url: "https://arxiv.org/abs/2611.00518"
created_at: "2026-12-08T09:03:01Z"
updated_at: "2026-12-08T09:03:01Z"
---

# Notes on: Agentic Context Management for Multi-Turn Human-AI Conversations

- Source: [[agentic-context-management-for-multi-turn-human-ai-conversations]]
- Link: <https://arxiv.org/abs/2611.00518>

## What it says

Multi-turn LLM agents degrade as conversations grow because the model's own earlier outputs stay in context and anchor later turns, so an early misreading of the user's intent can persist after the user corrects it. Assistant omission (AO) removes that pollution by dropping every assistant message, but it fails when the interaction is referential, since later turns refer back to drafts, decisions, and tool-call results that exist only in assistant turns. The authors propose Agentic Conversation Context Curation (AC3), a training-free method in which a separate analyzer consolidates the task specification from the user's messages alone, audits the assistant's prior outputs against it, and edits the context by appending the analysis or discarding the assistant side and rebuilding the context from the specification. Pollution is contagious: an analyzer that reads the assistant's reasoning while extracting the specification can do worse than doing nothing, and instructing it to ignore that reasoning does not close the gap, so assistant turns are excluded structurally.

## Claims drawn from this source

- **Context pollution anchors later turns on early misreads.** The model's own earlier outputs stay in context and anchor later turns, so an early misreading of the user's intent can persist after the user corrects it.
- **Assistant omission removes pollution but breaks on referential interaction.** AO drops every assistant message; it fails when interaction is referential, because later turns refer back to drafts, decisions, and tool-call results that exist only in assistant turns.
- **AC3 consolidates the task spec from user messages only.** A separate analyzer (1) consolidates the task specification from the user's messages alone, (2) audits the assistant's prior outputs against it, and (3) edits the context, either appending the analysis or discarding the assistant side and rebuilding the context from the specification.
- **Pollution is contagious in the analyzer.** An analyzer that sees the assistant's reasoning while extracting the specification can do worse than no intervention, and instructing it to ignore them did not close the gap, so the method excludes assistant turns structurally.
- **AC3 closes 55-84% of the full-vs-AO gap.** On Lost in Conversation, where AO is an oracle by construction, AC3 closes 55-84% of the gap between full context and AO on three of four tasks and exceeds AO on the fourth.
- **Faithful history summaries do not reproduce AC3's gain.** An LLM that faithfully summarizes the history does not reproduce the gain even with more compute.
- **WildChat judge prefers AC3, but the preference depends on the judge.** On real WildChat conversations, a GPT-5-mini judge prefers AC3's next turn over both full context and AO in every configuration of the main table; CollabLLM results are mixed.
- **AO collapses in stateful tool use, AC3 does not.** In stateful tool use (tau2-bench), AO collapses to 0% on every model; AC3 does not collapse, though it falls slightly behind full context.
- **Reset is not span-selective.** Detector studies show that Reset removes injected pollution but is not span-selective; the gain comes from rebuilding the specification.
