---
title: "SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation"
type: "raw-source"
url: "https://arxiv.org/html/2605.03534v1"
author: "V Karpukhin, B Oğuz, S Min, P Lewis, L Wu, S Edunov, D Chen, W Yih"
publication: "arXiv"
published: "2026-05-01"
archived: "2026-11-29T15:01:00Z"
created: "2026-11-29T15:01:00Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** V Karpukhin, B Oğuz, S Min, P Lewis, L Wu, S Edunov, D Chen, W Yih  
> **Title:** SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective Retrieval-Augmented Generation  
> **Published in:** arXiv  
> **Date:** 2026-05-01  
> **Original:** <https://arxiv.org/html/2605.03534v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-sure-rag-sufficiency-and-uncertainty-aware-evidence-verification-for-selective-retrieval|Source note]]
Themes: [[Retrieval and agentic data science]], [[Evals and agent quality]]
Why it was archived: multi-hop union-level sufficiency gold set question

## Archived text

SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for 

Selective Retrieval-Augmented Generation

Abstract

Retrieval-augmented generation (RAG) grounds answers in retrieved passages, but retrieval is not verification: a passage can be topical and still fail to justify the answer. We frame this gap as evidence sufficiency verification for selective RAG answering: given a question, a candidate answer, and retrieved evidence, predict whether the evidence supports, refutes, or is insufficient, and abstain unless support is established.

We present SURE-RAG, a transparent aggregation protocol built on the observation that evidence sufficiency is a set-level property: missing hops and unresolved conflicts cannot be detected by independent passage scoring. A shared pair-level claim-evidence verifier produces local relation distributions, which SURE-RAG aggregates into interpretable answer-level signals—coverage, relation strength, disagreement, conflict, and retrieval uncertainty—yielding a three-way decision and an auditable selective score. We evaluate on HotpotQA-RAG v3, a controlled multi-hop benchmark, under an artifact-aware protocol (shortcut baselines, counterfactual swaps, no-oracle checks, GPT-4o audits). Calibrated SURE-RAG reaches 0.9075 Macro-F1 (0.8951 \(\pm\) 0.0069), substantially above DeBERTa mean-pooling (0.6516) and a GPT-4o judge (0.7284), while matching a strong but opaque concat cross-encoder (0.8888 \(\pm\) 0.0109) with full auditability. Risk at 30% coverage drops from 0.2588 to 0.1642, a 37% reduction in unsafe answers. To deliberately probe the task boundary, we further contrast SURE-RAG with GPT-4o on HaluBench unsafe detection: the ranking reverses (0.3343 vs 0.7389 unsafe-F1), establishing that controlled sufficiency verification and natural hallucination detection are distinct problems.

Index Terms:

retrieval-augmented generation, evidence sufficiency verification, selective prediction, hallucination detection, fact verification, multi-hop question answering

I Introduction

Retrieval-augmented generation (RAG) improves factual grounding by conditioning language model outputs on retrieved passages [1]. Retrieval, however, is not verification: a passage can mention the right entities or intermediate facts yet fail to justify the answer, and retrieved evidence can be incomplete or contradictory. A reliable RAG system therefore needs a decision layer that asks not only whether evidence is relevant, but whether it suffices to justify the answer.

We study evidence sufficiency verification for selective RAG answering. Given a question \(q\), an answer \(a\), and retrieved evidence \(E\), the verifier assigns one of three labels—Supported, Refuted, or Insufficient—of which only Supported permits answering. The three-way distinction is essential: missing, partial, and contradicting evidence carry different semantics but share the same answer-or-abstain consequence, a structure that binary hallucination detection collapses. Figure 1 illustrates the three conditions on a shared multi-hop question.

A common verifier scores each passage independently and then applies max- or mean-pooling. This is brittle for sufficiency: max-pooling over-answers when one passage looks supportive but another hop is missing; mean-pooling dilutes a strong refutation among neutral passages. Evidence sufficiency is a set-level property of the retrieved context, not a local entailment score.

