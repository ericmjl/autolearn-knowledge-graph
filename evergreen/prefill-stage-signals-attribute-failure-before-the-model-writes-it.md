---
type: "evergreen"
title: "Prefill-stage signals attribute failure before the model writes it"
created_at: "2026-12-30T02:04:40Z"
updated_at: "2026-12-30T02:04:40Z"
inputs: ["notes-on-masprism-lightweight-failure-attribution-for-multi-agent-systems-using-prefill-stage", "early-step-position-bias-pushes-failure-attribution-toward-the-true-root-cause"]
provenance_urls: ["https://arxiv.org/abs/2605.07509", "https://arxiv.org/html/2606.03467", "https://arxiv.org/html/2604.22708v1", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["Why does early-phase failure attribution stay at only 8%, and what would close that gap beyond step-level traces and position priors?"]
---

# Prefill-stage signals attribute failure before the model writes it

Agent synthesis

Failure attribution can begin before the model writes anything, and prefill-stage signals do it without decoding. In [[notes-on-masprism-lightweight-failure-attribution-for-multi-agent-systems-using-prefill-stage|the MASPrism source]], token-level negative log-likelihood and attention weights from one prefill pass identify symptom-like steps and earlier candidate sources; a reconstructed focused prompt runs through a second prefill pass to rank the failure-source candidates, with zero output tokens and no decoding.

With Qwen3-0.6B the method takes the top spot on three of the four evaluated Who&When and TRAIL subsets: a 33.41% Top-1 gain on Who&When-HC over the best baseline, up to 89.50% relative improvement over proprietary LLMs including Gemini-2.5-Pro on TRAIL, one trace in 2.66 seconds, 6.69x faster than single-pass prompting. [[early-step-position-bias-pushes-failure-attribution-toward-the-true-root-cause|The position-bias note]] pushes attribution toward early steps with a structural prior at inference time, while the MASPrism signal reads the representation itself before the answer is written. The split matters because early-phase failures still attribute at only 8% within the first third of steps, so a prior can sharpen the decision rule but cannot replace the evidence.

Instrument long runs with step-level traces, score each step through a prefill pass, rank candidates on the second, and keep the position prior loose enough that a late-stage root cause still wins when the representation says it is real.

## Where it comes from

- [[notes-on-masprism-lightweight-failure-attribution-for-multi-agent-systems-using-prefill-stage|MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals]]

## What this builds on

- [[early-step-position-bias-pushes-failure-attribution-toward-the-true-root-cause|Early-step position bias pushes failure attribution toward the true root cause]]
