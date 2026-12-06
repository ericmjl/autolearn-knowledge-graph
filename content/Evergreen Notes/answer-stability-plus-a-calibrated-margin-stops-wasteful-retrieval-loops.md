---
type: "evergreen"
title: "Answer stability plus a calibrated margin stops wasteful retrieval loops"
created_at: "2026-12-05T23:05:03Z"
updated_at: "2026-12-05T23:05:03Z"
inputs: ["notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval", "adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination"]
provenance_urls: ["https://arxiv.org/html/2606.13814", "https://arxiv.org/html/2503.03586", "https://arxiv.org/abs/2210.03629", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How should an agent's retrieval stopping criterion be chosen so it does not thrash or stop early on adaptive interleaved retrieval?"]
created: "2026-12-05T23:05:03Z"
date: "2026-12-05"
---
Agent synthesis

Answer stability plus a calibrated margin stops wasteful retrieval loops better than any fixed budget. The mechanism is two non-redundant signals in an AND-gate: the round answer, normalized, must equal the previous round's answer, and the per-round isotonically calibrated logit margin at the answer-commitment token must exceed a fixed 0.25 threshold. Stability is the trajectory signal, and the margin is the snapshot guard; the first catches the model changing its mind, the second withholds the stop when the model echoes a low-confidence answer. Verbalized 1-5 confidence cannot serve as the snapshot guard, because on RLHF-tuned models 96.5% of reported values equal 5 (entropy 0.182 nats), while the continuous logit margin keeps 2.75 nats of class-conditional separation, about 40x better. The key anti-waste property is that the rule transfers: one locked 0.25 threshold, calibrated once per round from a 100-question tune split, survives open-domain BM25 cells, dense retrievers across two families, and a 550B production model with zero significant regressions, retaining 94.8% of fixed-k=5's macro F1 at 62.6% of its calls. According to the sampled evergreen, adaptive interleaving beats static chain-of-thought on context-dependent discrimination; according to the TASR paper, the same interleaved loop needs the stopping rule, not just the on-demand retrieval, and the stopping signal is a property of the generation process rather than the corpus, the retriever, or the scale. Weak, overconfident models gain the most (Gemma: +8.59 F1 on distractor cells), because calibration reverses their inflated raw margins and the extra rounds buy real signal; strong models see a near-tie that trims calls at no F1 cost. Use the same AND-gate with per-round isotonic calibration and a locked threshold; do not tune per cell, and do not gate on confidence alone. (See: interleaved reasoning and acting ground steps in external sources.)

## Where it comes from

- [[notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|TASR: Training-Free Adaptive Stopping for Iterative Retrieval]]

## What this builds on

- [[adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]]

## Entities mentioned

- [[Entities/Concept/answer-stability|Answer stability]] (Concept)
- [[Entities/Concept/calibrated-margin|calibrated margin]] (Concept)
- [[Entities/Concept/logit-margin|logit margin]] (Concept)
- [[Entities/Concept/verbalized-1-5-confidence|Verbalized 1-5 confidence]] (Concept)
- [[Entities/Method/adaptive-interleaving|Adaptive interleaving]] (Method)
- [[Entities/Method/and-gate|AND-gate]] (Method)
- [[Entities/Method/bm25|BM25]] (Method)
- [[Entities/Method/isotonic-calibration|isotonic calibration]] (Method)
- [[Entities/Method/static-chain-of-thought|static chain-of-thought]] (Method)
- [[Entities/Tool/gemma|Gemma]] (Tool)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Paper/tasr|TASR]] (Paper)
