---
title: "TASR: Training-Free Adaptive Stopping for Iterative Retrieval"
type: "raw-source"
url: "https://arxiv.org/html/2606.13814"
author: "Aman Chadha Affiliation James Silberrad Brown Center"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-12-05T23:01:19Z"
created: "2026-12-05T23:01:19Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** Aman Chadha Affiliation James Silberrad Brown Center  
> **Title:** TASR: Training-Free Adaptive Stopping for Iterative Retrieval  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2606.13814>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|Source note]]
Themes: [[Loop engineering]]
Why it was archived: Answer question 0: how an agent's retrieval stopping criterion should be chosen so it does not thrash or stop early on adaptive interleaved retrieval

## Archived text

TASR: Training-Free Adaptive Stopping for Iterative Retrieval

Abstract

Iterative retrieval-augmented generation agents commonly overspend by continuing to retrieve after the model has converged on an answer, incurring calls that change neither the prediction nor the supporting evidence. Existing remedies learn a stopping policy from labeled trajectories, tying the decision to a trained component that requires retraining for each new model or task. We propose TASR (Training-Free Adaptive Stopping Rule), a one-line predicate that fires when the model repeats its previous-round normalized answer and the isotonically calibrated logit margin exceeds \(0.25\). No classifier or value head is learned; the threshold is fixed across all thirty-two (model, retriever, corpus) configurations we evaluate. On a \(3\)-model \(\times\) \(2\)-dataset distractor grid, TASR retains \(94.8\%\) of fixed-\(k{=}5\)’s macro F1 at \(62.6\%\) of its calls and exceeds fixed-\(k{=}3\) by \(+3.42\) F1. The pattern holds on nine open-domain BM25 cells (\(55.01\) F1 at \(2.98\) calls vs. \(54.33\) at \(3.00\) for fixed-\(k{=}3\)) and, with calibration locked from the distractor split, on nine dense-retrieval cells across two retriever families, and on eight cells of a Nemotron-3-Ultra-550B production model, with zero significant regressions in any extension. The rule was selected from an exhaustive enumeration of \(381\) candidate stopping rules on the canonical selection cell, where no alternative Pareto-dominates it. A signal-quality analysis shows that verbalized \(1\)–\(5\) confidence collapses on RLHF-tuned models (\(96.5\%\) of values equal \(5\), entropy \(0.182\) nats), while the logit margin achieves \(40\times\) better class-conditional separation, grounding the design in a measurable model pathology. TASR is an auditable, training-free Pareto baseline for adaptive stopping in iterative retrieval. Code is publicly available https://github.com/JSBAICenter/TASR

Keywords:

retrieval-augmented generation adaptive stopping multi-hop question answering training-free agents calibration

1 Introduction

A Retrieval-Augmented Generation (RAG) Large Language Model (LLM) alternates between retrieving evidence and generating partial answers. Each retrieval requires a call to an external system (e.g., a vector store, BM25 index, or search API), followed by a call to the LLM. Both incur time, monetary, and energy costs, and inference is now a major and growing contributor to large-scale LLM energy consumption [15]. Reducing the average number of calls per query therefore lowers all three costs simultaneously.

A common failure mode of iterative retrieval is overspending: the agent continues retrieving after the model has already converged on an answer, incurring calls that change neither the prediction nor the supporting evidence. The standard remedy is to learn a stopping policy from labeled trajectories. Adaptive-RAG [8] trains a classifier to route questions to no-retrieval, single-step, or multi-step strategies. Stop-RAG [18] learns a value head over retrieval trajectories, while Self-RAG [1] trains the language model to emit retrieve and critique tokens. All three place the stopping decision in a learned component that is less transparent and typically requires retraining for new models or tasks.

This paper studies the stopping decision in isolation. We present TASR (Training-free Adaptive Stopping Rule), a one-line predicate that stops the loop when the model repeats its previous-round normalized answer and the calibrated probability of being correct exceeds \(0.25\). TASR uses no learned stopping controller: no classifier, value head, or policy trained on trajectories. Throughout, training-free refers to the absence of such a learned decision policy, not the absence of any calibration; TASR’s only fitted component is a one-dimensional per-round isotonic calibrator, estimated once from each model’s \(100\)-question tune split and then frozen. The threshold is fixed across all thirty-two (model, retriever, corpus) configurations we evaluate. It serves as a drop-in alternative to fixed call budgets and learned controllers [22, 19, 9, 8], transferring across the tested models and datasets without retraining.

Our contributions can be summarized as follows: (1) a one-line predicate that beats fixed-\(k{=}3\) by \(+3.42\) macro F1 on a \(3{\times}2\) distractor grid at matched cost; (2) external validation on nine open-domain BM25 cells (HotpotQA-fullwiki, NQ-Open, TriviaQA-Open, all three models) and nine dense-retrieval cells across two retriever families, confirming that the pattern generalizes beyond the curated distractor pool and beyond lexical retrieval; (3) full auditability using two scalars per round; (4) a grounded analysis showing that Gemma’s \({\sim}2\times\) overconfident raw logit margins are corrected by isotonic calibration, explaining why TASR’s largest gains appear on the weakest model; (5) a signal-quality diagnostic showing that verbalized confidence collapses on RLHF-tuned models while the logit margin preserves \(40\times\) better class-conditional separation; and (6) a scale stress test on Nemotron-3-Ultra-550B (\({\sim}18\)–\(23\times\) the design scale) on which the rule and locked threshold transfer unchanged with zero significant regressions.

