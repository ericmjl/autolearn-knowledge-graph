---
type: "source-note"
title: "Notes on: Multi-Hop RAG: When Decomposing Questions Beats Retrieving Once · Groundy"
raw: "multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy"
url: "https://groundy.com/articles/multi-hop-rag-when-decomposing-questions-beats-retrieving-once/"
created_at: "2026-12-06T09:04:50Z"
updated_at: "2026-12-06T09:04:50Z"
created: "2026-12-06T09:04:50Z"
date: "2026-12-06"
---
- Archived full text: [[multi-hop-rag-when-decomposing-questions-beats-retrieving-once-groundy|Full archived text, with credits]]
- Link: <https://groundy.com/articles/multi-hop-rag-when-decomposing-questions-beats-retrieving-once/>

## What it says

The article argues that compositional questions fail on sub-question coverage, not retrieval recall, and that routing decomposition by question structure beats a single retrieval pass. It reports the DeFT-RAG preprint (self-contained sub-questions plus a shared QA cache), the latency doubling from an independent local-7B ablation, RT-RAG routing patterns and failure modes, and a sufficiency threshold above which extra retrieval stops paying. Gains are author-reported and unreplicated; latency doubles; and cache hit rates are unknown outside benchmark corpora.

## Claims drawn from this source

- **Compositional questions fail on sub-question coverage, not recall.** A coverage audit of the live assistant You.com found it included core answers about 51% of the time but covered background or follow-up sub-questions only about 25% of the time.
- **DeFT-RAG packages decomposition as self-contained sub-questions with a shared QA cache.** Sub-questions are written to be self-contained, each retrieved and answered without carrying the whole conversation state; the shared cache stores intermediate answers, because iterative methods discard them despite shared intermediate facts across questions over the same corpus.
- **DeFT-RAG reports best-in-class accuracy among thirteen baselines with fewer input tokens than iterative baselines.** According to the authors, DeFT-RAG achieves the best accuracy among thirteen baselines with both gpt-4o-mini and Qwen3.6 as the backbone across MuSiQue, 2WikiMultiHopQA and HotpotQA, giving the LLM fewer input tokens than any other iterative method.
- **A shared cache covers 23.1% of sub-questions and cuts LLM calls by 12.9%, without lowering accuracy, author-reported.** In a cache experiment across 1,000 MuSiQue questions, the authors report 23.1% of sub-questions answered from the cache and 12.9% fewer LLM calls; the numbers are benchmark-corpus values and production hit rates are unknown.
- **Decomposition roughly doubles per-question latency.** An independent component ablation with a local 7B model reports the no-decomposition condition at 2,546 ms versus 5,642 ms for the full pipeline, with EM=55.0% and F1=63.5% on a 5K-question HotpotQA sample.
- **The two critical failure modes of decomposition are inaccurate sub-questions and error propagation.** RT-RAG lists the modes as (1) inaccurate query decomposition, generating poorly structured or imprecise sub-questions that fail to reflect the logical requirements of the original question, and (2) error propagation, where an early incorrect step leads to flawed synthesis and invalidates the final answer.
- **Routing should be conditional on question structure.** RT-RAG routes each query into Parallel for independent sub-questions, Sequential for chaining, or Direct when no decomposition is needed; single-hop lookups get direct retrieval, comparisons get parallel decomposition, chained questions get sequential decomposition, and suspect decomposition quality falls back to direct retrieval.
- **Retrieval improvements saturate past a sufficiency threshold.** In the SpectRAG study, Recall@5 of 64.7 versus LightRAG's 49.2 translates into only a small answer-accuracy gain, because multi-hop answers are short and often reachable from partial evidence.

## Entities mentioned

- [[Entities/Concept/decomposition|decomposition]] (Concept)
- [[Entities/Method/deft-rag|DeFT-RAG]] (Method)
- [[Entities/Tool/gpt-4o-mini|GPT-4o-mini]] (Tool)
- [[Entities/Tool/lightrag|LightRAG]] (Tool)
- [[Entities/Dataset/hotpotqa|HotpotQA]] (Dataset)
- [[Entities/Dataset/musique|MuSiQue]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/em|EM]] (Metric)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Metric/recall-5|Recall@5]] (Metric)
- [[Entities/Paper/rt-rag|RT-RAG]] (Paper)
- [[Entities/Paper/spectrag|SpectRAG]] (Paper)
