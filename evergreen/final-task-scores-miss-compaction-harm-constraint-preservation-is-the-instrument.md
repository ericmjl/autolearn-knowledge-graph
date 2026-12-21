---
type: "evergreen"
title: "Final task scores miss compaction harm; constraint preservation is the instrument"
created_at: "2026-12-09T15:15:04Z"
updated_at: "2026-12-21T11:10:03Z"
inputs: ["notes-on-benchmarks-are-surprisingly-compaction-friendly", "set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide", "compaction-erases-in-context-constraints-pinning-restores-them", "notes-on-compaction-as-epistemic-failure-how-agentic-llm-tools-fabricate-confirmed-results-from"]
provenance_urls: ["https://arxiv.org/html/2610.31778v1", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/html/2606.22528", "https://www.truefoundry.com/blog/trueforge-context-compaction-explained", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://pydantic.dev/docs/ai/capabilities/compaction/", "https://arxiv.org/abs/2607.13071"]
refutation_status: "untested"
answers_questions: ["What instrument can detect the quality harm that occurs in the steps after a context compaction, given that a judge audit scoring steps taken cannot see it?", "How do you validate a constraint-preservation judge that disagrees across model families, and what does compaction harm look like in production long-horizon sessions?"]
---

# Final task scores miss compaction harm; constraint preservation is the instrument

Agent synthesis

Final task scores miss the harm that compaction does; the instrument that catches it is constraint preservation, measured across compaction events. The mechanism is a mismatch between what the summary optimizes and what the score measures: the summary keeps the active task state and whatever the agent needs to finish, so a deliverable can still be produced after compaction while the standing rules that bind the behavior are dropped silently and never restated, compounding with each compaction.

According to [[notes-on-benchmarks-are-surprisingly-compaction-friendly|the compaction-benchmark source]], this mismatch is structural. Benchmarks fix the objective and give the agent a persistent filesystem, so the agent re-reads its own artifacts after compaction and most of what the summary discarded is recoverable; the constraints that exist nowhere else are not. The numbers are sharp: at the first ProgramBench compaction, about one of the three anti-cheating rules is already gone; that grows from 0.92 categories at the first compaction to 2.65 by the 30th. Across 44 real SWE-chat sessions, 81% of extracted user constraints survive, but process instructions are lost 35.9% of the time while feature requirements, the largest category, are lost 6.2%; scope exclusions are lost 36.8%, and a second judge from another model family flips the middle order while confirming the spread. Per-model loss differs too: GPT-5.3-Codex drops 2.73 of 3 rule categories per compaction and all three in 80% of events, while Claude Opus 4.6 drops 0.51 and never loses all three. The threshold is not the lever: sweeping 160K to 380K tokens leaves the 1M-context models flat on task performance, and no compaction strategy reliably beats default self-summarization, with discarding-more strategies costing some models up to 20 points.

According to [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|the threshold note]], the threshold should be set by task type and the tail kept verbatim rather than a wide digest, because the harm concentrates at the discontinuity, not in the width. That guidance optimizes the window but cannot supply the measurement: a summary can keep the tail verbatim and still drop a standing rule, and the final task score stays flat while the behavior slips. The synthesis is to treat the score as the artifact check, not the compliance check. Score long-horizon agents on constraint preservation across the compaction events, move the process-compliance check to the boundary where decay happens, and test tasks whose rules cannot be recovered from the filesystem: a deliverable that survives is not evidence that the rules did. According to [[compaction-erases-in-context-constraints-pinning-restores-them|the pinning note]], the complementary fix is to pin non-negotiable constraints as state the compactor cannot rewrite, so the summary can no longer discard them. A flat benchmark score plus green tests is not the gate that matters; preservation is.

## Where it comes from

- [[notes-on-benchmarks-are-surprisingly-compaction-friendly|Benchmarks Are Surprisingly Compaction-Friendly]]
- [[notes-on-compaction-as-epistemic-failure-how-agentic-llm-tools-fabricate-confirmed-results-from|Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes]]

## What this builds on

- [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]]
- [[compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]]
