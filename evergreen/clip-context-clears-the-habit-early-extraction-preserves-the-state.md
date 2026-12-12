---
type: "evergreen"
title: "Clip-context clears the habit; early extraction preserves the state"
created_at: "2026-12-12T07:17:00Z"
updated_at: "2026-12-12T07:17:00Z"
inputs: ["notes-on-mimo-code-scaling-coding-agents-to-long-horizon-tasks", "conversational-inertia-widens-the-focused-vs-full-gap-in-multi-turn-agents"]
provenance_urls: ["https://mimo.xiaomi.com/blog/mimo-code-long-horizon", "https://arxiv.org/html/2602.03664v2", "https://www.trychroma.com/research/context-rot", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does conversational inertia change when the context trace includes large tool outputs rather than just assistant text, and does clip-context management still help?"]
---

# Clip-context clears the habit; early extraction preserves the state

Agent synthesis

Long-horizon traces fill with tool output faster than the model can absorb it, and clip-context clearing fixes only the symptom on that trace. In [[conversational-inertia-widens-the-focused-vs-full-gap-in-multi-turn-agents|the sampled inertia note]], attention to previous assistant outputs grows monotonically with context length while attention to user inputs and system prompts stays flat or fades, so a task that scores near-perfectly on a short window collapses as the trace grows. The focused-vs-full gap is per-turn, not a one-shot window size. Clip-context management, a periodic clear to a short retention window, lifts the average across eight environments to 68.9% on Qwen3-8B against 64.9% for sliding windows and 54.4% for long context.

The state-side answer comes from [[notes-on-mimo-code-scaling-coding-agents-to-long-horizon-tasks|the MiMo Code source]]: the runtime dispatches an independent writer subagent at roughly 20%, 45%, and 70% of the budget, which reads the conversation so far and writes an 11-field structured checkpoint to disk. Checkpoints fire early because model capability and extraction reliability degrade near the window limit and extraction itself needs room. The main agent never writes its own memory, because one debugging model that also maintains a structured log does both worse. A rebuild near the limit cuts the window, opens a new one, and reconstructs working context from the persisted files, within roughly 65K tokens.

The synthesis is that clearing and extraction are complementary. Clip-context breaks the diagonal-attention habit that makes a long trace mimic itself; it does not preserve the task state beyond the window. Early extraction preserves the task state; it does not fix the per-turn reflex that pulls attention toward the model's own past outputs. A cleared window with no re-seed loses the task, while an extracted state with no retention rule lets attention rot inside each window. The operational evidence is a double-blind A/B over 1,213 pairs in real developer projects, in which MiMo Code's margin widens past 65% once tasks exceed 200 execution steps, exactly the regime where a plainly clipped window either discards or bloats.

For the reader: clear on a cadence, extract state early into a single-writer file set, and rebuild from those files instead of from a summary. A window that never collapses the habit and never preserves the state measures nothing, and the two levers together attack the same tool-output-heavy failure from opposite ends.

## Where it comes from

- [[notes-on-mimo-code-scaling-coding-agents-to-long-horizon-tasks|MiMo Code: Scaling Coding Agents to Long-Horizon Tasks]]

## What this builds on

- [[conversational-inertia-widens-the-focused-vs-full-gap-in-multi-turn-agents|Conversational inertia widens the focused-vs-full gap in multi-turn agents]]