2 Related Work

Iterative retrieval.

IRCoT [22] interleaves chain-of-thought generation with retrieval, using each reasoning step to guide the next query; it improves multi-hop QA on HotpotQA, 2WikiMultiHopQA, MuSiQue, and IIRC, but issues a retrieval call per CoT sentence with no internal stopping criterion. Self-Ask [19] decomposes a complex question into follow-up sub-questions, retrieving evidence for each. FLARE [9] predicts the next sentence and triggers retrieval whenever it contains a low-confidence token, then regenerates; this is the closest prior signal to the calibrated logit margin we use, but FLARE applies it within a single generation pass and uses it to decide when to retrieve, not when to stop. None of these works isolates the stopping decision as a standalone component.

Adaptive routing and learned stopping.

Adaptive-RAG [8] trains a smaller language model on automatically derived complexity labels to classify each incoming question as no-retrieval, single-step, or multi-step, and applies the strategy uniformly to the whole question. Self-RAG [1] trains the generator language model itself to emit retrieve and critique special tokens, using a critic model supervised by GPT-4 to label training data. Stop-RAG [18] trains a value head on full retrieval trajectories to decide when to halt. All three approaches tie the stopping decision to a trained component and require retraining per new model or task. TASR replaces the trained component with an equality check and a calibrated threshold.

Self-consistency and answer stability.

Self-consistency [23] samples multiple independent reasoning chains at a fixed evidence set and selects the modal answer; agreement across samples signals correctness. Our answer-stable component is the iteration-level analogue: agreement across consecutive rounds within a single trajectory.

Calibration and verbalized confidence.

Prior work shows that verbalized confidence is often poorly calibrated in RLHF-tuned language models [21]. This limits its usefulness as a decision signal and motivates the use of model-internal uncertainty measures instead. In our setting, we therefore use the logit gap at the answer-commitment token and calibrate it against correctness.

Evidence dilution.

3 Method

3.1 Agent and Action Space

The agent operates in a two-action setting. At each round \(r\geq 1\) the policy chooses between stopping and answering or adding the next ranked paragraph to the evidence set. There is no query reformulation: BM25 (or the dense retriever) ranks candidate paragraphs against the question once, and each round reveals the next passage in that fixed ranked list. Round-\(r\) state is exactly the top-\(r\) retrieved paragraphs. One LLM call per round produces a structured response: a short answer preceded by the literal token “Answer:”, a self-assessed \(1\)–\(5\) confidence, and the per-token logprobs from which the margin signal is computed. The maximum number of rounds is \(R{=}5\). If no stopping rule fires, the agent returns the round-\(5\) answer.

We add one paragraph per round to maximize the resolution of the stopping signal. Coarser granularity is left to future work.

3.2 Cached Signals

Each round produces four signals that are cached to disk and used by any stopping rule. We group them by the sufficiency criterion they are intended to capture.

Answer stability (trajectory).

answer_stable \(\in\{0,1\}\) is \(1\) if the round-\(r\) answer, normalized with the standard HotpotQA scoring procedure (lowercase, strip articles, strip punctuation, collapse whitespace), equals the round-\((r{-}1)\) normalized answer. It is defined for \(r\geq 2\).

Calibrated logit margin (model convergence).

calibrated_logit_margin \(\in[0,1]\) is the calibrated probability that the round-\(r\) answer is exactly-match correct. The raw signal is answer_token_margin, the top-1 minus top-2 logprob at the first non-whitespace token after the literal string “Answer:” in the generated response, which is the point at which the model commits to its output. Calibration uses per-round isotonic regression to map answer_token_margin to \(P(\mathrm{EM}{=}1)\), fit on the \(100\)-question tune split for each cell. This signal preserves the model’s uncertainty even when the verbalized \(1\)–\(5\) confidence collapses to a single value, a known pathology on RLHF-tuned models [21].

Lexical overlap (information novelty).

overlap_signal \(\in[0,1]\) is the IDF-weighted token Jaccard between the round-\(r\) paragraph and the union of paragraphs \(1,\ldots,r{-}1\). High overlap means the new evidence is mostly redundant.

Verbalized confidence (model convergence).

calibrated_conf \(\in[0,1]\) is the parsed \(1\)–\(5\) self-reported confidence, isotonically calibrated against per-row exact match on the tune split.

All four signals are persisted to a single per-round parquet, so every stopping rule is evaluated offline against the cache with no fresh LLM calls. Only answer_stable and calibrated_logit_margin enter the final rule. The other two signals are inputs to the search of §5.3.

3.3 Per-Round Isotonic Calibration

The calibrated logit margin uses per-round isotonic regression rather than a single global calibrator. This design choice is load-bearing. The empirical probability of correctness given the same confidence value varies substantially across rounds: on the Qwen tune split, \(P(\mathrm{EM}{=}1\mid\mathrm{conf}{=}5)\) rises from \(0.442\) at round \(1\) to \(0.643\) at round \(5\), a \(20\)-percentage-point swing reflecting the growing evidence set. A global calibrator averages away this round-dependent meaning.