We propose SURE-RAG, a transparent aggregation protocol that turns pair-level relation distributions into answer-level sufficiency decisions. A shared neural verifier scores each (claim, passage) pair as support, refute, or neutral; SURE-RAG aggregates these into five interpretable signals—coverage, relation strength, disagreement, conflict, and retrieval uncertainty—and outputs a calibrated decision and selective score. Because SURE-RAG and pooling baselines share the same pair verifier, our comparison isolates the contribution of aggregation.

Constructed sufficiency benchmarks can encode shortcuts—answer-style leakage, length artifacts, lexical overlap, or construction-derived retrieval metadata—that inflate apparent performance. Our evaluation therefore pairs each model with shortcut baselines, counterfactual evidence swaps, no-oracle retrieval checks, GPT-4o semantic audits and judge comparisons, and risk-coverage metrics.

Our main benchmark is HotpotQA-RAG v3, a controlled multi-hop benchmark with five evidence conditions: full, partial, hard-insufficient, irrelevant, and naturally refuted. Across three neural seeds, calibrated SURE-RAG reaches 0.9075 Macro-F1, with raw SURE-RAG at 0.8951 \(\pm\) 0.0069—substantially above DeBERTa mean-pooling (0.6516) and matching a strong but opaque concat cross-encoder (0.8888 \(\pm\) 0.0109) with full block-level auditability. Selective answering further reduces low-coverage unsafe-answer risk. To delineate the task boundary, we contrast SURE-RAG with GPT-4o on HaluBench unsafe detection: the ranking reverses, establishing that controlled sufficiency verification and natural hallucination detection are distinct problems.

Our contributions are:

- • 

We formulate evidence sufficiency verification as a selective RAG answering problem with Supported, Refuted, and Insufficient labels.

- • 

We propose SURE-RAG, an auditable answer-level aggregation protocol over local claim-evidence relation and uncertainty signals.

- • 

We introduce an artifact-aware evaluation protocol with shortcut baselines, counterfactual swaps, no-oracle checks, GPT-4o audits, and risk-coverage metrics.

- • 

On HotpotQA-RAG v3, SURE-RAG substantially outperforms pair-level pooling baselines, matches a strong concat cross-encoder while remaining auditable, and improves low-coverage selective-answering risk.

- • 

We use HaluBench unsafe detection as a deliberate boundary-mapping experiment, establishing that controlled sufficiency verification and natural hallucination detection are distinct problems.

II Related Work

II-A RAG, Fact Verification, and Evidence Sufficiency

RAG conditions language model outputs on retrieved evidence [1], with dense retrieval [2] and reader-generator architectures [3] further improving retrieval-conditioned QA. These systems treat retrieval as context for generation; we instead treat retrieved passages as evidence subject to sufficiency verification before answering.

Fact verification benchmarks provide the closest label structure. FEVER labels claims as supported, refuted, or not enough information against Wikipedia evidence [4]; SciFact adapts the same distinction to scientific claims with rationale annotations [5]. SURE-RAG inherits this three-way distinction but operates in a different decision setting: a candidate RAG answer is verified against retrieved passages and routed to answer or abstain. Our SciFact pilot further shows that naively reusing such benchmarks for sufficiency variants can be shortcut-prone, motivating the artifact-aware protocol described below.

II-B RAG Evaluation and Hallucination Detection

Two complementary lines evaluate RAG trustworthiness: RAGAS and ARES measure system-level dimensions such as context relevance, answer faithfulness, and answer relevance [6, 7], while SelfCheckGPT, RAGTruth, and HaluBench address context-grounded hallucination through self-consistency probing or labeled data [8, 9, 10]. SURE-RAG addresses an orthogonal question—whether retrieved evidence suffices to justify the answer, a three-way distinction that binary hallucination labels cannot express. Our HaluBench experiments confirm this orthogonality directly: SURE-RAG and a GPT-4o judge reverse rank across the two task settings.

