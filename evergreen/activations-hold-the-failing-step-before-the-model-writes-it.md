---
type: "evergreen"
title: "Activations hold the failing step before the model writes it"
created_at: "2026-12-28T03:07:54Z"
updated_at: "2026-12-28T03:07:54Z"
inputs: ["notes-on-a-mechanistic-study-of-automated-failure-attribution-in-llm-based-agentic-systems", "early-step-position-bias-pushes-failure-attribution-toward-the-true-root-cause"]
provenance_urls: ["https://www.alphaxiv.org/abs/2610.28811", "https://arxiv.org/html/2606.03467", "https://arxiv.org/html/2604.22708v1", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["Does the early-step position bias still hold for long-horizon tool-using multi-agent trajectories beyond Who&When?"]
---

# Activations hold the failing step before the model writes it

Agent synthesis

The failing step is decodable in frozen-model activations before the model writes any answer. In [[notes-on-a-mechanistic-study-of-automated-failure-attribution-in-llm-based-agentic-systems|the mechanistic study]], a linear probe trained on the hidden representations at the final token of every step scores whether that step caused the failure, and on Qwen 2.5 0.5B Algo it reaches 36.51% step accuracy against 23.81% for the best prompting baseline. Grafting writes the decodable signal into the output at 38.10%, routing locator-head votes into writer heads at the final token with no ground-truth label at inference time.

At inference the same call gets made with a different lever: a linearly decaying position prior pushes attribution toward early steps. The prior ranks the true root cause above Step-by-Step by 9.52% on the Algo subset and over 200% on the Hand-Crafted subset of Who&When, at 0.61 seconds per trajectory with no text generation at inference. It matters most on Algo, whose regular flow favors position-based hints; removing multi-scale differencing hurts most on the 29-step Craft subset, whose interactions run longer-range.

Two tools, one shared fact: the failure is visible in the system before the model announces it. The prior edits the decision rule at inference; the probe reads the representation itself, at the cost of labeled training transcripts for head selection. [[early-step-position-bias-pushes-failure-attribution-toward-the-true-root-cause|The position-bias evergreen]] rests on Who&When, and [[notes-on-a-mechanistic-study-of-automated-failure-attribution-in-llm-based-agentic-systems|the mechanistic study]] rests on Who&When too, seven open-weight models on two subsets with no controls that remove or replace locator or writer heads. Neither route has evidence on long-horizon tool-using trajectories beyond that benchmark, where traces run longer and step-level signals are rarer.

Instrument long-horizon agent runs with step-level traces, score every step, and read the final-token representations instead of trusting the model's written answer. Keep the position prior loose enough that a late-stage root cause still wins when the representation says it is real, and re-verify the probe's step prediction against a replayable environment before treating it as the cause.

## Where it comes from

- [[notes-on-a-mechanistic-study-of-automated-failure-attribution-in-llm-based-agentic-systems|A Mechanistic Study of Automated Failure Attribution in LLM-based Agentic Systems]]

## What this builds on

- [[early-step-position-bias-pushes-failure-attribution-toward-the-true-root-cause|Early-step position bias pushes failure attribution toward the true root cause]]
