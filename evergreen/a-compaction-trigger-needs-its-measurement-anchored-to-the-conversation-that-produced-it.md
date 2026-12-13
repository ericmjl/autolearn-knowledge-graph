---
type: "evergreen"
title: "A compaction trigger needs its measurement anchored to the conversation that produced it"
created_at: "2026-12-13T23:14:55Z"
updated_at: "2026-12-13T23:14:55Z"
inputs: ["notes-on-counting-the-prompt-the-model-actually-saw", "on-a-long-window-compaction-moves-into-the-model"]
provenance_urls: ["https://timetobuildbob.com/blog/counting-the-prompt-the-model-actually-saw/", "https://arxiv.org/html/2610.34425", "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams detect model drift in context-compaction behavior, i.e. when a model's compaction trigger stops firing after an update?"]
---

# A compaction trigger needs its measurement anchored to the conversation that produced it

Agent synthesis

A compaction trigger can misfire by reusing a number that belongs to a different conversation, not by misreading its threshold. In [[notes-on-counting-the-prompt-the-model-actually-saw|the measurement source]], a gptme trigger counted a local text estimate of the stored log while the provider counted the actual request, so a request behind a cache-read-heavy prefix could stay below the budget in the log while crossing it in the provider. The submitted fix measures against the provider's reported input, then stamps the number with an anchor: the stored-message count, a digest of the prefix's input-relevant structure, and the provider-qualified model identity. Cached input stays inside the count: 10 uncached tokens plus 800 cache reads plus 200 cache writes against a 1,000-token budget totals 1,010, and the stored text estimate alone would not trigger compaction. While the anchor matches, the counter adds a local estimate of the response and later messages, excluding UI-only status notes; a changed prefix or a new model invalidates the measurement, and the counter falls back to the local text estimate.

This fills the gap left by [[on-a-long-window-compaction-moves-into-the-model|the sampled long-window note]]. In that note, a long window pushes the trigger into the model and leaves only a harness backstop; that design holds only if the backstop's measurement still belongs to the current conversation, because an accurate baseline attached to the wrong conversation is worse than a rough estimate attached to the right one. A provider-side model swap is exactly the case the anchor catches: the requested model identity is part of the anchor, so a silent swap invalidates the reused number instead of riding past it. (see: [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|compaction timing is a per-model measurement]]).

Anchor the trigger to the current conversation: match the prefix before reusing a number, re-measure on a model or provider change, and treat an unanchored number as stale.

## Where it comes from

- [[notes-on-counting-the-prompt-the-model-actually-saw|Counting the Prompt the Model Actually Saw]]

## What this builds on

- [[on-a-long-window-compaction-moves-into-the-model|On a long window, compaction moves into the model]]