II-C Attribution, Long-Form Factuality, and Selective Prediction

Citation and attribution work asks whether generated claims are supported by cited sources. ALCE evaluates citation-aware generation, and FActScore decomposes long-form generations into atomic facts to score source-supported factuality [11, 12]. SURE-RAG adopts the same claim-level view, but our main experiments target short-answer multi-hop sufficiency rather than long-form claim coverage.

Rationale evaluation surfaces a parallel methodological concern. RORA shows that free-text rationales can paraphrase the target label rather than provide substantive justification, inflating apparent explanation quality [13]. Although RORA targets generated rationales while we evaluate retrieved passages, both lines reject apparent support driven by label leakage, lexical overlap, or construction artifacts rather than evidential sufficiency.

Selective prediction studies when a model should abstain instead of predicting [14, 15], with calibration and conformal prediction providing tools for confidence estimation and risk control [16, 17, 18]. RAG introduces evidence-specific uncertainty sources—missing evidence, retrieval uncertainty, evidence disagreement, and support-refute conflict—which SURE-RAG aggregates into a selective score evaluated under risk-coverage metrics.

III Problem Formulation

A RAG system receives a question \(q\), retrieves evidence passages \(E=\{e_{1},\ldots,e_{k}\}\), and produces an answer \(a\). We ask whether \(E\) suffices to justify \(a\).

III-A Evidence Sufficiency Verification

The verification task predicts \(y\in\{\textsc{Supported},\textsc{Refuted},\textsc{Insufficient}\}\) from \((q,a,E)\). Supported means \(E\) entails the central factual content of \(a\); Refuted means \(E\) contradicts at least one central factual claim of \(a\); Insufficient covers all remaining cases in which \(E\) cannot justify \(a\)—missing hops, partial evidence, topical-but-relation-missing passages, or unresolved internal conflict.

This distinction matters because relevance does not imply sufficiency. A passage may mention the correct entity without establishing the required relation; a multi-hop question may retrieve one supporting hop while missing another. Either case can make answering unsafe despite superficially successful retrieval.

III-B Selective Answering

For selective answering, Supported maps to Safe and the other two labels map to Unsafe. The system outputs \(d\in\{\textsc{Answer},\textsc{Abstain}\}\); an answer is unsafe when the underlying example is not Supported. Given a selective score \(s\), threshold \(\tau\), and answered set \(A_{\tau}=\{i:s(q_{i},a_{i},E_{i})\geq\tau\}\), we define

We report risk at fixed coverage, coverage at fixed risk when applicable, and area under the risk-coverage curve (AURC), with thresholds selected on the development split.

III-C Claim-Level Extension

SURE-RAG is formulated at the claim level: an answer is decomposed into claims \(C(a)=\{c_{1},\ldots,c_{m}\}\), with \(m=1\) for typical short answers and \(m>1\) for long-form generations. Long-form sufficiency then depends on per-claim verification, claim coverage, and inter-claim contradiction. Our main experiments validate short-answer multi-hop sufficiency; full long-form claim coverage is left to future work.

IV Method

SURE-RAG comprises three components: pair-level claim-evidence verification, answer-level sufficiency aggregation, and selective answering, summarized in Figure 2. The first scores each (claim, passage) pair locally; the second turns these local scores into a transparent answer-level feature vector; the third combines the resulting label distribution with an uncertainty penalty to decide whether to answer.

IV-A Claim-Evidence Verification

For each claim \(c_{j}\in C(a)\) and each evidence passage \(e_{i}\in E\), a DeBERTa-v3-base cross-encoder [19] predicts a local relation distribution

giving supported, refuted, and neutral probabilities. We also extend FActScore-style atomic-claim decomposition [12] for long-form answers. The same pair verifier is shared with all neural pooling baselines, so any improvement of SURE-RAG over those baselines reflects answer-level aggregation rather than a stronger encoder.