We fit one isotonic regression per round per cell using the pool-adjacent-violators (PAV) algorithm on the \(100\)-question tune split (each round contributes \(100\) rows). The calibrator maps answer_token_margin \(\to P(\mathrm{EM}{=}1)\) monotonically. The margin retains full spread at every round (round-4 margins span \(0.19\) to \(14.8\) nats on the Qwen tune split), so its calibrator never collapses to a trivial mapping. The verbalized confidence, by contrast, degenerates to a single value by round \(4\) (\(100\%\) equal \(5\)), which is precisely why the rule relies on the margin rather than on confidence.

On a separate ablation across \(18\) (model, dataset, prompt) cells, per-round isotonic achieves a worse Brier score than global isotonic (\(0.195\) vs. \(0.192\)) but better rule-level F1 (\(59.0\) vs. \(57.9\)). The reversal illustrates that standard calibration metrics (Brier) are not the right target for threshold-based stopping rules: a calibrator that minimizes average prediction error can blur the decision boundary at the threshold that matters for the rule (see §6.3 for a fuller treatment of this phenomenon).

Platt scaling wins on \(12\) of \(18\) cells (\(+0.41\) F1 avg) but is less robust when the margin distribution is narrow or multi-modal; we retain isotonic for robustness on small \(n\).

3.4 The TASR Predicate: AS_m25

TASR is the rule AS_m25, defined as:

where \(\tilde{a}_{r}\) is the round-\(r\) normalized answer and \(m_{r}\) is the calibrated logit margin. In other words: stop at the first round at which the model repeats its previous-round answer and the calibrated probability of being correct exceeds \(25\%\). By construction the rule cannot fire at \(r{=}1\), so the minimum cost is two LLM calls per question.

The threshold \(0.25\) is a single hand-set value, fixed within the pre-specified bracket \([0.20,0.35]\) and locked across all thirty-two configurations with no per-cell tuning. As a post-hoc sensitivity check, sweeping the margin floor across this bracket on the distractor evaluation set keeps macro F1 within \([56.3,58.4]\) at \(3.0\) to \(3.4\) calls, with every floor exceeding fixed-\(k{=}3\) at matched cost, so the headline does not depend on the exact value. The only fitted component is a per-round isotonic calibrator, estimated once per model from its tune split and then frozen across all configurations.

The margin floor guards against wrong-and-stable answers: without it, the pure answer-stable rule fires on roughly \(3\%\) of trajectories where the model repeats an incorrect answer before the gold paragraph enters, and the \(0.25\) threshold converts roughly half of those premature stops into correct late-round answers.

By construction the rule cannot fire at \(r{=}1\); a round-aware variant allowing an early stop saves \(6.7\%\) of calls at an undetectable \(-0.17\) F1 cost, which is not a meaningful Pareto extension.

Walk-through example.

Figure 1 shows the loop structure. This paragraph traces one real trajectory through it. Consider HotpotQA dev question 5a77e70f: “What is the title of the 1979 film adaptation of William Shakespeare’s play in which the English poet who wrote ‘Whale Nation’ played a main character?” (gold answer: The Tempest). BM25 ranks the ten paragraphs once; the top two are “Heathcote Williams” (score \(32.5\)) and “The Tempest (1979 film)” (score \(19.8\)). At \(r{=}1\) only the first paragraph is visible; the LLM answers “Titus Andronicus” with calibrated margin \(m_{1}{=}0.30\). A margin-only stopping rule (\(m_{r}>0.25\)) would halt here on a wrong answer. AS_m25 does not fire because answer-stable is undefined at \(r{=}1\). At \(r{=}2\) the gold paragraph “The Tempest (1979 film)” enters the evidence; the LLM revises to “The Tempest” (\(m_{2}{=}0.81\)), but \(\tilde{a}_{2}\neq\tilde{a}_{1}\) so AS_m25 still does not fire. At \(r{=}3\) the model repeats “The Tempest” (\(m_{3}{=}0.80\)): both predicates are satisfied and the loop stops, returning the correct answer in three calls rather than the fixed-\(k{=}5\) budget.

4 Experimental Setup

Datasets.

Distractor setting (primary). HotpotQA [24] distractor validation, sampled to \(400\) questions with seed \(42\) and split \(100\) tune / \(300\) eval. 2WikiMultiHopQA [5] distractor validation, same sampling protocol. Both use the standard 10-paragraph pool (\(2\) gold, \(8\) distractor) per question.

Open-domain setting (external validity). To test generalization beyond the curated distractor pool, we re-run the same pipeline on three open-domain BM25 corpora via prebuilt Pyserini Lucene indexes [14]: HotpotQA-fullwiki (same \(300\) eval questions, retrieved from the full Wikipedia index), NQ-Open [11] (\(300\) questions subsampled with seed \(42\) from DPR’s dev set), and TriviaQA-Open [10] (same protocol). This yields \(9\) additional cells: all three models on fullwiki, NQ, and TriviaQA.

Models.

