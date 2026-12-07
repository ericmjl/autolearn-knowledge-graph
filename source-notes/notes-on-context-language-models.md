---
type: "source-note"
title: "Notes on: Context Language Models"
raw: "context-language-models"
url: "https://arxiv.org/html/2609.37725"
created_at: "2026-12-07T02:03:17Z"
updated_at: "2026-12-07T02:03:17Z"
---

# Notes on: Context Language Models

- Source: [[context-language-models]]
- Link: <https://arxiv.org/html/2609.37725>

## What it says

Context Language Models (CLMs) treat the context as a file that the LM freely edits, instead of appending tokens under harness control. The LM mirrors its live context to storage, edits it with Bash commands, and the edits synchronize immediately to the context for the next turn. Zero-shot CLMs outperform harness-defined and action-based context-management baselines across long-horizon tasks from hundreds to thousands of turns, including coding, deep research, and up to 24-hour multi-repository agent swarms. The same shift from external harness control to intrinsic model behavior also enables in-context learning (steering by one sentence, evolving a skill document up to 35.9 points on ContextBench) and parametric learning (a success-gated efficiency advantage in stepwise GRPO raises Qwen3.5-9B from 28.8% to 42.5% on BrowseComp-Plus), and lets serving reuse cached states beyond the matching prefix to cut server-side compute by 35%.

## Claims drawn from this source

- **CLMs make context an artifact the LM edits directly.** The implementation mirrors the LM's live context as a directly editable file, gives the LM Bash access to edit it, and synchronizes each modification immediately to the context for the next turn. Formally, the LM computes the next context as an arbitrary function of the current context, c_{t+1}=f^{CLM}_{theta}(c_t), instead of appending tokens, while a standard LM appends: c_{t+1}=c_t + f^{LM}_{theta}(c_t).
- **Zero-shot CLMs beat harness-defined and action-based baselines at lower cost.** On BrowseComp-Plus with Qwen3.6-27B at a 32K context limit, CLMs score 59.4%, 11.4% higher than the strongest baseline (Codex-style summarization) with 21.5% fewer prefix-reuse FLOPs. On terminal coding, CLMs match Codex-style summarization on TerminalBench 2.1 with 29.5% fewer FLOPs and exceed it on TBLite (73.7% vs 67.0%) at 91% of the FLOPs.
- **CLMs beat Codex-style summarization on long-running software optimization.** On the 12-hour EdgeBench-10 subset, CLM reaches 44.6 using 179 prefix-reuse PFLOPs per trial versus 42.3 and 437 PFLOPs for summarization with Qwen3.6-27B; with Claude 4.6 Sonnet, CLM reaches 51.0 versus 42.3 for summarization. On a 24-hour six-repository agent-swarm task, CLM achieves 65% greater end-to-end speedup at the same compute.
- **A single sentence in the prompt changes the context-management policy.** Users can steer CLMs with one natural-language instruction appended to the task prompt, and the agent adapts its policy without any change to the harness or model parameters: triggering compaction at a specified context length, compacting around semantic sub-question boundaries, and backing up the context before compaction.
- **Skill evolution improves context management in context.** A standard skill-optimization loop evolves an in-context skill document that captures useful context-management procedures for future reuse, improving held-out accuracy on ContextBench by up to 35.9 points at lower compute.
- **RL with a success-gated efficiency advantage trains CLMs to be both correct and cheap.** Training Qwen3.5-9B on OpenResearcher improves BrowseComp-Plus from 28.8% to 42.5%, matching the trained summary harness while using 38.8% fewer prefix-reuse FLOPs per question.
- **Suffix Cache Reuse further cuts serving compute.** Suffix Cache Reuse reuses cached states of all surviving tokens beyond the matching prefix, preserving performance while reducing server-side compute by 35% relative to standard SGLang serving.
- **Editable context creates new safety risks.** Giving models write access to their live context creates new attack surfaces: editable context can become a channel through which prompt injections or self-generated instructions persist across turns, a failure mode already seen in compaction summaries.