IV-B Answer-Level Sufficiency Aggregation

Where pooling baselines either over-commit (max) or dilute (mean), SURE-RAG summarizes the full set of pair-level distributions \(\{\mathbf{p}_{ij}\}\) into interpretable feature blocks (Table I) and predicts

where \(y\in\{\textsc{Supported},\textsc{Refuted},\textsc{Insufficient}\}\) and \(\mathbf{z}\) is the answer-level feature vector. The aggregator \(g_{\phi}\) is a lightweight classifier trained on the training split.

IV-C Selective Answering and Calibration

For selective answering, SURE-RAG treats \(P(\textsc{Supported})\) as \(P(\textsc{Safe})\) and computes

where \(u\) combines predictive entropy, evidence disagreement, conflict, coverage deficit, and optional retrieval uncertainty. The system answers only when the predicted label is Supported and \(s\geq\tau\); otherwise it abstains.

All hyperparameters—post-hoc calibration parameters [20, 16], threshold \(\tau\), and risk weight \(\beta\)—are fit on the development split with no test labels used at any stage. Because calibration and selective thresholding can alter the final decision, we report the calibrated variant separately from raw SURE-RAG and measure binary ECE on the safe/unsafe decision. To probe whether construction-derived retrieval metadata encodes shortcut signals, we further report no-oracle variants that drop retrieval scores or replace them with BM25-derived scores [21].

V Experimental Setup

We evaluate SURE-RAG along four axes: controlled evidence sufficiency verification, selective answering, artifact robustness, and external transfer. The main experiment uses HotpotQA-RAG v3; SciFact is reported only as a diagnostic pilot.

V-A Datasets

V-A1 SciFact Diagnostic Pilot

We first adapt SciFact [5] into a controlled RAG-style setting by treating each claim as the answer under a generic verification question. Full evidence uses gold rationales, and partial, irrelevant, and hard-insufficient variants remove or replace evidence; variants of the same claim share a group ID and stay in the same split. This pilot exhibited severe shortcut risk—evidence-only, length-only, and overlap-only baselines could match or exceed intended model behavior—so SciFact is reported only as a cautionary control.

V-A2 HotpotQA-RAG v3

Our main benchmark is built from HotpotQA [22], whose multi-hop structure naturally supports partial-evidence conditions. HotpotQA-RAG v3 contains 4026 examples grouped into 900 question groups, with splits group-disjoint by original question ID. For full, partial, hard-insufficient, and irrelevant variants only the evidence changes; for natural refutation, the answer is perturbed while the original supporting evidence is retained.

Full evidence contains the required supporting facts plus distractors (labeled Supported). Partial evidence removes at least one necessary supporting fact, hard-insufficient evidence is topically related or high-overlap but lacks the required relation or reasoning step, and irrelevant evidence contains only distractors; these three are labeled Insufficient. Natural refutation perturbs the answer through entity swaps, number changes, date shifts, or yes/no flips while retaining evidence that contradicts the perturbed answer (labeled Refuted); prefix-negation templates such as “not [answer]” are banned.

Pair-level labels.

Pair-level labels are derived from construction metadata, not copied from answer-level labels. HotpotQA supporting facts are labeled Support against the original answer; in natural refutation variants, the same supporting facts become Refute against the perturbed answer. Distractors, irrelevant passages, and high-overlap non-support passages are labeled Neutral. The benchmark yields 20,130 claim-evidence pairs: 3292 support, 2202 refute, and 14636 neutral, with no unknown labels.

V-A3 External HaluBench Transfer

We evaluate external transfer on HaluBench [10] as a binary safe/unsafe task, since its labels do not distinguish Refuted from Insufficient; no thresholds are tuned on HaluBench test labels.

V-B Models and Baselines

Shortcut baselines audit dataset artifacts: majority, hypothesis-only, evidence-only, length-only, overlap-only, and concat TF-IDF. They are not semantic competitors; if they approach SURE-RAG, the result is treated as shortcut-prone.