Three open-weight instruction-tuned LLMs served behind OpenAI-compatible endpoints at temperature \(0\) with the top-\(5\) logprobs returned per token. Table 1 summarizes the weight precision, KV cache dtype, and serving stack for each model. The distractor grid contains six cells; the open-domain extension adds nine more (§5.6). As a scale stress test (§5.8) we additionally evaluate Nemotron-3-Ultra-550B [17] (\(55\)B active parameters, NVFP4 weights, fp8 KV cache, served via vLLM), a production model with roughly \(18\)–\(23\times\) the total parameters of the three design models; it is not part of the design grid.

Baselines and caching.

Closed-book, fixed-\(k\) for \(k\in\{1,2,3,5\}\), and a per-question oracle (earliest correct round). Fixed-\(k{=}3\) is the primary budget baseline. All LLM responses are disk-cached, and every rule sweep is offline simulation on the cached parquet.

Cost model.

We report LLM call count rather than wall-clock latency, which depends on serving configuration outside our control; call count is reproducible and is exactly what TASR reduces. Call count is not identical to token cost, but the two move together here: each call is a single short-answer generation over the top-\(r\) retrieved paragraphs, and the rounds TASR skips are the late, largest-context ones, so a saved round removes more tokens than an early round would. The incremental one-paragraph-per-round design is moreover compatible with prefix key-value caching, since round \(r{+}1\) extends round \(r\)’s context by a single paragraph; we did not control caching on the third-party endpoints, so we report calls as the serving-independent cost metric.

Statistics.

Paired bootstrap with \(1{,}000\) resamples and seed \(42\), paired by question id within a cell [3]. Confidence intervals are the \(2.5\) and \(97.5\) percentiles of the resampled distribution.

5 Results

5.1 Headline

Table 2 reports macro F1 and macro calls across the six distractor cells. TASR reaches \(57.40\) F1 at \(3.13\) calls, exceeding fixed-\(k{=}3\) by \(+3.42\) F1 at \(+0.13\) calls and retaining \(94.8\%\) of fixed-\(k{=}5\)’s F1 at \(62.6\%\) of its calls. The per-question oracle reaches \(65.26\) F1 at \(1.61\) calls; it is below fixed-\(k{=}3\) on calls because it can stop at round \(1\) on questions the closed-book pass already answers correctly.

Figure 3 visualizes the F1-vs-calls Pareto frontier on both settings.

5.2 Per-Cell Breakdown

Figure 4 decomposes the macro Pareto plot by model and setting. The figure confirms three regimes: Qwen shows clean wins (arrows point up-left on HotpotQA), Devstral is a near-tie (arrows are flat), and Gemma shows the largest gains (large upward arrows on both distractor datasets; on open-domain TASR nearly matches fixed-\(k{=}5\) at fewer calls). The per-model view supports the Gemma overconfidence analysis of §5.9, showing that the model with the worst single-pass accuracy benefits most from extra rounds guarded by a calibrated margin. The Nemotron-550B panel shows the same pattern at scale.

Table 3 reports the TASR rule against fixed-\(k{=}5\) and against the budget-matched fixed-\(k{=}3\) baseline in each cell. Three cells show a statistically significant lift over fixed-\(k{=}3\) (qwen_hp, gemma_hp, gemma_2w), while the other three (qwen_2w, devstral_hp, devstral_2w) are statistical ties. No cell shows a significant regression. The macro lift is therefore an aggregate of strict wins and ties, rather than a mixture of wins and regressions.

5.3 The Exhaustive Search Behind AS_m25

AS_m25 is the product of an exhaustive combinatorial search. On the canonical HotpotQA-distractor setting (Qwen), we enumerated every non-empty OR-combination of eight per-round signals (three of the four §3.2 signals plus five computed solely for this search): answer_stable, calibrated verbalized confidence, IDF-weighted lexical overlap, the BM25 top-score \(z\)-score, the rank-\(1\)/\(2\) gap, an answer-in-evidence indicator, a cross-encoder reranker score (BGE-reranker-v2-m3 [2]), and an LLM-judge entailment score. This yielded \(2^{8}\!-\!1\,{=}\,255\) candidate rules; a second pass on a confidence-first prompt with six of these signals added \(2^{6}\!-\!1\,{=}\,63\) more (\(318\) OR-subsets). Of these, only two produced a \(95\%\) CI excluding zero against fixed-\(k{=}3\), and both were single-signal rules: answer-stability under the canonical prompt, and calibrated verbalized confidence under the confidence-first prompt. We then added the calibrated logit margin (§3.4) and re-ran the enumeration over six signals (\(63\) more), from which AS_m25 emerged as the lone significant winner, for \(381\) enumerated rules in total. The same locked threshold is then applied unchanged to all thirty-two configurations with no per-cell tuning.

Because we screen \(381\) candidate rules, single-cell significance is suggestive rather than confirmatory; the frozen evaluation on the remaining thirty-one configurations, on which no rule is re-selected, is the actual out-of-sample guard against multiple-comparison bias.

Across all threshold sweeps, reranker variants, and several hundred further evaluations on this canonical cell, no rule Pareto-dominates AS_m25. Two structural patterns explain why. First, OR-combining signals accelerates stopping in the wrong direction: each individually-tuned signal fires on roughly \(50\%\) of rounds, so an OR of two fires on \({\sim}75\%\), triggering stops before evidence has accumulated. Second, AND-combining collapses to the strongest single constraint, which is AS_m25 itself. The rule’s leverage lies in its form (a two-term AND-gate) rather than in the size of the signal set.

