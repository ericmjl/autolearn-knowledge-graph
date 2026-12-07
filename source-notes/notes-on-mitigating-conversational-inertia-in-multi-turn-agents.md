---
type: "source-note"
title: "Notes on: Mitigating Conversational Inertia in Multi-Turn Agents"
raw: "mitigating-conversational-inertia-in-multi-turn-agents"
url: "https://arxiv.org/html/2602.03664v2"
created_at: "2026-12-07T14:02:18Z"
updated_at: "2026-12-07T14:02:18Z"
---

# Notes on: Mitigating Conversational Inertia in Multi-Turn Agents

- Source: [[mitigating-conversational-inertia-in-multi-turn-agents]]
- Link: <https://arxiv.org/html/2602.03664v2>

## What it says

The authors of this paper identify conversational inertia, the tendency of multi-turn agents to mimic their own previous responses, as a cause of performance degradation that grows with conversation length rather than with context capacity. Their attention analysis shows the model attends diagonally to past assistant outputs, with diagonal attention growing monotonically as history grows while attention to user inputs stays stable. They then propose Context Preference Learning, which fine-tunes only 0.4% of parameters to prefer short-context actions over long-context actions, and a clip-context management scheme that periodically clears history to a short window. Across eight agentic environments and one deep research scenario, the combination reduces diagonal inertia by over 10% and lifts success rates by 4% or more against long and window baselines, while staying KV-cache efficient. The authors also find that gains from clip and summarization methods come mostly from reduced inertia, not from the generated summaries.

## Claims drawn from this source

- **Conversational inertia: multi-turn agents degrade as turns grow, not because of context capacity.** Models show strong diagonal attention to previous assistant responses, and this diagonal correspondence grows monotonically with context length while attention to user inputs stays stable, so degradation reflects imitation of self-generated content rather than a length ceiling.
- **Longer contexts produce more inertial actions at identical states.** For identical states, actions generated with longer input contexts exhibit stronger conversational inertia than those generated with shorter contexts, which lets the authors build long-versus-short preference pairs without environment rewards.
- **Context Preference Learning reduces diagonal inertia by 11% with 0.4% of parameters.** The DPO-based LoRA fine-tuning (rank 16, alpha 16, learning rate 5e-7) on short-context inputs over long-vs-short preference pairs reduces diagonal inertia by 11% on Qwen3-8B and improves performance by approximately 4% across all context management approaches.
- **Clip-context beats window and long context by breaking inertia, not by keeping more information.** Periodically clearing history to a short retention window reaches 68.9% average over eight environments on Qwen3-8B versus 64.9% for window and 54.4% for long context, with Clip achieving 4% success-rate improvement across all tested models and roughly W-times prefill speedup over sliding-window methods.
- **Diagonal-attention reduction is the driver of clip- and summary-context gains.** Clip-12to6 achieves comparable performance to Sum-12to6 while skipping LLM summarization, and the authors find that reduced inertia from clipping plays a major role in summarization methods' performance gains rather than the generated summaries themselves.
- **CPL helps most on long-context configurations.** Diagonal attention decreases by 14.5% for Long-context under CPL, compared to 11% for shorter Window and Clip methods, because Long-context starts from the highest inertia baseline and CPL brings it back toward comparable levels.
- **Attention to system prompts fades as history grows.** As context length increases, attention to system prompts decreases, causing models to rely more heavily on few-shot imitation of interaction history rather than following task-specific instructions.