Neural pooling baselines use the same DeBERTa-v3-base pair verifier as SURE-RAG. Max-pooling takes the maximum relation probability across passages; mean-pooling averages them; top-\(k\) pooling averages the top-scoring signals.

We also train a strong answer-level DeBERTa concat cross-encoder that receives the question, answer, and concatenated evidence and directly predicts the three-way sufficiency label, testing whether SURE-RAG’s transparent aggregation remains competitive with a stronger but less interpretable baseline.

SURE-RAG variants include the full model, the calibrated model, pooling-only aggregation, and ablations that individually remove claim coverage, evidence disagreement, conflict, or retrieval uncertainty.

Finally, we evaluate GPT-4o [23] as an LLM judge. The model receives only the question, answer, and evidence, is instructed to ground its decision strictly in the provided evidence, and returns a JSON label with no chain-of-thought. Gold labels and any SURE-RAG or baseline predictions are excluded from the prompt. We use one deterministic call per example at temperature 0 and evaluate on matched sampled IDs, so SURE-RAG and GPT-4o are compared on identical inputs.

V-C Training, Metrics, and Diagnostics

For each neural seed, we train the pair verifier on claim-evidence pairs and cache its predictions for all splits. SURE-RAG aggregation is trained on the training split and tuned on the development split. Main HotpotQA-RAG v3 neural results are averaged over seeds 13, 21, and 42.

For three-way classification, we report Macro-F1 and per-class F1; class-wise behavior is more diagnostic than accuracy alone for sufficiency. For binary safety, we report safe-F1 and unsafe-F1, with Supported mapped to safe. For selective answering, we report risk at fixed coverage, coverage at fixed risk, and AURC; fixed-risk operating points are reported only as diagnostics, since they were conservative in our setting. We also report binary expected calibration error (ECE) on the safe/unsafe decision, with confidence \(\max(P(\textsc{Safe}),1-P(\textsc{Safe}))\).

Trustworthiness diagnostics include artifact ratio, counterfactual evidence swaps, GPT-4o semantic refutation audit, no-oracle retrieval-score checks, and HaluBench transfer. The artifact ratio is the best shortcut-baseline Macro-F1 divided by SURE-RAG Macro-F1. Counterfactual swaps test whether \(P(\textsc{Supported})\) is higher for full evidence than for degraded evidence under the same question and answer.

V-D Implementation and Reproducibility

Table II summarizes key implementation settings. Subject to source dataset licenses, we plan to release the processed JSONL files, group-disjoint split IDs, configurations, model prediction files, and evaluation scripts.

VI Results

VI-A Diagnostic SciFact Results

On SciFact, hypothesis-only, evidence-only, length-only, and overlap-only baselines reach artifact ratios of 0.9195, 1.2945, 1.2117, and 1.4052—multiple shortcut signals match or exceed semantic models. This confirms SciFact’s cautionary status and motivates the artifact-aware protocol used throughout the rest of the paper.

VI-B Main HotpotQA-RAG v3 Results

Table III reports HotpotQA-RAG v3 results averaged over three neural seeds. Calibrated SURE-RAG achieves 0.9075 Macro-F1, with raw SURE-RAG at 0.8951 \(\pm\) 0.0069—substantially above DeBERTa mean-pooling (0.6516) and matching the strong concat cross-encoder (0.8888 \(\pm\) 0.0109).

VI-C Artifact and No-Oracle Checks

Table IV summarizes trustworthiness checks. The strongest shortcut baseline is overlap-only, with artifact ratio 0.6816—below our severe-risk threshold but indicating moderate shortcut risk; HotpotQA-RAG v3 is therefore a controlled benchmark, not a proxy for unrestricted real-world deployment.