Five-fold cross-validation within each cell’s \(100\)-question tune split confirms that per-cell tuning of the margin threshold does not pay off at this sample size: at a matched call budget (so that tuning cannot trade extra calls for F1), the locked threshold \(0.25\) is \(+0.94\) macro F1 better than per-cell-tuned margins, winning or tying on five of six cells. Locking therefore improves accuracy, not just transparency.

5.4 Negative Results On Alternative Signals

Cross-encoder reranker.

Adding a cross-encoder reranker (BGE-reranker-v2-m3 [2]) as a fifth OR-vote drops per-cell F1 by \(4\)–\(14\) points (all CIs exclude zero). The reranker fires at round \(1\) on nearly every question because it scores evidence topicality rather than support for the model’s current answer, short-circuiting the rule on still-wrong rounds. A per-question \(z\)-score variant is a flat null.

Continuous text stability.

Relaxing the binary check to a continuous token-F1 or SequenceMatcher threshold gains at most \(+0.10\) F1 (CI \([0.00,+0.38]\)) across all thresholds and cells. At temperature \(0\) with HotpotQA normalization, the model produces highly stable text and there are no near-miss answers to recover.

BM25 retrieval confidence.

A robust \(z\)-score of the top BM25 score (median/IQR normalization) achieves \(+0.568\) nats of class-conditional separation between correct and incorrect rows, a substantial improvement over the original global \(z\)-score (\(-0.089\) nats, which is reverse-correlated). As a stopping rule, however, adding it to AS_m25 as an OR-clause hurts F1 by \(3.5\)–\(17.9\) points across all thresholds tested. The retrieval-confidence signal fires too eagerly: it triggers stops on questions where BM25 is unambiguous but the LLM still gets the answer wrong. LLM-side signals dominate retriever-side signals for stopping.

Distribution margin aggregations.

On a 50-question pilot, replacing the first-answer-token margin with distribution-level aggregations (min, 10th-percentile, mean, median across all answer tokens) improves feature-level Pearson correlation with EM by up to \(+57\%\) (\(r=0.60\) for margin_p10 vs. \(0.38\) for margin_first). At the rule level, however, substituting any aggregation into AS_m25 changes macro F1 by at most \(\pm 0.22\), within noise. The AND-gate with answer-stability is the binding constraint; margin improvements are wasted when the gate is closed.

5.5 Signal Robustness: Tune vs. Evaluation

Table 4 reports per-signal class-conditional Cohen’s \(d\) (correct vs. incorrect rows on the EM metric) on both the tuning split (\(100\) questions) and the held-out evaluation split (\(300\) questions), computed across all three models on the HotpotQA distractor cell, with Qwen shown as the representative case. Among the signals tested, answer_stable has the highest eval \(d\) (\(0.481\)) and a positive tune-to-eval delta (\(+0.086\)): its class-conditional separation strengthens on the held-out split. The two-pass entailment judge shows the opposite pattern, losing more than half its separation from tune (\(0.434\)) to evaluation (\(0.183\)).

Tune-set separation alone is a poor selector for stopping signals: the entailment judge looks strong on tune yet collapses on evaluation and doubles per-round LLM calls, whereas answer_stable strengthens. This stability reflects the structure of trajectory convergence rather than a dataset-specific artifact. This generalizes across models: the AS_m25 rule score (the full rule’s calibrated quantity, distinct from the answer_stable signal in Table 4) achieves eval \(d\) of \(0.55\)–\(1.00\) across all three models, with tune-to-eval drift \(\leq 0.09\).

5.6 External Validity: Open-Domain BM25 Corpora

To test whether TASR generalizes beyond the curated distractor pool, we re-run the identical pipeline on nine open-domain cells using Pyserini Lucene indexes, with calibration locked from each model’s HotpotQA-distractor tune split. Table 5 reports the results.

The distractor-grid pattern is preserved: TASR matches fixed-\(k{=}3\) F1 at matched cost and approaches fixed-\(k{=}5\) at \(40\%\) fewer calls. Six of nine cells show TASR \(\geq\) fixed-\(k{=}3\); the three cells with \(\Delta\)F1 \(&lt;0\) are devstral_fullwiki (\(-0.38\)), devstral_nq (\(-0.81\)), and gemma_trivia (\(-0.06\)). The open-domain results are notable because the calibration is transferred: per-model isotonic regression is fit once on each model’s HotpotQA-distractor tune split and applied unchanged to entirely different corpora (fullwiki, NQ-Open, TriviaQA-Open), yet the Pareto pattern is preserved, suggesting the margin-to-correctness mapping is a property of the model rather than the corpus. The lift also concentrates on the weakest model (Gemma), so beyond cutting calls TASR delivers its largest accuracy gains where single-pass accuracy is lowest, reinforcing the efficiency motivation of §1.

5.7 Retriever Robustness: Dense Retrieval, Two Families

To rule out that TASR’s signal is BM25-specific, we re-run all three open-domain corpora with dense retrievers and locked calibration: Contriever-MSMARCO [6] on HotpotQA-fullwiki and NQ-Open, and DKRR-TQA [7] on TriviaQA-Open (DKRR is the standard dense baseline for that corpus, as Contriever has no prebuilt index for wikipedia-dpr-100w). The two families differ in architecture, training objective, and training corpus.

