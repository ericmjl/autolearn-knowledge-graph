---
type: "evergreen"
title: "Spec rebuilding survives stateful tool use where raw context clearing collapses"
created_at: "2026-12-08T09:08:13Z"
updated_at: "2026-12-08T09:08:13Z"
inputs: ["notes-on-agentic-context-management-for-multi-turn-human-ai-conversations", "conversational-inertia-widens-the-focused-vs-full-gap-in-multi-turn-agents"]
provenance_urls: ["https://arxiv.org/abs/2611.00518", "https://arxiv.org/html/2602.03664v2", "https://www.trychroma.com/research/context-rot", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does clip-context management interact with multi-step tool-use traces where assistant outputs contain load-bearing tool results that cannot be cleared without breaking state?"]
---

# Spec rebuilding survives stateful tool use where raw context clearing collapses

Agent synthesis

Raw context clearing clears too much when the trace is referential. A long trace fills the model with its own past outputs, so an early misreading of the user's intent persists after the user corrects it; clearing every assistant message breaks the pollution but also deletes drafts, decisions, and tool-call results that later turns refer back to. Rebuilding the context from a specification extracted from the user's messages alone keeps the task spec while dropping the assistant side, so it survives where clearing collapses.

The measurements come from [[notes-on-agentic-context-management-for-multi-turn-human-ai-conversations|the new source note]]. On Lost in Conversation, the rebuild method closes 55-84% of the gap between full context and assistant omission on three of four tasks and exceeds assistant omission on the fourth; a faithful summarizer over the same history does not reproduce the gain even with more compute. In stateful tool use, tau2-bench, assistant omission collapses to 0% on every model, while the rebuild method does not collapse, though it falls slightly behind full context. Reset removes injected pollution but is not span-selective: the gain comes from rebuilding the specification.

In [[conversational-inertia-widens-the-focused-vs-full-gap-in-multi-turn-agents|the sampled inertia note]], clip-context management lifts the average across eight environments to 68.9% on Qwen3-8B against 64.9% for sliding windows and 54.4% for long context, without a summary model, by clearing history on a cadence. That win assumes the assistant side is decoration, not state. The measured cases mark the boundary: raw clearing is a deletion strategy, lossy exactly when the trace carries drafts, decisions, and tool results that later turns depend on. The two methods are complements, not substitutes: clear the cold, non-referential tail, and rebuild the specification for the referential work.

Set the retention strategy by referential load, not by window size. Clear the cold tail, rebuild the spec from the user messages alone, and treat assistant omission as the wrong move for any trace that carries load-bearing tool results.

## Where it comes from

- [[notes-on-agentic-context-management-for-multi-turn-human-ai-conversations|Agentic Context Management for Multi-Turn Human-AI Conversations]]

## What this builds on

- [[conversational-inertia-widens-the-focused-vs-full-gap-in-multi-turn-agents|Conversational inertia widens the focused-vs-full gap in multi-turn agents]]