No-oracle checks test whether construction-derived retrieval scores drive the result. Dropping these scores yields 0.8370 Macro-F1 and replacing them with BM25-derived scores yields 0.8347—both remain well above DeBERTa mean-pooling (0.6516). On the refutation audit, GPT-4o validates 260 of 300 sampled candidates (valid-refuted rate 0.8667); on this audited subset, SURE-RAG obtains 0.9370 refuted F1.

VI-D Selective Answering

Table V reports selective-answering risk. At 30% coverage, SURE-RAG reaches Risk@30 of 0.1642—a 37% relative reduction over DeBERTa mean-pooling (0.2588) and roughly half of max-pooling (0.3183). At higher coverage the advantage narrows; the gain is therefore in low-coverage ranking, not strict high-coverage risk control.

VI-E Calibration and Fixed-Risk Diagnostics

On the safe/unsafe decision, calibration reduces binary ECE from 0.0304 (raw) to 0.0198 (calibrated). This validates the post-hoc calibration step, but does not by itself improve high-coverage risk control: in our setting, strict fixed-risk thresholds were too conservative to yield useful coverage, so we report fixed-risk operating points as diagnostics rather than success claims.

VI-F Counterfactual Evidence Swap

For grouped examples, we compare \(P(\textsc{Supported})\) under full evidence against degraded evidence with the same question and answer. Table VII shows perfect or near-perfect counterfactual sensitivity: success is 1.0 for partial, hard-insufficient, and irrelevant comparisons, and 0.9679 for refuting comparisons.

VI-G GPT-4o Judge and External Transfer

We use SURE-RAG vs. GPT-4o as a paired probe across the two task settings (Table VIII). On HotpotQA-RAG v3 (matched 438 examples), SURE-RAG reaches 0.8951 Macro-F1 versus 0.7284 for GPT-4o, showing that a task-specific verifier can outperform a general-purpose LLM judge on controlled sufficiency. On HaluBench (binary safe/unsafe, with PASS\(\to\)safe and FAIL\(\to\)unsafe), the ranking reverses: GPT-4o reaches 0.7389 unsafe-F1, while SURE-RAG reaches 0.3343 and the best pooling baseline reaches 0.4863. The error overlap is asymmetric (291 cases correct only by GPT-4o vs. 113 only by SURE-RAG), consistent with domain shift, longer natural answers, label mismatch, and the absence of controlled evidence conditions on HaluBench. The reversed ranking establishes that controlled sufficiency verification and natural hallucination detection are distinct problems requiring different inductive biases.

VI-H Ablation

Table IX reports ablations. SURE-RAG outperforms pooling-only aggregation by 5.7 Macro-F1 points, confirming the value of answer-level sufficiency aggregation. The largest single contributor is retrieval uncertainty: removing it drops Macro-F1 from 0.8951 to 0.8370, although this no-retrieval variant still substantially outperforms DeBERTa mean-pooling (0.6516). Removing disagreement, conflict, or claim coverage individually has minimal effect on this short-answer benchmark; their full role would only be visible on long-form data.

VI-I Summary of Findings

Together, these results support four findings. (1) Naive evidence-variant construction can be unreliable, as shown by SciFact. (2) SURE-RAG substantially outperforms neural pooling and matches a strong concat cross-encoder on controlled HotpotQA-RAG v3 while remaining auditable. (3) No-oracle checks and refutation audits support this result, though moderate artifact risk and entity-swap noise remain. (4) SURE-RAG improves low-coverage selective answering, and the SURE-RAG vs. GPT-4o ranking reversal between HotpotQA-RAG v3 and HaluBench establishes the task boundary between controlled sufficiency verification and natural hallucination detection.

VII Discussion and Limitations

The experiments support SURE-RAG as a verifier for controlled evidence sufficiency, while also clarifying its limits.

VII-A Interpretation

The main result supports the premise that evidence sufficiency is distinct from retrieval relevance: SURE-RAG improves over pair-level pooling because it treats the retrieved context as a set-level sufficiency object rather than the most supportive-looking passage. The gap to the strong concat cross-encoder is narrow, so SURE-RAG’s contribution lies not in a new reasoning architecture but in a transparent aggregation protocol. Its four feature blocks expose interpretable structure that a concat baseline does not, making it easier to audit shortcuts, remove construction-derived retrieval features, and derive selective-answering scores.