The Pareto pattern survives both swaps. Across all nine cells, no cell regresses significantly; two are significant wins (both Gemma: NQ-Open \(+3.26\), TriviaQA-Open \(+2.59\)), and seven are ties. Both wins are on the model that gains most on BM25 (§5.9): the retriever changes while the model-side failure mode the rule corrects does not. Calibration transfer is the key test: the isotonic was fit on BM25 logit margins from one corpus and applied unchanged to dense evidence from two retriever families on three corpora, TASR calls stay in \(2.5\)–\(3.8\) across all nine cells, matching the BM25 range (\(2.5\)–\(3.8\)), so the calibrator did not silently fail.

5.8 Scale Robustness: A 550B Production Model

To test whether the rule survives a step change in model capability rather than only in corpus or retriever, we re-run eight cells (two in-distribution distractor, three open-domain BM25, three open-domain dense) on Nemotron-3-Ultra-550B (\(55\)B active, NVFP4, served via vLLM) [17], a production model with roughly \(18\)–\(23\times\) the total parameters of the three design models. The rule, the \(0.25\) threshold, and the frozen per-round isotonic procedure are unchanged; the only model-specific component is Nemotron’s own calibrator, fit once on its \(100\)-question distractor tune split and never refit on eval data. Table 7 reports the results.

In-distribution, AS_m25 ties fixed-\(k{=}3\) on both distractor cells (HotpotQA \(+0.81\), 2Wiki \(-1.01\); both CIs span zero) at \(2.64\) and \(2.74\) calls. Under BM25, TASR significantly beats fixed-\(k{=}1\) on all three corpora (\(+2.6\) to \(+6.0\) F1) and ties both fixed-\(k{=}3\) and fixed-\(k{=}5\) everywhere at \(2.45\)–\(2.82\) calls, a \(44\)–\(51\%\) reduction versus \(k{=}5\) at no measurable accuracy cost. Under dense retrieval the pattern holds with zero significant regressions, and on TriviaQA (DKRR) the rule is a strict Pareto win: its \(75.33\) F1 exceeds even fixed-\(k{=}5\) (\(74.73\)) at \(2.52\) calls. The stopping behavior is therefore invariant across more than an order of magnitude of model scale.

5.9 Cross-Model Analysis: Why Gemma Benefits Most

Gemma is the weakest model on every cell yet receives the largest TASR lift. Table 8 reports four converging lines of evidence for a grounded hypothesis: Gemma combines a weak single-pass baseline with overconfident raw logit margins, and the per-round isotonic calibration is what corrects this.

Gemma’s single-pass baseline is \(13\)–\(17\) F1 points below Qwen and Devstral, yet its raw logit margins are \({\sim}2\times\) larger, indicating overconfidence. Isotonic calibration reverses the ordering (Gemma lowest at \(0.42\)), mapping each model’s margins onto a common \(P(\mathrm{EM})\) scale so one locked threshold works across models. Because TASR spends more rounds on Gemma’s less-stable trajectories (avg \(3.21\)–\(3.78\) calls vs. \(2.53\)–\(2.85\) for Qwen), the extra rounds buy real F1: \(+8.59\) on distractor, \(+1.69\) on open-domain, against \(+1.46\)/\(+0.47\) for Qwen.

5.10 Cross-Prompt Robustness

We re-ran the rule sweep on a confidence-first prompt variant in which the model emits its \(1\)–\(5\) confidence before committing to an answer. The reorder spreads the confidence distribution (entropy increases from \(0.182\) to \(0.839\) nats; the canonical prompt emits “confidence \(=5\)” on \(96.5\%\) of rounds) at the cost of \(5\)–\(7\) F1 in raw accuracy (round-5 F1 drops from \(69.4\) to \(63.8\)): the model is more willing to abstain when confidence precedes commitment. Under the confidence-first prompt, the headline shifts: the rule calibrated_conf \(>0.552\) wins at \(+5.84\) F1 \([+2.96,+8.86]\) vs. fixed-\(k{=}3\), while answer_stable drops to a tie (\(-0.26\) F1 \([-2.60,+1.91]\)).

Two consequences. (i) The form of the headline rule generalizes to prompt design: the single best signal in the model-convergence family wins on both prompts, though which convergence signal is best depends on prompt structure. (ii) OR-combining never beats the best singleton across the \(381\) rules in either prompt regime. Dropping the confidence request entirely leaves the rule unaffected (\(\pm 1\) F1), since TASR uses only the logit margin and answer text.

5.11 Question-Type Breakdown

HotpotQA labels each question as bridge (multi-hop chained facts) or comparison (parallel facts about two entities). On the Qwen eval split (\(241\) bridge, \(59\) comparison), the answer-stability signal adapts to difficulty implicitly: on bridge questions it averages \(2.59\) calls and gains \(+2.05\) F1 over fixed-\(k{=}3\); on comparison questions it stops earlier (\(2.12\) calls) and ties on F1. The agent never receives the question-type label. This implicit adaptation is a consequence of the trajectory structure: comparison questions tend to stabilize earlier because the model can often resolve the comparison from the first two paragraphs, while bridge questions require chaining facts across paragraphs and take longer to converge.

6 Discussion

6.1 Why A One-Line Rule Works

