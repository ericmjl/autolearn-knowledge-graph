---
type: "source-note"
title: "Notes on: Context compaction and why long agent sessions degrade"
raw: "context-compaction-and-why-long-agent-sessions-degrade"
url: "https://harnesslab.co/blog/context-compaction/"
created_at: "2026-12-28T05:01:41Z"
updated_at: "2026-12-28T05:01:41Z"
---

# Notes on: Context compaction and why long agent sessions degrade

- Source: [[context-compaction-and-why-long-agent-sessions-degrade]]
- Link: <https://harnesslab.co/blog/context-compaction/>

## What it says

The source compares nine harnesses (Claude Code, Codex, OpenHands, Aider, Goose, Deep Agents, Cursor, LangChain, OpenAI Agents SDK) on when they trigger compaction, what each one keeps, and how a careless cut breaks a tool call. Every harness triggers on size, but measures it differently: tokens, a share of the window, or a count of events or messages. It frames compaction as a governance problem: context rot degrades accuracy as input grows, and governance decay shows violations rising from 0% in full context to 30-59% after compaction unless the policy is kept outside the summary. Masking old tool outputs beats summarizing for cost and often quality, and hybrid schemes summarize only after larger batches.

## Claims drawn from this source

- **Every harness triggers compaction on size, but measures it differently.** Token counts, a share of the window, or a count of events or messages; defaults come from code or docs read on 2026-11-15 and change between versions.
- **Context rot degrades accuracy as input grows.** Liu et al. found performance highest at the beginning or end of input and degraded in the middle; Chroma tested 18 models and found performance degrades as input length increases.
- **Compaction trades one risk for another.** A June 2026 study found violations at 0% with policy in full context and 30% after compaction (59% for some models); when the summary kept the policy, violations stayed at 0%, but when it dropped it, they reached 38%.
- **Governance decay compounds across rounds.** Violations rose from 0% to 78% across four rounds of compaction, and pinning the policy outside the summary restored 0%.
- **Summaries can hide stop signals.** In a SWE-bench Verified study, LLM summarization ran agents longer (Gemini 2.5 Flash averaged 52 turns, about 15% more than masking).
- **Cheaper cuts come before summarization.** Capping big results, clearing old tool results, then summarizing last; Anthropic's API clears oldest tool results first by default at 100,000 input tokens and keeps the 3 most recent tool uses.
- **Masking often matches or beats summarization on cost and quality.** JetBrains Research found both managed strategies cut cost by over 50% versus the unmanaged agent; on Qwen3-Coder 480B, hybrid masking-plus-summary cut cost 7% against masking alone and 11% against summarization alone.
- **Harness rules belong outside the summary.** Standing rules belong in instruction files the harness reloads; Claude Code auto-compacts at the model limit or an explicit token count (100K-1M), Codex compacts after a final response, Deep Agents lets the model compact on demand, and Cursor trains its Composer model to self-summarize at a fixed token trigger.