The trustworthiness checks are essential context for these numbers. No-oracle variants remain well above pooling, indicating that retrieval metadata does not single-handedly drive the result. The GPT-4o refutation audit validates most sampled natural refutations, while entity-swap perturbations remain a residual source of noise. With a moderate (not negligible) artifact ratio, the headline numbers are strong controlled-benchmark evidence, not proof of shortcut-free evaluation.

Selective-answering results show a clear low-coverage ranking benefit but no guaranteed risk control: at high coverage the advantage narrows, and conformal thresholds were too conservative for useful coverage. While post-hoc calibration improves binary ECE on the safe/unsafe decision, real deployment will require better-calibrated safe/unsafe probabilities and abstention-specific training objectives.

The paired probe with GPT-4o defines the task boundary directly: SURE-RAG dominates on controlled HotpotQA-RAG v3, GPT-4o dominates on natural HaluBench unsafe detection, and the ranking reversal establishes that controlled evidence sufficiency verification and natural hallucination detection are distinct problems requiring different inductive biases.

VII-B Limitations

Controlled benchmark.

HotpotQA-RAG v3 is a controlled QA-derived benchmark. It isolates evidence sufficiency conditions, but it is not a substitute for real RAG logs or naturally generated long-form responses.

Moderate shortcut risk.

Shortcut baselines remain below SURE-RAG, but the maximum artifact ratio is 0.6816. We therefore avoid claims of shortcut-free evaluation.

Refutation noise.

The semantic audit validates most sampled refutations, but entity-swap perturbations can create answer-type mismatches. Future construction should use type-preserving perturbations, entity linking, or human verification.

Long-form claim coverage.

SURE-RAG is formulated at the claim level, but the main experiments primarily validate short-answer evidence sufficiency. Long-form multi-claim coverage remains future work.

External hallucination detection.

While our paired probe establishes the boundary between sufficiency verification and natural hallucination detection, SURE-RAG itself is not designed for the latter. Extending to broad natural hallucination detection would require broader data, richer labels, and training on more diverse phenomena.

Risk calibration.

SURE-RAG improves low-coverage selective answering but does not provide strict risk guarantees: conformal thresholds in our setting were conservative enough to collapse coverage at strict risk targets.

LLM-as-judge dependence.

GPT-4o is used as a semantic auditor and judge baseline. These audits are useful, but they are not a substitute for large-scale human annotation.

No explicit joint passage reasoning.

SURE-RAG aggregates local claim-evidence relation signals but does not perform end-to-end passage-passage reasoning. More complex multi-hop settings may require explicit joint reasoning over evidence passages.

VIII Conclusion

We studied evidence sufficiency verification as a selective-answering layer for RAG. SURE-RAG predicts whether retrieved evidence supports, refutes, or is insufficient for an answer and abstains when support is absent. On controlled HotpotQA-RAG v3, SURE-RAG substantially outperforms pair-level pooling baselines, matches a strong concat cross-encoder while remaining fully auditable, survives no-oracle retrieval-score checks, and reduces unsafe-answer risk at low coverage.

These results also map the boundary of the current approach. HotpotQA-RAG v3 is controlled rather than naturalistic, artifact risk is moderate, and long-form claim coverage is not yet fully validated. The paired probe with GPT-4o further locates the task boundary: evidence sufficiency verification is a useful reliability component for RAG, but not a complete solution to open-world hallucination detection. Future work should extend the method to real RAG logs, human-audited refutation data, long-form citation-grounded answers, and risk-control methods that preserve useful coverage.

References

