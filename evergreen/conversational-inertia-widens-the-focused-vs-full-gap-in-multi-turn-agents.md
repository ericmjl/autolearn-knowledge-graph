---
type: "evergreen"
title: "Conversational inertia widens the focused-vs-full gap in multi-turn agents"
created_at: "2026-12-07T14:05:35Z"
updated_at: "2026-12-07T14:06:17Z"
inputs: ["notes-on-mitigating-conversational-inertia-in-multi-turn-agents", "the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal"]
provenance_urls: ["https://arxiv.org/html/2602.03664v2", "https://www.trychroma.com/research/context-rot", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the focused-vs-full prompt gap measurement hold up for multi-turn agentic conversations, where the 'full' input is a growing trace rather than a static document?"]
links: [{"to": "the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal", "rel": "extends", "why": "Note A builds on the focused-vs-full gap metric from Note B by adding a multi-turn mechanism (conversational inertia) and new interventions."}]
---

# Conversational inertia widens the focused-vs-full gap in multi-turn agents

Agent synthesis

In multi-turn agents, longer context does not just add information, it amplifies conversational inertia, so the focused-vs-full prompt gap measured on a static prompt understates what an agent hits on a growing trace. In [[notes-on-mitigating-conversational-inertia-in-multi-turn-agents|the new source note]], the attention analysis across eight agentic environments and one deep research scenario finds that attention to previous assistant outputs grows monotonically with context length while attention to user inputs and to system prompts stays flat or fades, so the model mimics its own past actions instead of responding to the current state. For identical states, actions built from long contexts carry stronger diagonal attention than actions built from short ones, which is why a task that sits near-perfectly on a short window collapses as the trace grows.

That is the same failure class [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|the focused-vs-full gap note]] measures, but driven by inertia rather than by raw length. The gap is per-turn, not a one-shot window size. Clip-context management makes the correction at inference time: periodically clearing history to a short retention window, the method lifts the average across eight environments to 68.9% on Qwen3-8B against 64.9% for sliding windows and 54.4% for long context, and it stays KV-cache compatible. The gain comes from breaking inertia rather than from summaries, since clip-12to6 matches summary-12to6 without any summary model.

Context Preference Learning pushes the same lever at training time: a DPO-based LoRA fine-tuning on short-versus-long preference pairs, touching only 0.4% of parameters, cuts diagonal inertia by 11% on Qwen3-8B and adds about 4% performance across all context management methods, with the largest gains exactly where inertia is highest (14.5% reduction under long context). Measure each agent's context budget against the focused-vs-full gap per turn, clear history on a cadence rather than raising the window, and use preference learning to resist the diagonal habit; a window that never collapses the gap measures nothing.

## Where it comes from

- [[notes-on-mitigating-conversational-inertia-in-multi-turn-agents|Mitigating Conversational Inertia in Multi-Turn Agents]]

## What this builds on

- [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|The focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]

## How it relates

- Extends [[the-focused-vs-full-prompt-gap-is-the-metric-that-tells-you-which-tokens-carry-signal|The focused-vs-full prompt gap is the metric that tells you which tokens carry signal]]: Note A builds on the focused-vs-full gap metric from Note B by adding a multi-turn mechanism (conversational inertia) and new interventions.
