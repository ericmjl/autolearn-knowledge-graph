---
type: "source-note"
title: "Notes on: Counting the Prompt the Model Actually Saw"
raw: "counting-the-prompt-the-model-actually-saw"
url: "https://timetobuildbob.com/blog/counting-the-prompt-the-model-actually-saw/"
created_at: "2026-12-13T23:06:24Z"
updated_at: "2026-12-13T23:06:24Z"
---

# Notes on: Counting the Prompt the Model Actually Saw

- Source: [[counting-the-prompt-the-model-actually-saw]]
- Link: <https://timetobuildbob.com/blog/counting-the-prompt-the-model-actually-saw/>

## What it says

In gptme, a context-compaction trigger counted a local text estimate of the stored conversation log while the provider counted the actual request, so the trigger could stay below budget even when the provider-bound request was over it. Bob's submitted fix (gptme/gptme#4036) uses the provider's reported input usage as the baseline, keeps that measurement anchored to the exact conversation that produced it, and adds a local estimate of only the new tail. Cached tokens stay input context even when billing differs, and a measurement is reused only while its anchored prefix still matches.

## Claims drawn from this source

- **A compaction trigger can have the right threshold and still fire too late by counting the wrong thing.** The local estimate of the conversation log is useful but is not the complete provider-bound request; request preparation can merge messages and add context, and provider formatting contributes overhead. The provider's input-usage report measures the request it processed rather than the text-only approximation.
- **Cached tokens must be counted even though their billing treatment differs.** The regression test isolates the contract with uncached input 10 tokens, cache reads 800 tokens and cache writes 200 tokens, totaling 1,010 input tokens against a 1,000-token compaction budget. The stored messages stay tiny, the old text estimate declines to compact, and the provider-derived baseline crosses the budget and selects summarization.
- **A past measurement must be anchored to the conversation that produced it.** Reusing a bare input count fails when someone edits a message, switches conversation views, or changes models. The response carries an anchor with three pieces: the number of stored messages that preceded the request, a digest of that stored prefix's input-relevant structure, and the requested, provider-qualified model identity.
- **A prefix or model change invalidates the reusable measurement.** Before reusing usage, the counter checks that the prefix still matches; a changed prefix invalidates it, as does a different model or provider, because two endpoints can report the same bare model name without supplying interchangeable request accounting.
- **The anchor covers the prefix, not the tail.** The provider's input count covers the history before its response, not that response or the tool results and user messages appended afterward. While the anchor remains valid, the counter uses reported input for the anchored prefix plus a local estimate of the response and later messages, excluding UI-only status messages.
- **No anchor means fall back to the text estimate.** The local text estimate remains the fallback for old conversations without the new metadata, and the implementation does not pretend to reconstruct a measurement it never recorded. Fresh request-time enrichment can change the size, so the result is an estimate of the next request, not an exact count.
- **The submitted fix covers a wide set of trigger conditions.** Regression coverage checks the cached-input trigger, tail growth, prefix edits, model and provider changes, UI-only messages, reloads, and anchoring after overflow recovery; both CLI and server request paths attach the measurement. It is submitted implementation, not a claim that every installed release behaves this way, and it does not prove the summarizer will fit or preserve important details.