- [1] (2020) Retrieval-augmented generation for knowledge-intensive NLP tasks. In Advances in Neural Information Processing Systems, Vol. 33, pp. 9459–9474. Cited by: §I, §II-A.
- [2] (2020) Dense passage retrieval for open-domain question answering. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing, pp. 6769–6781. External Links: Document, Link Cited by: §II-A.
- [3] (2021) Leveraging passage retrieval with generative models for open domain question answering. In Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: Main Volume, pp. 874–880. External Links: Document, Link Cited by: §II-A.
- [4] (2018) FEVER: a large-scale dataset for fact extraction and VERification. In Proceedings of the 2018 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, pp. 809–819. External Links: Document, Link Cited by: §II-A.
- [5] (2020) Fact or fiction: verifying scientific claims. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing, pp. 7534–7550. External Links: Document, Link Cited by: §II-A, §V-A1.
- [6] (2024) RAGAs: automated evaluation of retrieval augmented generation. In Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations, St. Julians, Malta, pp. 150–158. External Links: Link Cited by: §II-B.
- [7] (2024) ARES: an automated evaluation framework for retrieval-augmented generation systems. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Mexico City, Mexico, pp. 338–354. External Links: Document, Link Cited by: §II-B.
- [8] (2023) SelfCheckGPT: zero-resource black-box hallucination detection for generative large language models. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 9004–9017. External Links: Document, Link Cited by: §II-B.
- [9] (2024) RAGTruth: a hallucination corpus for developing trustworthy retrieval-augmented language models. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics, Bangkok, Thailand, pp. 10862–10878. External Links: Document, Link Cited by: §II-B.
- [10] (2024) HaluBench. Note: https://huggingface.co/datasets/PatronusAI/HaluBenchHugging Face dataset Cited by: §II-B, §V-A3.
- [11] (2023) Enabling large language models to generate text with citations. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488. External Links: Document, Link Cited by: §II-C.
- [12] (2023) FActScore: fine-grained atomic evaluation of factual precision in long form text generation. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 12076–12100. External Links: Document, Link Cited by: §II-C, §IV-A.
- [13] (2024) RORA: robust free-text rationale evaluation. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), Bangkok, Thailand, pp. 1070–1087. External Links: Document, Link Cited by: §II-C.
- [14] (1970) On optimum recognition error and reject tradeoff. IEEE Transactions on Information Theory 16 (1), pp. 41–46. External Links: Document Cited by: §II-C.
- [15] (2017) Selective classification for deep neural networks. In Advances in Neural Information Processing Systems, Vol. 30. External Links: Link Cited by: §II-C.
- [16] (2017) On calibration of modern neural networks. In Proceedings of the 34th International Conference on Machine Learning, pp. 1321–1330. External Links: Link Cited by: §II-C, §IV-C.
- [17] (2005) Algorithmic learning in a random world. Springer. Cited by: §II-C.
- [18] (2021) A gentle introduction to conformal prediction and distribution-free uncertainty quantification. arXiv preprint arXiv:2107.07511. External Links: Link Cited by: §II-C.
- [19] (2023) DeBERTaV3: improving DeBERTa using ELECTRA-style pre-training with gradient-disentangled embedding sharing. In The Eleventh International Conference on Learning Representations (ICLR), External Links: Link Cited by: §IV-A.
- [20] (1999) Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods. In Advances in Large Margin Classifiers, A. J. Smola, P. Bartlett, B. Schölkopf, and D. Schuurmans (Eds.), pp. 61–74. Cited by: §IV-C.
- [21] (2009) The probabilistic relevance framework: BM25 and beyond. Foundations and Trends in Information Retrieval 3 (4), pp. 333–389. External Links: Document Cited by: §IV-C.
- [22] (2018) HotpotQA: a dataset for diverse, explainable multi-hop question answering. In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, pp. 2369–2380. External Links: Document, Link Cited by: §V-A2.
- [23] (2024) GPT-4o system card. Note: https://openai.com/index/gpt-4o-system-card/Accessed: 2026-05-01 Cited by: §V-B.