Answer stability is a trajectory signal: it tests whether the model has stopped changing its mind, not whether retrieval has converged or whether confidence is high. The margin floor is a snapshot guard: it withholds stopping when the model echoes a low-confidence answer. Every stopping decision reconstructs from two scalars per round, making it fully auditable without a separate probing setup.

6.2 Why The Margin Is Necessary

Under the canonical prompt, \(96.5\%\) of verbalized confidence values are \(5\), yielding an entropy of \(0.182\) nats (Figure 5). This is consistent across all three models, suggesting the collapse is a consequence of instruction-tuning and RLHF rather than a model-specific artifact. When isotonic calibration maps this degenerate distribution, it produces a single bucket: \(\mathrm{conf}{=}5\to\sim 0.57\) calibrated probability. The result is one effective category, useless for threshold rules.

The logit margin avoids this pathology because it is continuous (range \(\sim 0\) to \(14.9\) nats across all rounds on the Qwen tune split), so every training row contributes real variation to the PAV algorithm. Class-conditional separation is \(2.75\) nats for the margin vs. \(0.07\) nats for self-reported confidence, about a \(40\times\) difference (Figure 2). On this cell’s Brier score, the margin achieves \(0.199\) vs. \(0.235\) for confidence and \(0.246\) for the uninformative baseline: margin is \(4\times\) better than confidence at beating the baseline (\(0.047\) vs. \(0.011\) Brier delta).

6.3 Calibration Metrics Are Misleading

A recurring pattern in our ablations is that the calibrator with the lower Brier score does not produce the better stopping rule (§3.3): global isotonic wins on Brier (\(0.192\) vs. \(0.195\)) but loses rule F1 by \(1.1\), while Platt loses on Brier (\(0.197\) vs. \(0.195\)) but wins rule F1 by \(0.41\) on \(12/18\) cells. The reason is structural: Brier measures average prediction accuracy across the whole input space, whereas rule F1 depends only on accuracy at the decision boundary, so a calibrator can have low average error yet blur the threshold region. We therefore recommend selecting calibrators by downstream rule metrics rather than by standard calibration scores.

Limitations.

The \(100\)-question tune split is small: each per-round isotonic calibrator is fit on only \(100\) rows. The verbalized-confidence calibrator degenerates by round \(4\) (all values equal \(5\)) and falls back to that round’s mean accuracy; TASR relies only on the margin calibrator, whose input retains full spread at every round. The evaluation covers short-answer factoid QA, both multi-hop and single-hop; whether the answer-stability signal generalizes to other RAG tasks (fact verification, long-form generation, conversational search) is untested. AS_m25 also rests on, and is bounded by, several properties of our setup: access to top-\(5\) token logprobs, a structured “Answer:”-anchored response, temperature-\(0\) decoding, and exact-match scoring of short answers. It may therefore not transfer to commercial APIs that hide logprobs, to long-form answers where a first-token margin carries little signal, or to tasks scored by semantic rather than exact match, which would also require refitting the isotonic map. The rule trades a fatter call-distribution tail (P95 of \(4\) vs. \(3\) for fixed-\(k{=}3\)) for a lower mean, which makes it unsuitable for latency-bound deployments where worst-case cost matters more than amortized cost. Devstral shows small regressions on open-domain (\(-0.4\) to \(-0.8\) F1), indicating that TASR’s gains concentrate on weaker, overconfident models (Gemma); on strong single-pass models (Devstral) it is a near-tie that trims calls at no F1 cost. The Gemma overconfidence analysis (§5.9) is observational; we show correlation between raw margin magnitude and accuracy loss, but do not identify a causal mechanism. We also do not benchmark TASR against a learned stopping controller; a small classifier trained on the same cached per-round signals is the natural comparison and is left to future work. Finally, TASR assumes a fixed ranked list revealed incrementally; extending it to agents that reformulate the query mid-trajectory remains future work.

7 Conclusion

TASR demonstrates that a single two-term predicate, which stops when the model repeats its previous answer and the calibrated logit margin exceeds one fixed threshold, suffices to beat fixed retrieval budgets at matched cost without any learned controller. On the primary three-model, two-dataset distractor grid it exceeds fixed-\(k{=}3\) by \(+3.42\) macro F1 at matched cost while retaining \(94.8\%\) of fixed-\(k{=}5\)’s F1 at \(62.6\%\) of its calls. The same rule and the same locked threshold transfer, with no per-cell tuning, to nine open-domain BM25 cells, nine dense-retrieval cells across two retriever families, and a \(550\)B production model roughly \(18\)–\(23\times\) the design scale, with zero significant regressions throughout. That a calibrator fit once per model and then frozen survives all of these shifts indicates that the stopping signal is a property of the generation process itself rather than of the corpus, the retriever, or model size.

