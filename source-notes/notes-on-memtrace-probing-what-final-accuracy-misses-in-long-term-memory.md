---
type: "source-note"
title: "Notes on: MemTrace: Probing What Final Accuracy Misses in Long-Term Memory"
raw: "memtrace-probing-what-final-accuracy-misses-in-long-term-memory"
url: "https://arxiv.org/html/2606.17328"
created_at: "2026-12-21T05:03:54Z"
updated_at: "2026-12-21T05:03:54Z"
---

# Notes on: MemTrace: Probing What Final Accuracy Misses in Long-Term Memory

- Source: [[memtrace-probing-what-final-accuracy-misses-in-long-term-memory]]
- Link: <https://arxiv.org/html/2606.17328>

## What it says

MemTrace recasts long-term memory evaluation around the knowledge point, a single typed user fact, instead of pooling question rows. It probes each fact across memory age (sessions elapsed since first appearance), question type (current, earlier, or trajectory of change), and evidence condition (present, missing, or contradicted by a false premise), and evaluates 13 memory-system configurations across four paradigms. The headline result: systems with similar pooled accuracy fail differently, trajectory questions expose the weakest behavior, and the dominant bottleneck is evidence use rather than retrieval. When systems fail, the evidence was retrievable 10x more often than it was missing.

## Claims drawn from this source

- **Knowledge point is the unit of measurement.** MemTrace holds a single typed fact fixed and varies memory age, question type (current, historical, trajectory of change), and evidence condition (present, missing, or contradicted by a false premise), expanding 835 typed knowledge points from 20 users into 5,677 base probes, 15,422 question rows, and over 200,000 scored answers.
- **Pooled accuracy hides contrasting failures.** The 13 evaluated systems include long-context (Qwen3.5-35B, Gemini-3-Flash, GPT-5-nano), RAG (BM25, Text-emb-3-small, Qwen3-Emb, HippoRAG-v2), external-memory (Mem0, SimpleMem, REMem, AMem), and agentic-memory (MIRIX, Mem-T) configurations. Systems with similar pooled scores diverge on age, question type, and evidence behavior.
- **Long-context systems collapse on aged trajectory questions.** Qwen3.5-35B and GPT-5-nano reach 49.0% and 38.4% on fresh trajectory questions but fall to 6.7% and 6.5% when saturated (W7/W8), showing that recalled evidence does not organize a temporal update trace.
- **RAG leads current and historical but lags trajectory.** HippoRAG-v2 leads saturated current and historical questions (45.4% and 50.9%) and overall saturated Gist (36.5%), yet reaches only 13.4% on saturated trajectory questions; Mem-T leads saturated trajectory at 19.8%.
- **Safe abstention does not imply conflict resolution.** Mem0, AMem, and REMem are boundary-safe (99.3%, 97.4%, and 94.0% boundary abstention) but resolve conflict probes at only 14.6%, 20.1%, and 35.1%, mostly abstaining rather than fabricating (hallucination 2.7%, 1.1%, and 4.9%).
- **Evidence use, not reach, is the dominant bottleneck.** In a 300-probe reach/use replay, 21 probes are reach misses (7.0%), 220 are retriever-reached but unsolved (73.3%), and 59 are solved (19.7%). Across 13 configurations, P(U=0|R=1) ranges from 69.2% (HippoRAG-v2) to 88.2% (MIRIX).
- **Open-book oracle recovers most failures.** On 120 hard probes, gold evidence supplied directly lifts oracle Gist to 80-85% while production baselines stay between 0% and 33.8%; on retriever-reached but unsolved probes, all 13 systems recover to 80.4%-83.9%, a pooled lift of 81.8 percentage points over the 0% baseline.
