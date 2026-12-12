---
type: "evergreen"
title: "On a long window, compaction moves into the model"
created_at: "2026-12-12T11:19:20Z"
updated_at: "2026-12-12T11:19:20Z"
inputs: ["notes-on-ctxagent-self-controlled-context-management-of-llm-agents", "proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger"]
provenance_urls: ["https://arxiv.org/html/2610.34425", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the proactive selective compaction policy learned on SWE-Bench Verified at 32K transfer to a larger window (a 200K+ context), or must the trigger be re-learned per model and window?"]
---

# On a long window, compaction moves into the model

Agent synthesis

A long window stops being the tuned variable; compaction moves into the model. In [[notes-on-ctxagent-self-controlled-context-management-of-llm-agents|the CTXAgent source]], seven frontier models receive the same pair of context tools and one paragraph of guidance, and the engine never acts on the review hint. The strongest models compact at 50-80k tokens, around a third of the occupancy where Claude Code or Codex would cut, keep live context mostly below 100k on sessions of 35-212 turns, and hold their scores.

The win is model-dependent, not window-dependent. Opus 5.5 matches Claude Code success at 34% lower cost than its explicit 200k-window configuration and 49% lower than its default, while GPT-6.1 Sol gains less consistently over Codex, Sonnet acts in one session of three, and Haiku and Muse Wonder never compact at all. The mechanism from [[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|the sampled compaction evergreen]] is a trained trigger plus selective span compression at 32K. A large window flips the requirement: a model that manages its context well is enough, and the trigger needs no training at all.

The durable rule is to push the trigger into the model, keep a threshold harness as backstop, and only credit the gain for a model that compacts reliably. A 200k window still cuts at 145-168k and re-sends the whole prefix on every request; the self-managed arm writes one 1-2k-token hand-off per task boundary instead. Cache invalidation is the hidden cost: every rewrite invalidates the prefix from the cut, so curate-heavy models can cancel the savings (Haiku nets 0.99), and over-compacting models can spend the win on output tokens (Sol 6.1 writes 5x Codex's output on the marathon). Measure per model whether the tools help (see: [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|compaction timing is a per-model measurement]]), keep the backstop, and do not trust a self-managed config on an unverified model.

## Where it comes from

- [[notes-on-ctxagent-self-controlled-context-management-of-llm-agents|CTXAgent Self-Controlled Context Management of LLM Agents]]

## What this builds on

- [[proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]]
- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]