Two analyses explain why such a minimal rule suffices. Per-round isotonic regression maps each model’s logit margins onto a common \(P(\mathrm{EM})\) scale, which allows a single threshold to hold across architecturally distinct models and corrects the overconfident raw margins that otherwise make the weakest model appear most certain. This also explains why the gains concentrate where calibration matters most: the weak, overconfident model sees the largest improvements (Gemma: \(+8.6\) distractor, \(+1.7\) open-domain macro F1), whereas a well-calibrated model yields a matched-cost tie that reduces calls at no accuracy cost (Devstral). An exhaustive enumeration of \(381\) candidate rules then shows that the rule’s simplicity is discovered rather than assumed: OR-combining independently calibrated signals fires too eagerly, halting before evidence accumulates, whereas conjoining any further signal with the gate reduces to its single strongest constraint. The two retained terms are non-redundant by construction, since answer stability is a trajectory signal and the calibrated margin a per-round snapshot guard, so each guards against a failure mode the other misses; no richer combination Pareto-dominates them. Both results rest on a measurable pathology, the collapse of verbalized \(1\)–\(5\) confidence on RLHF-tuned models, which the continuous logit margin avoids.

Since every stopping decision reconstructs from two scalars per round, TASR is fully auditable and serves as a training-free Pareto baseline against which learned stopping controllers can be measured. The most direct next step is that comparison, a small classifier trained on the same cached per-round signals, together with an assessment of whether the answer-stability signal extends beyond short-answer extractive QA; a controlled study that varies training data and RLHF reward while holding parameter count and serving precision fixed would further isolate the source of the overconfidence that calibration currently absorbs. We release the cached signals and evaluation harness so that the rule and competing alternatives can be reproduced and compared under identical conditions.

Disclosure of Interests.

The authors have no competing interests to declare that are relevant to the content of this article.

References

- [1] (2023) Self-rag: learning to retrieve, generate, and critique through self-reflection. External Links: 2310.11511, Document, Link Cited by: §1, §2.
- [2] (2025) M3-embedding: multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation. External Links: 2402.03216, Document, Link Cited by: §5.3, §5.4.
- [3] (2025) When +1% is not enough: a paired bootstrap protocol for evaluating small improvements. External Links: 2511.19794, Document, Link Cited by: §4.
- [4] (2025) Gemma 4 technical report. Note: https://ai.google.dev/gemma Cited by: Table 1.
- [5] (2020) Constructing a multi-hop QA dataset for comprehensive evaluation of reasoning steps. In Proceedings of the 28th International Conference on Computational Linguistics (COLING), Note: 2WikiMultiHopQA. Cited by: §4.
- [6] (2022) Unsupervised dense information retrieval with contrastive learning. In Transactions on Machine Learning Research, Cited by: §5.7.
- [7] (2021) Distilling knowledge from reader to retriever for question answering. In Proceedings of the 9th International Conference on Learning Representations (ICLR), Cited by: §5.7.
- [8] (2024) Adaptive-RAG: learning to adapt retrieval-augmented large language models through question complexity. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL-HLT), pp. 7036–7050. External Links: Document Cited by: §1, §1, §2.
- [9] (2023) Active retrieval augmented generation. External Links: 2305.06983, Document, Link Cited by: §1, §2.
- [10] (2017) TriviaQA: a large scale distantly supervised challenge dataset for reading comprehension. External Links: 1705.03551, Link, Document Cited by: §4.
- [11] (2019) Natural questions: a benchmark for question answering research. In Transactions of the Association for Computational Linguistics, Vol. 7, pp. 452–466. External Links: Document Cited by: §4.
- [12] (2025) Replace, don’t expand: mitigating context dilution in multi-hop RAG via fixed-budget evidence assembly. External Links: 2512.10787, Link Cited by: §2.
- [13] (2025) More documents, same length: isolating the challenge of multiple documents in RAG. External Links: 2503.04388, Document, Link Cited by: §2.
- [14] (2021) Pyserini: a Python toolkit for reproducible information retrieval research with sparse and dense representations. In Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval, pp. 2356–2362. External Links: Document Cited by: §4.
- [15] (2024) Power hungry processing: watts driving the cost of AI deployment?. In Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT), pp. 85–99. External Links: Document Cited by: §1.
- [16] (2025) Devstral-small-2-24b-instruct (release 2512). Note: https://huggingface.co/mistralai Cited by: Table 1.
- [17] (2026) NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4. Note: Model card Cited by: §4, Table 1, §5.8.
- [18] (2025) Stop-RAG: value-based retrieval control for iterative RAG. External Links: 2510.14337, Document, Link Cited by: §1, §2.
- [19] (2023) Measuring and narrowing the compositionality gap in language models. In Findings of the Association for Computational Linguistics: EMNLP 2023, H. Bouamor, J. Pino, and K. Bali (Eds.), Singapore, pp. 5687–5711. External Links: Link, Document Cited by: §1, §2.
- [20] (2026) Qwen3.6-27B: flagship-level coding in a 27B dense model. External Links: Link Cited by: Table 1.
- [21] (2023) Just ask for calibration: strategies for eliciting calibrated confidence scores from language models fine-tuned with human feedback. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP), External Links: Document Cited by: §2, §3.2.
- [22] (2023) Interleaving retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL), Long Papers, pp. 10014–10037. External Links: Document Cited by: §1, §2.
- [23] (2023) Self-consistency improves chain of thought reasoning in language models. External Links: 2203.11171, Document, Link Cited by: §2.
- [24] (2018) HotpotQA: a dataset for diverse, explainable multi-hop question answering. In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, E. Riloff, D. Chiang, J. Hockenmaier, and J. Tsujii (Eds.), Brussels, Belgium, pp. 2369–2380. External Links: Link, Document Cited by: §4.
