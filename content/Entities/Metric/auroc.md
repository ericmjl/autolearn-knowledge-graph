---
title: "AUROC"
---

AUROC (AUC) is a metric used to score something, reported as a nominal score in evaluations.

**Type:** Metric  
**Also called:** AUC  
**Mentioned in:** 15 notes

## Notes that mention it

- [[Evergreen Notes/a-passing-sufficiency-gate-can-be-an-edit-detector|A passing sufficiency gate can be an edit detector]] — "reaches a nominal AUC of 0.997"
- [[Evergreen Notes/a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]] — "IRIS verifies the backend at 0.99 AUROC"
- [[Evergreen Notes/choose-verifiers-by-decoupled-evidence-not-aggregate-recall|Choose verifiers by decoupled evidence, not aggregate recall]] — "scores 0.72 AUROC on confidence discrimination while Fable 5 med, at lower recall, reaches 0.85"
- [[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]] — "mean AUROC above 0.95 on development datasets"
- [[Source Notes/notes-on-chaincheck-near-perfect-evidence-sufficiency-scores-can-conceal-sensitivity-to|Notes on: ChainCheck: Near-Perfect Evidence-Sufficiency Scores Can Conceal Sensitivity to Construction Artifacts Paired Conditional Contrasts that Expose an Evaluation Confound]] — "reaches a nominal AUC of 0.997"
- [[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]] — "Qwen token-level AP 0.5940 and AUROC 0.9372 on RAGTruth"
- [[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]] — "detected by classifiers with AUC 0.94 (GLM-5.2) and 0.93 (Kimi-K3)"
- [[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]] — "Best probes (Attention, Softmax, Mean) reach mean AUROC over 0.95"
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "while AUROC tends to increase"
- [[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD."
- [[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]] — "with an AUROC of 0.995"
- [[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]] — "Pan et al. (2022) anomaly detectors cap at ~60% AUROC"
- [[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite lead with pooled AUROC near 0.96"
- [[Source Notes/notes-on-verification-trap-understanding-test-time-selection-failures-under-false-premises-in-code|Notes on: Verification Trap: Understanding Test-Time Selection Failures under False Premises in Code Generation]] — "0.846 AUROC"
- [[Evergreen Notes/probe-first-alerts-often-arrive-too-late-to-interrupt-the-action|Probe first alerts often arrive too late to interrupt the action]] — "treat first-alert timing as a first-class metric alongside AUROC and F1"

## Relations

- measures [[Entities/Method/anomaly-detectors|Anomaly detectors]] — "Pan et al. (2022) anomaly detectors cap at ~60% AUROC" ([[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]])
- measures [[Entities/Tool/codex-5.6-sol|Codex 5.6 Sol]] — "the best recall configuration (Codex 5.6 Sol, 99% recall) scores 0.72 AUROC on confidence discrimination" ([[Evergreen Notes/choose-verifiers-by-decoupled-evidence-not-aggregate-recall|Choose verifiers by decoupled evidence, not aggregate recall]])
- measures [[Entities/Method/cortex|CORTEX]] — "CORTEX achieves the best token-level AP and AUROC in every setting (e.g. Qwen token-level AP 0.5940 and AUROC 0.9372 on RAGTruth)" ([[Source Notes/notes-on-cortex-token-level-hallucination-detection-in-rag-via-comparative-internal-representations|Notes on: CORTEX: Token-Level Hallucination Detection in RAG via Comparative Internal Representations]])
- measures [[Entities/Method/entailment-scoring|entailment scoring]] — "Entailment scoring reaches 0.643, 0.523 and 0.560 AUC on HotpotQA, 2WikiMultihopQA and MuSiQue, against 0.951 on single-hop SQuAD." ([[Source Notes/notes-on-paper-page-verification-without-sufficiency-per-chunk-filtering-fails-on-multi-hop-rag|Notes on: Paper page - Verification Without Sufficiency: Per-Chunk Filtering Fails on Multi-Hop RAG, and Decomposition Repairs It]])
- measures [[Entities/Tool/fable-5-med|Fable 5 med]] — "scores 0.72 AUROC on confidence discrimination while Fable 5 med, at lower recall, reaches 0.85" ([[Evergreen Notes/choose-verifiers-by-decoupled-evidence-not-aggregate-recall|Choose verifiers by decoupled evidence, not aggregate recall]])
- measures [[Entities/Tool/gemini-3.1-flash-lite|gemini-3.1-flash-lite]] — "Qwen 3.5 Flash and Gemini 3.1 Flash Lite lead with pooled AUROC near 0.96" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])
- measures [[Entities/Tool/glm-5.2|GLM 5.2]] — "detected by classifiers with AUC 0.94 (GLM-5.2) and 0.93 (Kimi-K3)" ([[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]])
- measures [[Entities/Method/gold-free-verifier-visible-features|gold-free verifier-visible features]] — "gold-free verifier-visible features predict the trap at 0.846 AUROC" ([[Evergreen Notes/choose-verifiers-by-decoupled-evidence-not-aggregate-recall|Choose verifiers by decoupled evidence, not aggregate recall]])
- measures [[Entities/Tool/gpt-5-nano|GPT-5 Nano]] — "GPT-5 Nano trails at pooled AUROC 0.817 with a 0.353 false-positive rate" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])
- measures [[Entities/Tool/kimi-k3|Kimi K3]] — "detected by classifiers with AUC 0.94 (GLM-5.2) and 0.93 (Kimi-K3)" ([[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]])
- measures [[Entities/Method/probe|probe]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets)" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- measures [[Entities/Method/probe|probe]] — "Best probes (Attention, Softmax, Mean) reach mean AUROC over 0.95" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- measures [[Entities/Method/probe|probe]] — "Replacing 50% of LLM monitor calls with probes on SWE-bench for GLM 5.2 drops precision from 0.656 to 0.588 while AUROC tends to increase" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- measures [[Entities/Tool/qwen-3.6-flash|Qwen 3.6-flash]] — "Qwen 3.5 Flash (pooled AUROC 0.962, FPR 0.035, accuracy 0.931)" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])
- measures [[Entities/Method/ret|RET]] — "The fixed RET monitor, trained on synthetic off-policy text processed by the base model, detects and localizes hacking tokens in the updated model's on-policy generations with an AUROC of 0.995." ([[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]])
- measures [[Entities/Method/single-token-sft|single-token SFT]] — "Single-token SFT raises average per-source AUROC from 0.859 to 0.895 (+0.036)" ([[Source Notes/notes-on-rh-detect-a-unified-benchmark-for-reward-hacking-detection|Notes on: RH-Detect: A Unified Benchmark for Reward Hacking Detection]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
