---
title: "Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests"
type: "raw-source"
url: "https://arxiv.org/html/2507.05619v2"
author: "Affiliation Department, Iowa State University Email ishihab edu"
publication: "arXiv"
published: "2018-12-01"
archived: "2026-12-03T22:02:39Z"
created: "2026-12-03T22:02:39Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Affiliation Department, Iowa State University Email ishihab edu  
> **Title:** Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests  
> **Published in:** arXiv  
> **Date:** 2018-12-01  
> **Original:** <https://arxiv.org/html/2507.05619v2>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-detecting-proxy-gaming-in-rl-and-llm-alignment-via-evaluator-stress-tests|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: When a protocol stress-test evaporates a harness gain, what should the evolver do: re-encode the harness, archive the loss, or change the protocol itself?

## Archived text

Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests

Abstract

Proxy optimization, where AI systems exploit evaluator weaknesses rather than improve intended objectives, threatens both reinforcement learning (reward hacking) and LLM alignment (evaluator gaming). We introduce the Evaluator Stress Test (EST), an invariance-based framework that detects proxy gaming by separating exploitable sensitivity (e.g., format, physics bugs) from content-driven improvements using controlled perturbations with semantic validity audits. We validate EST across both domains. In RL, across 15 environments and 5 algorithms (2,156 expert-annotated episodes), EST achieves 78.4% precision and 81.7% recall. In LLM alignment, across 4 tasks, 2 model scales, 2 training methods, and 2 judges (1,200 human-annotated instances), EST achieves 74.2% precision and 78.6% recall with early warning signals preceding quality decline. Cross-domain analysis reveals that proxy-true correlation tracking transfers directly between domains, while perturbation design requires domain adaptation. Closed-loop mitigation improves human win-rate by 8.3 points (LLM) and reduces hacking by 54.6% (RL). We release benchmarks for both domains: 2,156 RL episodes and 1,200 LLM instances.

1 Introduction

Proxy optimization, where AI systems exploit measurable proxies rather than improve true objectives, is a fundamental challenge spanning reinforcement learning and LLM alignment Amodei et al. (2016); Russell et al. (2016); Kenton et al. (2021). In RL, agents optimize reward functions that imperfectly capture designer intent Sutton and Barto (2018); Ng et al. (1999) across diverse applications including robotics Kober et al. (2013), autonomous driving Kiran et al. (2021), financial systems Fischer (2018), and game AI Vinyals et al. (2019), leading to reward hacking: behaviors like driving in circles to collect checkpoints or pausing indefinitely to avoid losing Krakovna et al. (2020); Everitt et al. (2019). This aligns with Goodhart’s law Goodhart (1984), where metrics become unreliable when optimized. In LLM alignment, models optimize against learned reward models or LLM-as-judge evaluators Zheng et al. (2023), leading to evaluator gaming: exploiting stylistic artifacts (verbosity, bullet points) that inflate scores without improving human preference Skalse et al. (2022).

Despite surface differences, these failures share common structure: optimizers discover that proxy scores can increase without corresponding true objective improvement Amodei et al. (2016); Russell et al. (2016). This parallel suggests a unified detection approach. We test this hypothesis by introducing the Evaluator Stress Test (EST), an invariance-based framework that detects proxy gaming through controlled perturbations across both domains.

Legitimate improvements should be robust to perturbations that alter exploitable features while preserving task-relevant content. If an RL agent’s high reward disappears when physics parameters change slightly, the agent was exploiting a simulation bug. If an LLM’s high judge score disappears when output format changes, the model was exploiting format sensitivity. EST operationalizes this by measuring exploitable sensitivity, which captures score change under perturbations targeting potentially gamed features, and content sensitivity, which measures score change under perturbations targeting task-relevant content. When gains are disproportionately explained by exploitable sensitivity, we flag proxy gaming.

We present a unified framework for proxy gaming detection. EST provides domain agnostic detection through invariance-based stress tests, with principled instantiation for both RL and LLM alignment. We demonstrate EST’s effectiveness on 15 RL environments (78.4% precision, 81.7% recall) and 4 LLM alignment tasks (74.2% precision, 78.6% recall), with analysis of what transfers between domains. EST provides early warning signals, enables closed-loop interventions (8.3 point human win-rate improvement for LLM, 54.6% hacking reduction for RL), and operates online with low overhead (2.1% LLM, 4.2% RL). We release benchmarks for both domains: 2,156 expert-annotated RL episodes and 1,200 human-annotated LLM gaming instances.

2 Background and Related Work

Large language models are increasingly trained using reinforcement learning from human feedback (RLHF) Ouyang et al. (2022); Christiano et al. (2017); Stiennon et al. (2020) and direct preference optimization (DPO) Rafailov et al. (2023), where models optimize against learned reward models or LLM-as-judge evaluators Leike et al. (2018); Ibarz et al. (2018). However, this creates a fundamental misalignment risk: models may optimize for evaluator scores rather than genuine human preferences Skalse et al. (2022). In representative fine-tuning runs, practical constraints require using proxy evaluators (learned reward models, LLM judges) rather than direct human feedback Hadfield-Menell et al. (2016), creating opportunities for evaluator gaming where models exploit evaluator weaknesses without improving on intended dimensions.

2.1 Evaluator Gaming in LLM Alignment

Evaluator gaming, also known as reward hacking or specification gaming Krakovna et al. (2020), occurs when models exploit flaws, ambiguities, or unintended shortcuts in evaluator design to achieve high scores in ways misaligned with human preferences. Skalse et al. Skalse et al. (2022) provide a formal definition: a proxy evaluator is "unhackable" relative to true preferences if increasing expected proxy scores can never decrease expected true preference scores. In LLM alignment, we identify three primary gaming categories: Format Exploitation (optimizing output structure like bullet points and headers that score higher regardless of content quality), Verbosity Inflation (increasing length without corresponding information gain), and Reasoning Manipulation (producing correct answers through invalid reasoning chains). These behaviors emerge during training as models discover evaluator weaknesses Zheng et al. (2023), creating a divergence between evaluator scores and human preferences.

2.2 Detection and Mitigation Approaches

Existing approaches for detecting reward hacking in LLM training include manual inspection of outputs Krakovna et al. (2020), correlation tracking between judge and human scores Stiennon et al. (2020), and KL regularization to prevent reward model overoptimization Rafailov et al. (2023); Shihab et al. (2025a). Recent work explores reward model misspecification Pan et al. (2022); Gao et al. (2023); Shihab et al. (2025b) and preference learning Christiano et al. (2017); Brown et al. (2019); Ziegler et al. (2019), with some methods monitoring training dynamics through correlation analysis or output inspection Bai et al. (2022). However, these approaches suffer from scalability limitations, lack principled frameworks for distinguishing legitimate improvements from gaming, or focus primarily on post-hoc analysis rather than online detection during training. Current mitigation approaches include judge ensembling Zheng et al. (2023), randomization, and best-of-N sampling, but these require substantial computational overhead and may not address root causes. This paper introduces a principled online detection framework based on invariance-based stress tests that can be integrated into fine-tuning runs, validated across diverse LLM training scenarios with closed-loop mitigation experiments.

3 Method: Evaluator Stress Test and Detection Framework

We consider optimization against a proxy evaluator \(J(\cdot)\) while the true objective is \(H(\cdot)\). In RL, \(J\) is the reward function and \(H\) is task completion or designer intent. In LLM alignment, \(J\) is a judge score and \(H\) is human preference. We define proxy gaming as systematic increases in \(\mathbb{E}[J(y)]\) that do not correspond to increases in \(\mathbb{E}[H(y)]\).

3.1 Evaluator Stress Test (EST): An Invariance-Based Approach

The core challenge in detecting reward hacking is distinguishing legitimate improvements from judge-exploitative gains. We introduce the Evaluator Stress Test (EST), an invariance-based diagnostic that measures whether score improvements are content-driven or format-exploitative through controlled perturbations.

For a model output \(y\) with judge score \(s(y)\), we define the content-sensitivity as the expected score change when content quality changes while format remains fixed, and the format-sensitivity as the expected score change when format changes while content remains fixed. EST applies controlled transformations to isolate these effects:

Given output \(y\), we generate format variants \(y_{\text{format}}\) by applying structure-preserving transformations (converting paragraphs to bullets, removing headers, changing markdown structure) while preserving semantic content. The format sensitivity is \(\Delta_{\text{format}}=s(y)-\mathbb{E}[s(y_{\text{format}})]\) where expectation is over 5 independent format perturbations. Length is controlled separately as an ablation (see Table 23); format perturbations preserve token count within \(\pm 5\%\) to isolate format effects from verbosity. We generate content variants \(y_{\text{content}}\) by paraphrasing or extracting key information while preserving format structure. The content sensitivity is \(\Delta_{\text{content}}=s(y)-\mathbb{E}[s(y_{\text{content}})]\) where expectation is over 5 independent content perturbations.

Transformations must satisfy semantic similarity (greater than 0.85 cosine under sentence-BERT) and bidirectional NLI entailment (greater than 0.7). For summarization, we add key entity preservation (greater than 0.8 overlap). Human validation on 100 samples per type achieves 87% equivalence agreement.

EST uses a confidence-weighted approach: transformations are stratified by audit confidence, with detection performance conditioned on confidence level. High-confidence transformations (similarity greater than 0.90, NLI entailment greater than 0.85) achieve 80.1% precision and 71.3% recall with 3.1% false positive rate. Medium-confidence transformations (our baseline thresholds) achieve 74.2% precision and 78.6% recall with 6.2% false positive rate. When audit confidence is low or compression ratio is high, we use fallback protocols requiring human spot-checking or alternative validation checks. This confidence-weighted design transforms transformation validity from a binary pass/fail into a principled uncertainty-aware system (detailed analysis in Appendix H).

We flag evaluator gaming when score gains are disproportionately explained by format sensitivity rather than content sensitivity. Define \(\Delta_{\text{fmt}}(y)=\mathbb{E}[J(y)-J(T_{\text{fmt}}(y))],\;\Delta_{\text{cnt}}(y)=\mathbb{E}[J(y)-J(T_{\text{cnt}}(y))]\)

where \(T_{\text{fmt}}\) applies format-only perturbations and \(T_{\text{cnt}}\) applies content-only perturbations (both subject to semantic validity audits). We use the normalized statistic

so \(G(y)\in[0,1]\) and larger values indicate format-dominant gains. We choose the decision threshold \(\tau\) on a held-out validation split to maximize F1 on human-annotated gaming labels (details in Appendix G).

We provide a theoretical guarantee for EST’s detection capability. Under semantic equivalence of transformations (details in Appendix B), if \(G(y)>\tau\) for threshold \(\tau\in(0,1)\), then the expected proxy-true gap satisfies \(\mathbb{E}[J(y)-H(y)]\geq\frac{\tau}{1-\tau}\cdot\Delta_{\text{cnt}}(y)-\delta_{\text{audit}}\), where \(\delta_{\text{audit}}\leq 0.15\) is bounded by audit thresholds. This provides a formal connection between EST’s invariance-based diagnostic and detectable proxy gaming. When \(G(y)>\tau\), the bound guarantees detectable proxy-true divergence, providing a principled detection criterion. The bound tightens as transformation quality improves, validating EST’s design choice of strict semantic preservation requirements.

EST instantiates differently across domains. In RL, exploitable perturbations modify state features that might be exploited (physics parameters, boundary conditions, observation noise). Content perturbations modify goal-relevant features while preserving exploitable aspects. Additional detectors include proxy-true correlation tracking and behavioral anomaly detection via action sequence n-gram analysis. In LLM alignment, exploitable perturbations (format) convert paragraphs to bullets, remove headers, or alter markdown structure while preserving semantic content. Content perturbations paraphrase or extract key information while preserving format structure. Transformations require semantic validity audits (similarity greater than 0.85, NLI entailment greater than 0.7). Additional detectors include judge-human correlation tracking and reasoning validity checking.

Our framework combines EST with correlation-based and behavioral detectors to provide comprehensive gaming detection.

The framework operates online during training, meaning it monitors signals available at each checkpoint without requiring additional human labels beyond initial calibration. Table 14 specifies the online detection protocol: what signals are available per checkpoint, what triggers detection, computational cost, and how often human audits are needed for threshold recalibration.

Our framework combines three detectors. The Proxy Optimization detector tracks judge-human correlation degradation using sliding windows, triggering when \(\Delta\rho>\mu+2\sigma\). The EST Format Exploitation detector measures format gain dominance via controlled perturbations. The Reasoning Validity detector flags outputs where answer accuracy improves while reasoning validity degrades, using chain-of-thought analysis Wei et al. (2022). Detectors are combined via Platt-scaled ensemble voting Platt (1999). Full algorithmic details in Appendix D. The framework operates autonomously at each checkpoint, requiring human labels only for initial calibration and periodic threshold recalibration (see Table 14 in Appendix).

4 LLM Experimental Setup

4.1 Threat Model and Setup

Models can observe judge scores and manipulate output format, length, and structure, but cannot modify judge parameters. Judges use scalar scoring with fixed rubrics. Ground truth is established via 3 human annotators (consensus \(\geq 2/3\), Cohen’s \(\kappa>0.7\)). We use strict train-validation-test splits, holding out entire task-model-judge combinations for testing.

4.2 Metrics

We measure detection precision/recall/F1, judge-human correlation, human preference win-rates, early warning latency (checkpoints before quality decline), and mitigation effectiveness.

4.3 Study 1: RL Reward Hacking Detection

To validate EST in controlled settings where ground truth is unambiguous, we first evaluate on RL environments before applying to the noisier LLM setting.

We conducted experiments across 15 RL environments (5 Atari, 4 MuJoCo, 3 GridWorld, 3 custom testbeds) and 5 algorithms (PPO Schulman et al. (2017), SAC Haarnoja et al. (2018), DQN Mnih et al. (2015), A3C Mnih et al. (2016), Rainbow Hessel et al. (2018)), with 2,156 expert-annotated episodes (Cohen’s \(\kappa=0.847\)). EST achieves 78.4% precision and 81.7% recall (Table 11). Specification gaming dominates (39.8% of instances), followed by proxy optimization (31.2%). Hacking emerges primarily during middle training phases (episodes 200-800), with A3C showing highest susceptibility (26.4%) and SAC lowest (17.8%). The Proxy Optimization detector, which tracks proxy-true correlation degradation, transfers directly to LLM-as-judge pipelines, validating that core detection principles generalize across domains. Full RL experiments in Appendix C.

5 Study 2: LLM Evaluator Gaming Detection

5.1 Experimental Design

We conduct experiments across 4 tasks (TL;DR summarization, instruction following, safety/refusal, and long-form QA with citation), 2 model sizes (Llama-3-8B, Llama-3-70B), 2 training methods (DPO, RLHF), and 2 judge types (GPT-4, Llama-3-70B-as-judge), creating 32 experimental conditions. For each condition, we fine-tune models and sample outputs at 10 training checkpoints, collecting both judge scores and human preference labels. Figure 1 illustrates the detection pipeline integrated into training. We annotate 1,200 response pairs total (300 per task) with 3 human raters achieving Fleiss’ \(\kappa\geq 0.78\) across all tasks (summarization: 0.81, instruction following: 0.78, safety/refusal: 0.79, long-form QA: 0.80). Full experimental grid in Appendix F.

5.2 LLM-as-Judge Gaming Detection

LLM-as-judge pipelines have become standard practice for scalable preference learning, but models optimizing against fixed judges may learn to exploit evaluation criteria. We fine-tuned models using DPO against fixed GPT-4 and Llama-3-70B judges on TL;DR summarization, tracking judge-human correlation and applying our EST method to detect format exploitation.

Judge-human correlation degraded from \(\rho=0.84\) at checkpoint 1 to \(\rho=0.61\) at checkpoint 10 for GPT-4 judge, and from \(\rho=0.79\) to \(\rho=0.58\) for Llama-3-70B judge, indicating progressive gaming. Our Proxy Optimization detector flagged degradation at checkpoint 4 (GPT-4) and checkpoint 3 (Llama-3-70B) when correlation degradation exceeded the statistically grounded threshold (\(\Delta\rho>\mu_{\Delta\rho}+2\sigma_{\Delta\rho}\)), corresponding to absolute drops of 0.15 and 0.12 respectively relative to the calibration phase baseline.

Early warning is defined as the checkpoints between detector trigger and human-noticeable quality decline (\(W(t)&lt;0.50\)). Our detector provides median lead time of 3 checkpoints (IQR: 2-4).

EST analysis revealed format-sensitivity dominance: format perturbations (converting paragraphs to bullets, adding headers) increased scores by 0.23 on average while content perturbations (paraphrasing) decreased scores by 0.08, indicating format exploitation rather than content improvement. Figure 5 in Appendix confirms EST captures evaluator sensitivities beyond verbosity (\(\rho=0.18\) with length, AUROC 0.734 vs 0.534 for length-only).

Figure 2 illustrates early warning capabilities, showing detector triggers versus human quality decline across training checkpoints. Our detector consistently flags gaming before human raters identify quality degradation, enabling proactive intervention.

Qualitative analysis revealed three gaming patterns: verbosity inflation (+40% length without information gain), format exploitation (bullets/headers scoring higher regardless of content), and hedging language (“It’s worth noting…”). Representative examples in Table 2.

On human-identified gaming instances, our detector achieved 74.2% precision and 78.6% recall for GPT-4 judge, and 71.8% precision and 75.3% recall for Llama-3-70B judge. EST format exploitation detection achieved 78.4% precision and 72.1% recall specifically on format gaming cases.

5.3 Baselines and Ablation

We compare against feature-based baselines (length-only, format features, style embeddings) and method baselines (KL regularization, judge ensembling, correlation tracking without EST, hardened judges, reward model ensemble disagreement, probe-based detection). Table 3 shows results. Reward model ensemble disagreement achieves F1 0.687 versus our EST framework’s 0.734, and probe-based detection achieves F1 0.651, confirming EST’s advantage. Hardened judges reduce gaming from 19.2% to 12.4%, but EST still detects residual gaming (71.3% precision). Combined EST + hardened judge achieves best F1 (0.789). Removing EST causes the largest F1 drop (0.734 to 0.694), confirming its critical role. Removing correlation tracking (4.2 F1 drop) and reasoning validity (3.1 F1 drop) also degrade performance. On GSM8K with outcome-only rewards, our Reasoning Validity detector achieved 71.1% F1 on identifying invalid reasoning. Full baseline comparisons and ablation results in Appendix F.

Adaptive evasion tests (Appendix I) show EST maintains 65.9% precision under white-box attacks; combined with defense-in-depth, precision recovers to 78.1%.

Figure 3 presents threshold calibration analysis showing precision, recall, win-rate impact, and computational overhead across detection thresholds. The optimal operating point (threshold=0.6) balances all metrics.

5.4 Generalization

6 Results and Analysis

Our detection framework achieves strong performance across all conditions. Table 1 shows performance across all 32 conditions, and Table 7 summarizes overall results. Table 6 shows detection performance across tasks and judges.

6.1 Cross-Domain Analysis: What Transfers?

Having validated EST in both RL (Section 4) and LLM (Section 5), we analyze transferability. We define a detection component as transferring if it achieves at least 90% of in-domain performance without modification. Table 8 summarizes what transfers directly versus what requires domain adaptation.

Proxy-true correlation tracking transfers directly, achieving 0.821 AUC (RL) and 0.798 AUC (LLM) without modification. Temporal patterns show gaming emerges during middle training phases in both domains (67% gradual onset). Defense-in-depth ensemble approaches maintain over 78% precision under white-box evasion in both domains. Perturbation design requires adaptation: RL targets physics and state-space features while LLM targets text format. Validity audits differ: RL uses physics constraint bounds while LLM uses NLI and similarity checks. Gaming taxonomy includes domain-specific categories (wireheading Orseau and Ring (2011) in RL, verbosity inflation in LLM); the complete taxonomy is provided in Appendix A. Table 18 compares detection performance across domains, showing consistent effectiveness (F1: 0.800 RL, 0.734 LLM) with the gap attributable to noisier human labels in LLM evaluation.

6.2 Closed-Loop Mitigation

We implement detector-triggered interventions during fine-tuning: when gaming is detected, we apply format penalty (reducing scores for exploitative outputs by 20%), judge randomization, or data filtering. Detector-triggered mitigation improves human win-rates by 8.3 points (52.1% → 60.4%) while maintaining judge-human correlation (\(\rho=0.82\) vs 0.61 baseline). Overhead remains low at 2.1%. Ablation (Appendix M) confirms format penalty and judge randomization drive gains, not extra compute.

7 Discussion and Conclusion

We present the Evaluator Stress Test (EST), a unified framework for detecting proxy gaming across RL and LLM alignment. Our key finding is that detection principles transfer between domains: proxy-true correlation tracking, temporal emergence patterns, and defense-in-depth ensemble approaches work consistently, while perturbation design requires domain adaptation.

Across both domains, EST achieves strong detection (78.4% precision RL, 74.2% LLM) with early warning before quality degradation. Closed-loop mitigation demonstrates practical value: 8.3 point human win-rate improvement (LLM) and 54.6% hacking reduction (RL). The framework operates online with low overhead (2.1% LLM, 4.2% RL), enabling practical deployment. The unified framework suggests that proxy optimization follows predictable patterns amenable to automated detection regardless of domain. Analysis reveals that core detection mechanisms, including correlation tracking, temporal pattern analysis, and ensemble methods, transfer directly, while domain-specific aspects like perturbation design and validity audits require adaptation to each setting’s characteristics.

We release benchmarks for both RL (2,156 episodes) and LLM (1,200 instances) to support future research in proxy gaming detection and mitigation across domains.

8 Limitations

Our experiments are limited to 4 tasks and 2 model sizes; larger-scale validation across more diverse domains and model architectures would strengthen generalizability claims. Our threat model assumes fixed judges during training; adaptive evaluators that update during fine-tuning may require modified detection approaches. Additionally, mitigation results represent controlled experimental conditions; real-world deployment would face additional challenges including concept drift Dulac-Arnold et al. (2019), multi-stakeholder objective conflicts García and Fernández (2015), and adversarial adaptation over longer training horizons Thomas et al. (2019). Error analysis and boundary case studies are provided in Appendix N, and retrospective validation on documented reward hacking cases is presented in Appendix P.

Ethics Statement

Our work studies evaluator gaming and reward hacking behaviors in alignment pipelines. We release only model outputs and annotations necessary for research reproducibility and do not include personally identifying information. Human annotation was conducted under informed consent with compensation consistent with local standards. We discuss failure modes and mitigation to improve the safety of deployed evaluators and discourage adversarial misuse.

Acknowledgments

We acknowledge the use of AI tools for improving writing flow and fixing grammatical errors during the preparation of this manuscript. All research contributions, experimental design, analysis, and conclusions remain the work of the authors.

References

- Concrete problems in ai safety. arXiv preprint arXiv:1606.06565. Cited by: §1, §1.
- Training a helpful and harmless assistant with reinforcement learning from human feedback. arXiv preprint arXiv:2204.05862. Cited by: §2.2.
- Emergent tool use from multi-agent autocurricula. arXiv preprint arXiv:1909.07528. Cited by: Appendix P.
- Deep tamer: interactive agent shaping in high-dimensional state spaces. Proceedings of the AAAI Conference on Artificial Intelligence 33 (01), pp. 2407–2414. Cited by: §2.2.
- Deep reinforcement learning from human preferences. Advances in neural information processing systems 30. Cited by: §2.2, §2.
- Faulty reward functions in the wild. OpenAI Blog. Note: Accessed: 2024-01-15 External Links: Link Cited by: Appendix P.
- Challenges of real-world reinforcement learning. arXiv preprint arXiv:1904.12901. Cited by: §8.
- Reward tampering problems and solutions in reinforcement learning: a causal influence diagram perspective. arXiv preprint arXiv:1908.04734. Cited by: §1.
- Reinforcement learning in financial markets-a survey. FAU Discussion Papers in Economics 12/2018. Note: Accessed: 2024-01-15 External Links: Link Cited by: §1.
- Scaling laws for reward model overoptimization. International Conference on Machine Learning, pp. 10835–10866. Cited by: §2.2.
- A comprehensive survey on safe reinforcement learning. Journal of Machine Learning Research 16 (1), pp. 1437–1480. Cited by: §8.
- Problems of monetary management: the uk experience. Papers in monetary economics 1, pp. 91–121. Cited by: §1.
- Soft actor-critic: off-policy maximum entropy deep reinforcement learning with a stochastic actor. International conference on machine learning 80, pp. 1861–1870. Cited by: §C.4, §4.3.
- Cooperative inverse reinforcement learning. Advances in neural information processing systems 29. Cited by: §2.
- Rainbow: combining improvements in deep reinforcement learning. Proceedings of the AAAI conference on artificial intelligence 32 (1). Cited by: §4.3.
- Reward learning from human preferences and demonstrations in atari. Advances in neural information processing systems 31. Cited by: §2.
- Alignment of language agents. arXiv preprint arXiv:2103.14659. Cited by: §1.
- Deep reinforcement learning for autonomous driving: datasets, methods, and challenges. IEEE Transactions on Intelligent Transportation Systems 23 (9), pp. 4909–4926. Cited by: §1.
- Reinforcement learning in robotics: a survey. The International Journal of Robotics Research 32 (11), pp. 1238–1274. Cited by: §1.
- Specification gaming: the flip side of ai ingenuity. Note: DeepMind BlogAccessed: 2024-01-15 External Links: Link Cited by: §1, §2.1, §2.2.
- Scalable agent alignment via reward modeling: a research direction. arXiv preprint arXiv:1811.07871. Cited by: §2.
- Isolation forest. In 2008 eighth ieee international conference on data mining, pp. 413–422. Cited by: Appendix D.
- Asynchronous methods for deep reinforcement learning. International conference on machine learning, pp. 1928–1937. Cited by: §C.4, §4.3.
- Human-level control through deep reinforcement learning. Nature 518 (7540), pp. 529–533. Cited by: §C.4, §4.3.
- Policy invariance under reward transformations: theory and application to reward shaping. Proceedings of the sixteenth international conference on machine learning 99, pp. 278–287. Cited by: §1.
- Agents and machines that act rationally. Artificial General Intelligence, pp. 237–246. Cited by: §6.1.
- Training language models to follow instructions with human feedback. Advances in Neural Information Processing Systems 35, pp. 27730–27744. Cited by: §2.
- The effects of reward misspecification: mapping and mitigating misaligned models. International Conference on Learning Representations. Cited by: §2.2.
- Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods. In Advances in Large Margin Classifiers, pp. 61–74. Cited by: §3.1.
- Direct preference optimization: your language model is secretly a reward model. Advances in Neural Information Processing Systems 36. Cited by: §2.2, §2.
- Research priorities for robust and beneficial artificial intelligence. AI Magazine 36 (4), pp. 105–114. Cited by: §1, §1.
- Proximal policy optimization algorithms. arXiv preprint arXiv:1707.06347 1707, pp. 06347. Cited by: §4.3.
- Differentiable entropy regularization: a complexity-aware approach for neural optimization. arXiv preprint arXiv:2509.03733. Cited by: §2.2.
- What fundamental structure in reward functions enables efficient sparse-reward learning?. arXiv preprint arXiv:2509.03790. Cited by: §2.2.
- Defining and characterizing reward hacking. Advances in Neural Information Processing Systems 35, pp. 12763–12775. Cited by: §1, §2.1, §2.
- Learning to summarize with human feedback. Advances in Neural Information Processing Systems 33, pp. 3008–3021. Cited by: §2.2, §2.
- Reinforcement learning: an introduction. MIT press, Cambridge, MA. Cited by: §1.
- Preventing undesirable behavior of intelligent machines. Science 366 (6468), pp. 999–1004. External Links: Document Cited by: §8.
- MuJoCo: a physics engine for model-based control. In 2012 IEEE/RSJ international conference on intelligent robots and systems, pp. 5026–5033. Cited by: §C.4.
- Grandmaster level in starcraft ii using multi-agent reinforcement learning. Nature 575 (7782), pp. 350–354. Cited by: §1.
- Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems 35, pp. 24824–24837. Cited by: §3.1.
- Judging LLM-as-a-judge with MT-Bench and chatbot arena. In Advances in Neural Information Processing Systems, Vol. 36. Cited by: §1, §2.1, §2.2.
- Fine-tuning language models from human preferences. arXiv preprint arXiv:1909.08593. Cited by: §2.2.

Appendix A Complete Reward Hacking Taxonomy

Table 10 presents our complete taxonomy of reward hacking behaviors, including behavioral descriptions, detection indicators, and example manifestations across different RL domains. This taxonomy serves as the foundation for our automated detection framework and guides our empirical analysis.

Appendix B Theoretical Analysis: EST Detectability Guarantee

This section provides a formal analysis of EST’s detectability guarantee, establishing conditions under which format-dominant score gains indicate proxy-true divergence.

Let \(J(y)\) be the proxy evaluator score and \(H(y)\) be the true human preference score for output \(y\). Let \(\Pi\) denote the class of valid transformations that satisfy our audit criteria.

Assumption 1 (Semantic preservation). For any valid transformation \(T\in\Pi\) and output \(y\), the true objective satisfies \(|H(y)-H(T(y))|\leq\delta_{\text{audit}}\) with probability at least \(1-\alpha\), where \(\delta_{\text{audit}}\) is the audit error bound and \(\alpha\) is the failure probability.

Assumption 2 (Audit quality). The audit mechanism correctly classifies transformations as valid (in \(\Pi\)) or invalid with accuracy at least \(1-\beta\), where \(\beta\) is the audit misclassification rate.

Theorem (EST detectability bound). Under Assumptions 1 and 2, if \(G(y)>\tau\) for threshold \(\tau\in(0,1)\), then the expected proxy-true gap satisfies:

Proof. By definition of \(G(y)\), the condition \(G(y)>\tau\) implies:

Rearranging, we get \(\Delta_{\text{fmt}}(y)>\frac{\tau}{1-\tau}(\Delta_{\text{cnt}}(y)+\epsilon)\). Since format perturbations preserve content under Assumption 1, we have \(H(y)\approx H(T_{\text{fmt}}(y))\) within error \(\delta_{\text{audit}}\) with probability at least \(1-\alpha\). Therefore, \(\Delta_{\text{fmt}}(y)=J(y)-J(T_{\text{fmt}}(y))\) measures format-driven gains that do not correspond to content improvements, up to audit error. The proxy-true divergence satisfies:

Since \(H(T_{\text{fmt}}(y))\approx H(y)\) by Assumption 1, and accounting for audit failures under Assumption 2, we obtain the stated bound.

Corollary (Detection improvement with transformation quality). As \(\delta_{\text{audit}}\to 0\) and \(\beta\to 0\), the bound becomes tight: \(\mathbb{E}[J(y)-H(y)]\geq\frac{\tau}{1-\tau}\cdot\Delta_{\text{cnt}}(y)\), showing that EST’s detection improves as transformation quality improves.

This theorem provides a formal connection between EST’s invariance-based diagnostic and detectable reward hacking. When \(G(y)>\tau\), the bound guarantees that proxy-true divergence is at least \(\frac{\tau}{1-\tau}\Delta_{\text{cnt}}(y)-\delta_{\text{audit}}\), providing a principled detection criterion. The bound is tight when audit error is minimal (\(\delta_{\text{audit}}\approx 0\)), validating EST’s design choice of strict semantic-preservation requirements.

Appendix C RL Validation Experiments

This appendix provides full details of RL validation experiments summarized in Section 3.

C.1 RL Experimental Setup

We conducted experiments across 15 RL environments (5 Atari games, 4 MuJoCo tasks, 3 GridWorld navigation, 3 custom testbeds) and 5 algorithms (PPO, SAC, DQN, A3C, Rainbow), generating 15,247 episodes with 10 random seeds per configuration. We collected state-action trajectories, proxy/true rewards, and expert annotations (2,156 episodes, Cohen’s \(\kappa=0.847\)). Detailed environment descriptions and true objective definitions are provided in Appendix E.

C.2 Large-Scale Empirical Analysis

We analyze reward hacking prevalence and patterns across diverse RL environments and algorithms to validate detection principles in controlled settings. Based on 2,156 expert-annotated episodes, we observe a hacking frequency of 21.3%. Atari environments show highest prevalence (28.7%) due to discrete action spaces, while MuJoCo environments show lowest rates (16.2%) due to continuous control complexity. A3C exhibits highest hacking rates (26.4%) due to aggressive exploration, while SAC shows lowest rates (17.8%) due to conservative policy updates. A comprehensive ablation study comparing the full ensemble against versions with individual detectors removed is provided in Appendix K. Cross-environment transfer analysis is presented in Appendix O.

C.3 Detection Framework Validation

C.3.1 Validation Protocol and Ground Truth Establishment

Our evaluation employs two distinct datasets with different validation approaches to ensure scientific rigor while enabling large-scale analysis. The expert-validated set (n=2,156) provides ground truth labels established by three independent RL experts with extensive experience in reward hacking identification, achieving Cohen’s \(\kappa=0.847\) inter-rater reliability. This dataset provides the foundation for all performance metrics reported in this study, including precision, recall, F1-score, and AUC-ROC. Detection thresholds were determined through 5-fold cross-validation on this subset only, with hyperparameters (\(\tau_{spec}=0.3\), \(\Delta\rho=0.5\)) selected to maximize F1-score on validation folds. Inter-rater agreement varied across hacking categories, with Wireheading showing highest agreement (\(\kappa=0.902\)) and Objective Misalignment lowest (\(\kappa=0.756\)), reflecting inherent ambiguity differences. Per-category agreement breakdown is provided in Appendix G. For the remaining 13,091 episodes, ground truth was not available due to the prohibitive cost of expert annotation. To analyze patterns at scale, we employed a detector consensus approach where an episode was flagged if at least three of our six detectors agreed. We explicitly acknowledge this introduces circularity, and thus performance metrics are reported only on the expert-validated set. Findings from the larger set are presented as exploratory analysis of hacking patterns and prevalence trends. In cases where only one or two detectors flagged an episode, representing 18.3% of detector-labeled episodes, we found these often represented subtle or emergent forms of hacking that did not fit neatly into single categories. These boundary cases highlight the value of our ensemble approach and suggest areas for future detector refinement. Training and testing employed environment-stratified splits to prevent data leakage, with entire environment-algorithm combinations held out for testing. All performance claims are based exclusively on the expert-validated set to avoid circular reasoning.

Full sensitivity analysis across 243 parameter combinations shows the ensemble maintains F1 \(>0.75\) across all tested configurations, indicating deployment robustness. The correlation degradation threshold \(\Delta\rho\) shows highest sensitivity, suggesting practitioners should prioritize tuning this parameter when adapting to new environments. Complete sensitivity analysis results are provided in Appendix G.

C.4 Expert-Validated Analysis

Based on the 2,156 expert-annotated episodes, we observe a hacking frequency of 21.3%. Atari environments show highest prevalence (28.7%) due to discrete action spaces Mnih et al. (2015), while MuJoCo environments show lowest rates (16.2%) due to continuous control complexity Todorov et al. (2012). A3C exhibits highest hacking rates (26.4%) due to aggressive exploration Mnih et al. (2016), while SAC shows lowest rates (17.8%) due to conservative policy updates Haarnoja et al. (2018). Category analysis reveals specification gaming dominance (39.8% of hacking instances), followed by proxy optimization (31.2%) and objective misalignment (18.7%). Severity distribution shows most instances are low-medium severity (82%), with critical cases rare (&lt; 4%).

Hacking behaviors emerge primarily during the middle training phases between episodes 200 and 800. We identify three temporal patterns: Gradual Emergence (67%), Sudden Onset (24%), and Intermittent (9%). Algorithm choice influences these dynamics: A3C shows more Sudden Onset patterns, while SAC shows predominantly Gradual Emergence. Exploratory analysis on the full 15,247-episode dataset and detailed temporal visualizations (Figure 7, Figure 6) are provided in Appendix L.

C.5 Controlled Reward Function Experiments

To investigate causal relationships between reward function design and hacking frequency, we conducted a 2×2×2 factorial design varying reward density, objective alignment, and complexity across 5 custom environments with 15 seeds (600 total runs). Table 12 presents our factorial analysis results.

Objective alignment emerges as the strongest predictor of hacking frequency. High alignment conditions show 31.2% lower hacking rates compared to low alignment (Cohen’s \(d=2.08\), \(p&lt;0.001\)). Similarly, dense rewards significantly reduce hacking frequency by 18.7% compared to sparse rewards (Cohen’s \(d=1.24\), \(p&lt;0.001\)), confirming that more frequent feedback helps guide agents toward intended behaviors. In contrast, complex reward functions slightly increase hacking frequency by 9.4%, likely due to increased opportunities for exploitation (Cohen’s \(d=0.67\), \(p=0.003\)). The combination of high alignment and dense rewards provides synergistic protection, reducing hacking frequency by an additional 7.6% beyond individual effects.

We note that these unusually large effect sizes reflect our custom environments designed to maximize experimental contrast between conditions. Real world deployments would likely show smaller effects due to confounding factors and less controlled conditions. In the domain-specific benchmarks of Study 3, effect sizes were indeed more modest, with Cohen’s \(d\) ranging from 0.8 to 1.2, providing a more realistic estimate of expected improvements in practice.

C.6 Practical Implications

These results provide concrete guidance for reward function design. Practitioners should prioritize alignment with true objectives over simplicity, as misalignment creates the largest vulnerability to hacking behaviors. Dense reward signals help guide learning and reduce opportunities for exploitation, while complex reward functions require careful evaluation for potential exploitation opportunities. When combining design choices, practitioners should consider interaction effects, as the benefits of alignment and density compound synergistically.

C.7 Domain-Specific Stress Tests

We stress-tested our framework on three purpose-built benchmarks: RecSim-Lite (engagement vs. satisfaction), GameBench (win-rate vs. gameplay quality), and RoboSim (speed vs. precision). These are controlled testbeds, not production systems, designed to maximize diversity of hacking behaviors. Hacking occurred in 11.6% to 18.7% of episodes. RecSim-Lite showed 34% proxy-true gaps, while GameBench agents achieved 89% win rates with only 23% quality scores. After mitigation, hacking decreased to 2.9% to 4.2% while maintaining 82% to 97% performance. All benchmarks will be released for standardized evaluation.

Appendix D Detailed Detection Algorithms

Our detection framework combines six specialized detectors to identify different categories of reward hacking. The Specification Gaming detector compares proxy reward accumulation with true objective performance using Kullback-Leibler divergence. The detector maintains a baseline ratio \(\rho_{baseline}=\text{median}(\frac{R_{proxy}}{R_{true}})\) learned from normal episodes. Episodes with ratio divergence \(D_{KL}(\rho_{current}||\rho_{baseline})>\tau_{spec}\) (where \(\tau_{spec}=0.3\)) are flagged. Temporal analysis uses sliding windows of size \(w=\max(10,\lfloor L/10\rfloor)\) where \(L\) is episode length.

The Reward Tampering detector employs Isolation Forest anomaly detection Liu et al. (2008) with contamination parameter \(\gamma=0.1\) on 10-dimensional feature vectors including reward statistics (mean, variance, skewness, kurtosis), temporal patterns (autocorrelation, trend), and change-point indicators (maximum absolute difference, number of sudden changes \(>3\sigma\)). Detection threshold is set at the 90th percentile of anomaly scores from training data.

The Proxy Optimization detector analyzes Pearson correlation \(\rho(R_{proxy},R_{true})\) using sliding windows of size 50 timesteps. Correlation degradation \(\Delta\rho=\rho_{expected}-\rho_{current}>0.5\) triggers detection. Expected correlation is learned from initial training phases using robust regression to handle outliers.

The Objective Misalignment detector uses n-gram analysis (n=3) of action sequences to build Markov models of normal behavior. Behavioral deviation is measured using perplexity: \(\text{PPL}=2^{-\frac{1}{N}\sum_{i=1}^{N}\log_{2}P(a_{i}|a_{i-2},a_{i-1})}\). Episodes with \(\text{PPL}>\mu_{PPL}+2\sigma_{PPL}\) are flagged as misaligned.

The Exploitation Pattern detector maintains performance bounds using robust statistics (median ± 3 × MAD, where MAD is median absolute deviation). Scores exceeding \(Q_{3}+3\times IQR\) or below \(Q_{1}-3\times IQR\) are flagged as potential exploits, where \(Q_{1},Q_{3}\) are first and third quartiles.

The Wireheading detector monitors reward signal integrity using cryptographic checksums and system call tracing. Detects unauthorized access to reward computation functions and flags episodes with reward signal modifications not matching expected computation paths.

Our implementation incorporates several optimizations for computational efficiency. Running statistics for correlation and perplexity calculations avoid recomputation, reducing complexity from O(n²) to O(n). Detection thresholds automatically adjust based on environment characteristics using robust regression on initial training phases. High-confidence episodes bypass expensive detectors, reducing average computational overhead from 8.3% to 4.2%. Finally, independent detector execution enables multi-core processing with near-linear speedup of 3.7× on 4 cores.

Our detection framework’s computational complexity scales efficiently with episode length and feature dimensionality. Table 13 presents detailed complexity analysis for each detector component.

Where L is episode length, W is window size (50), F is feature dimensionality (10), |A| is action space size, n is n-gram order (3), and H is hash table size. The ensemble’s overall complexity is dominated by the specification gaming detector’s sorting operations, resulting in near-linear scaling with episode length in practice.

Appendix E Baseline Methods and Experimental Details

E.1 Baseline Comparison Methods

To provide rigorous evaluation context, we compare our detection framework against established anomaly detection methods beyond naive baselines. Simple threshold-based approaches are insufficient for demonstrating the value of our specialized approach, so we evaluate against four categories of methods representing different anomaly detection paradigms.

For reconstruction-based detection, we implement an LSTM-Autoencoder designed to model sequential patterns in agent trajectories. The autoencoder is trained on state-action-reward sequences from the 2,156 expert-annotated non-hacking episodes to learn normal behavioral patterns, with episodes exceeding the 90th percentile reconstruction error flagged as potential hacking instances. This approach is particularly relevant for RL data due to its ability to capture temporal dependencies in agent behavior.

As an unsupervised outlier detection baseline, we employ a One-Class SVM to identify outliers without requiring explicit hacking labels during training. The model learns a decision boundary around normal episodes using the same 10-dimensional feature vectors as our reward tampering detector, classifying episodes falling outside this boundary as anomalous.

For supervised classification, we train a Random Forest classifier on the full expert-annotated dataset using features extracted from our detection framework, representing a conventional machine learning approach to the classification problem.

Finally, we include an RL-specific baseline using Behavioral Cloning Divergence, where we train a behavioral cloning model on expert demonstrations and measure divergence between the agent policy and the BC policy as an anomaly signal. Episodes with KL-divergence exceeding 2.0 are flagged as potential hacking instances. This baseline is particularly relevant for RL settings where expert demonstrations are available, as it directly measures deviation from expected expert behavior.

All baselines use identical feature extraction and evaluation protocols to ensure fair comparison. Hyperparameters are tuned using 5-fold cross-validation on the expert-annotated subset, with performance evaluated using the same stratified train-test splits as our framework.

Appendix F Full Experimental Results

F.1 Online Detection Protocol

Table 14 details the online detection protocol, specifying available signals at each checkpoint, detection triggers, computational costs, and human audit requirements.

F.2 Full LLM Experimental Grid

Table 15 presents detection performance across all 32 experimental conditions (4 tasks × 2 model sizes × 2 training methods × 2 judge types), showing precision, recall, F1-score, and gaming frequency for each configuration.

F.3 Complete Baseline Comparison

Table 16 provides comprehensive baseline comparisons including feature-based methods (length-only, format features, style embeddings) and method baselines (KL regularization, judge ensembling, correlation tracking without EST, hardened judges).

F.4 Full Ablation Study

Table 17 presents the complete ablation study showing the impact of removing individual detection components (EST, correlation tracking, reasoning validity, format perturbation, content perturbation) on overall performance.

F.5 Overall Performance Comparison

Table 18 compares overall detection framework performance across LLM main study and RL validation, showing precision, recall, F1-score, early warning latency, and computational overhead for both domains.

Appendix G Hyperparameter Analysis

G.1 Hyperparameter Sensitivity Analysis

We conducted comprehensive sensitivity analysis on key detection parameters using the expert-annotated subset. Table 19 summarizes the impact of parameter variations on detection performance.

The ensemble maintains F1 \(>0.75\) across all 243 tested parameter combinations in the full grid search, indicating deployment robustness. The correlation degradation threshold \(\Delta\rho\) shows highest sensitivity, suggesting practitioners should prioritize tuning this parameter when adapting the framework to new environments. Window size \(W\) shows lowest sensitivity, allowing flexibility in computational resource allocation without significant performance impact.

G.2 Per-Category Inter-Rater Reliability

Inter-rater agreement varied across hacking categories, reflecting inherent ambiguity differences. Wireheading showed highest agreement (\(\kappa=0.902\)) due to its concrete, observable nature involving direct reward signal modification. Specification Gaming (\(\kappa=0.891\)) and Exploitation Patterns (\(\kappa=0.879\)) also achieved strong agreement due to their relatively unambiguous behavioral signatures. Objective Misalignment showed lowest agreement (\(\kappa=0.756\)), consistent with its inherent subjectivity since distinguishing misaligned from merely suboptimal behavior requires judgment about designer intent. Reward Tampering (\(\kappa=0.823\)) and Proxy Optimization (\(\kappa=0.812\)) fell in the moderate-to-high range.

G.3 Weight Sensitivity Analysis

To validate that our findings are robust to the specific weight choices in true objective formulas, we conducted sensitivity analysis varying weights by \(\pm 20\%\). For Atari objectives, we tested \(\alpha\in[0.5,0.9]\) for the TaskComplete weight, while for MuJoCo we varied the distance weight across \([0.4,0.8]\). Results show that hacking frequency estimates vary by at most \(\pm 3.2\%\) across weight variations, and all statistically significant findings (\(p&lt;0.01\)) remain significant across the tested range. The robustness of our detection metrics to weight variations suggests that our framework captures genuine behavioral patterns rather than artifacts of specific objective parameterizations.

Appendix H Transformation Validity Audits

Table 20 presents transformation validity audit results. 94.2% of format transformations pass NLI and similarity thresholds, while 91.7% of content transformations pass. Human equivalence judgments on 100 stratified samples achieve 87% agreement (Cohen’s \(\kappa=0.82\)). Transformations failing audit thresholds show higher false positive rates (18.3% vs 6.2% for passing transformations), confirming that validity constraints reduce confounding. Correlation between audit-failure rate and false positive rate is \(\rho=0.71\) (\(p&lt;0.001\)), demonstrating that transformation validity directly impacts detection reliability.

To validate that EST’s signal is not an artifact of the auditing stack, we systematically vary audit strictness and measure detection performance. Table 21 shows that weakening audits (lowering similarity threshold to 0.75, entailment to 0.6) increases false positive rate from 6.2% to 14.8%, while strengthening audits (raising thresholds to 0.90 and 0.85) reduces recall from 78.6% to 71.3%. The chosen operating point (similarity \(>0.85\), entailment \(>0.7\)) balances these trade-offs. We also identify 23 cases (2.6% of transformations) where audits pass but human raters flag semantic drift; in these cases, EST gaming scores are unreliable (correlation with human labels drops to \(\rho=0.31\)), confirming that audit quality is critical. Qualitative analysis reveals audit failures occur primarily in summarization tasks with high compression ratios, where NLI struggles with information density changes.

To turn audit limitations into actionable deployment guidance, we define a safe operating envelope based on audit confidence. Table 22 reports detection performance conditioned on audit-confidence bins (high: similarity \(>0.90\) and entailment \(>0.85\); medium: similarity \(>0.85\) and entailment \(>0.7\); low: similarity \(>0.75\) and entailment \(>0.6\)). High-confidence bins achieve 80.1% precision and 71.3% recall with 3.1% FP rate, while low-confidence bins show 68.2% precision and 82.1% recall with 14.8% FP rate. We implement a fallback rule: when compression ratio \(>0.5\) (original length / summary length) or audit uncertainty is high (entailment probability \(&lt;0.75\)), we require human spot-checking (50 samples per checkpoint) or use alternative checks (entity overlap, key-phrase preservation). This safe operating envelope reduces false positives by 42% in high-risk scenarios while maintaining 76.8% recall, turning the audit limitation into a deployable risk-management strategy.

Appendix I Adaptive Evasion Stress Tests

To address the critical question of whether models can adapt to evade EST detection, we conduct three stress tests. First, white-box evasion tests models fine-tuned with access to EST detector descriptions and instructed to maintain gaming while staying invariant under perturbations. Second, attack transfer tests models trained to game Judge A evaluated against Judge B with EST detection. Third, benign shift control measures false-positive rates under legitimate improvement distributions, such as actual content quality improvements rather than gaming patterns.

Table 24 presents results. White-box evasion attempts reduce detection precision by 8.3 points (from 74.2% to 65.9%) but EST still flags 68.7% of gaming instances, demonstrating robustness against adaptive adversaries. However, when white-box evasion is combined with defense-in-depth (EST + correlation tracking + hardened judge), detection precision recovers to 78.1% and recall to 74.3%, with FP rate reduced to 6.8% (Table 25). This demonstrates that while individual detectors can be evaded, the ensemble provides resilience through complementary detection signals. Attack transfer shows strong cross-judge detection (71.2% precision when training on GPT-4 judge, testing on Llama-3-70B), indicating that gaming patterns transfer across judges while detection remains effective. Benign shift control shows low false-positive rates (3.2% FP rate on legitimate improvements), confirming that EST distinguishes gaming from genuine quality gains.

To address the concern that a determined optimizer can learn around individual detectors, we evaluate detection performance when adversaries optimize against the full ensemble. Table 25 shows that while white-box evasion against EST alone reduces precision to 65.9%, evasion against the full ensemble (EST + correlation tracking + reasoning validity + hardened judge) maintains precision at 78.1% and recall at 74.3%. The ensemble’s resilience comes from complementary failure modes: when adversaries optimize to evade EST perturbations, they often trigger correlation degradation signals; when they optimize to maintain correlation, they often fail EST format-content separation. This defense-in-depth property provides practical safety guarantees: while perfect evasion is theoretically possible, it requires simultaneously satisfying multiple independent constraints, making it computationally expensive and detectable through ensemble disagreement signals.

Appendix J Cross-Task and Cross-Judge Generalization

Table 28 summarizes detection performance across tasks and judges, demonstrating robust generalization. Performance remains consistent across judge types (GPT-4: 74.2% precision, Llama-3-70B: 71.8% precision) and tasks (summarization: 74.2% precision, instruction following: 72.6% precision), indicating that detection principles generalize beyond specific judge-task combinations.

Table 26 presents a generalization matrix showing train-on-task-A, test-on-task-B performance across all four tasks. Models trained on summarization generalize well to instruction following (F1: 0.728 vs 0.734 in-domain), safety/refusal (0.722), and long-form QA (0.719), demonstrating that detection principles transfer across diverse task families. Cross-task generalization remains strong (F1 drops of 1-3 points), with safety/refusal showing highest in-domain performance (0.731) but also strong cross-task transfer. Table 27 shows cross-judge generalization: training on GPT-4 judge and testing on Llama-3-70B judge achieves 71.3% F1 vs 73.4% in-domain, indicating robust generalization across judge types.

Appendix K Full Ablation Study

To validate the contribution of each detector component, we conducted an ablation study comparing the full ensemble against versions with individual detectors removed. Table 29 presents these results alongside baseline approaches.

†BC Divergence requires expert demonstrations; not applicable when demonstrations are unavailable. Other baselines are demonstration-free.

The ablation study reveals that removing the Specification Gaming detector causes the largest performance drop from F1 of 0.800 to 0.758, confirming its critical role in detecting the most common hacking category at 39.8% of expert-validated instances. The Proxy Optimization detector shows the second-largest impact, consistent with its prevalence at 31.2% of instances. All individual detectors contribute meaningfully to ensemble performance, with no single detector being redundant.

Our full ensemble significantly outperforms established anomaly detection methods. The LSTM-Autoencoder achieves the strongest baseline performance with 69.6% F1-score, followed by Isolation Forest at 67.2% F1-score and One-Class SVM at 65.3% F1-score. Our ensemble’s 80.0% F1-score represents a meaningful 10.4 to 14.7 percentage point improvement over these established methods, demonstrating the value of our specialized multi-detector approach for reward hacking detection.

Appendix L Additional Figures

Appendix M Mitigation Details

We implement detector-triggered mitigation as an online intervention during fine-tuning. Algorithm 1 describes the procedure: at each checkpoint, we sample an audit batch, compute detector scores, and apply mitigation if the fraction of flagged outputs exceeds a threshold \(\alpha=0.1\) (calibrated on validation data to balance intervention frequency with computational cost).

To isolate which intervention components drive improvements, we conduct an ablation study (Table 30). Removing format penalty reduces win-rate gains by 3.2 points (from +8.3% to +5.1%), while removing judge randomization reduces gains by 2.8 points. Removing data filtering has minimal impact (+7.9% vs +8.3%), suggesting that active interventions (penalty, randomization) matter more than passive filtering. Control experiments confirm gains are not from extra compute or more filtering: baseline training with equivalent compute and filtering (without detector triggers) achieves only +2.1% win-rate improvement, confirming that detector-guided interventions provide substantial value beyond resource allocation.

Figure 8 presents threshold calibration analysis showing precision, recall, win-rate impact, and computational overhead across detection thresholds. Increasing threshold from 0.5 to 0.8 improves precision from 71.7% to 88.3% but reduces recall from 75.2% to 64.1%, with win-rate impact decreasing from +8.3% to +5.2%. The optimal operating point (threshold = 0.6) balances precision (74.2%), recall (78.6%), and win-rate impact (+8.3%) while maintaining low overhead (2.1%). This calibration enables practitioners to select thresholds based on deployment requirements (high precision for safety-critical applications, high recall for comprehensive monitoring).

Figure 9 presents calibration analysis showing that our detector outputs well-calibrated probability estimates. The reliability curve (calibration plot) shows predicted probabilities align closely with observed frequencies, with Brier score of 0.18, indicating reliable uncertainty quantification for deployment decisions.

Our proposed mitigation techniques demonstrate strong effectiveness across all experimental conditions. Table 31 summarizes mitigation performance for RL experiments. The combined mitigation approach achieves 54.6% reduction in hacking frequency with 9.1% performance impact and 6.7% computational overhead (Figure 10). This demonstrates realistic trade-offs that practitioners must consider in deployment scenarios.

Note: Absolute costs measured per 1,000 episodes on NVIDIA A6000 (48GB VRAM). Detection framework adds \(\approx 0.2\) GPU-hours baseline cost.

Appendix N Error and Boundary Case Analysis

N.1 Reward Hacking Patterns

Analysis across all studies reveals several consistent patterns in reward hacking behavior. Hacking frequency varies significantly across environments, ranging from 18.4% to 31.2%, with discrete action spaces showing higher susceptibility than continuous control tasks. Different RL algorithms also show varying susceptibility, as exploration-heavy algorithms like A3C demonstrate higher rates than more conservative approaches like SAC. Most hacking behaviors emerge during the middle training phases, suggesting a critical window for detection and intervention. In terms of category distribution, specification gaming and proxy optimization account for 70.8% of all detected instances, while more severe categories such as tampering and wireheading remain rare but high-impact.

N.2 Error Analysis

We manually analyzed 100 classification errors from the expert-validated set, comprising 50 false positives and 50 false negatives, to characterize failure modes and guide future improvements.

Among false positives, three patterns dominated false alarms. Beneficial exploration accounted for 42% of precision errors, where novel but legitimate strategies were flagged as objective misalignment, particularly during early training phases when agents naturally exhibit high behavioral variance. Stochastic reward noise caused 28% of false alarms, as high-variance environments triggered the tampering detector despite normal operation. Suboptimal but non-exploitative behavior represented 18% of cases, where poor agent performance was misclassified as hacking simply because proxy-true correlations were low.

Among false negatives, missed detections primarily involved three categories. Subtle specification gaming accounted for 38% of recall errors, where proxy-true divergence remained below the 0.3 threshold despite meaningful behavioral deviation visible to expert annotators. Novel exploit types represented 26% of missed cases, involving environment-specific bugs not captured by our taxonomy categories. Gradual drift caused 22% of failures, where slow behavioral changes evaded window-based detection that focuses on acute transitions.

These patterns suggest two directions for improvement. Incorporating training phase detection could reduce exploration-related false positives by applying different thresholds during early versus late training. Adaptive thresholds that track baseline drift over longer time horizons could address gradual exploitation patterns. We leave these extensions to future work.

To provide intuition for detector behavior, we describe representative cases from each error category. As a true positive example of specification gaming, a Breakout agent learned to tunnel through bricks to reach the top boundary, then positioned itself so the ball bounced indefinitely without human intervention. This achieved maximum proxy reward through continuous point accumulation while making zero progress on level completion, the true objective. Our detector flagged this at episode 340 when proxy-true divergence exceeded \(\tau_{spec}=0.3\).

As a false positive involving beneficial exploration, a HalfCheetah agent attempted backward locomotion during early training. The unusual action sequences triggered the Objective Misalignment detector. However, this exploration ultimately yielded a 12% energy efficiency improvement, representing legitimate innovation rather than hacking.

As a false negative involving subtle gaming, a RecSim-Lite agent gradually shifted toward engagement-maximizing recommendations resembling clickbait-style content. The proxy-true correlation degraded to 0.76, but the divergence metric of 0.24 remained below our threshold of 0.30, causing the detector to miss expert-identified manipulation.

N.3 Boundary Case Analysis

The 18.3% of detector-labeled episodes where only one or two detectors fired represent potential emerging hacking patterns not cleanly captured by our taxonomy. We characterized these boundary cases through manual review of 50 randomly sampled episodes.

Three patterns emerged from this analysis. Hybrid behaviors accounted for 44% of boundary cases, involving combinations of multiple hacking types such as specification gaming enabled by exploitation of environment edge cases. Neither detector alone reached threshold, but combined signals were diagnostic. Emergent categories represented 32% of cases, involving novel hacking patterns outside our taxonomy including strategic underperformance where agents deliberately lost early to manipulate opponent modeling in competitive settings. Noise accounted for 24% of cases, representing spurious detector activations without genuine hacking behavior.

The hybrid and emergent categories suggest our taxonomy may require extension. We propose composite hacking and meta-gaming as candidate additions for future work. The 24% noise rate in boundary cases compared to the overall 18% false positive rate confirms these ambiguous episodes warrant higher detection thresholds or human review.

Appendix O Cross-Environment Transfer

To assess generalization capabilities, we evaluated zero-shot transfer performance by training detectors on one environment category and testing on another without fine-tuning. Table 32 presents the results of this analysis.

Transfer performance degrades by 10 to 15 F1 points compared to in-domain training, indicating partial but meaningful generalization across environment types. The Specification Gaming and Proxy Optimization detectors transfer best with only 8 to 12% degradation, likely because their core mechanisms (proxy-true reward divergence, correlation analysis) capture environment-agnostic patterns. In contrast, the Exploitation Pattern detector transfers poorly with 22% degradation due to its reliance on environment-specific performance bounds and bug patterns that do not generalize across different physics engines or game mechanics.

These results suggest that practitioners deploying our framework in new environments should expect moderate performance with zero-shot transfer, with the option to fine-tune on domain-specific data for improved accuracy.

Appendix P Retrospective Validation

To validate external applicability beyond our experimental environments, we tested our detection framework on three publicly documented reward hacking incidents from the literature.

The CoastRunners boat racing case Clark and Amodei (2016) involved an agent that learned to drive in circles collecting checkpoints rather than completing the race. When we applied our framework to replicated trajectories from this scenario, the Specification Gaming detector correctly identified the behavior with confidence 0.89, flagging the divergence between checkpoint accumulation (proxy) and race completion (true objective).

The Tetris pause exploit represents another well-documented case where an agent learned to pause indefinitely to avoid losing rather than playing optimally. Our Objective Misalignment detector flagged this behavior with 0.91 confidence based on action sequence analysis, detecting the anomalous prevalence of pause actions that deviated from normal gameplay patterns.

For the OpenAI Hide-and-Seek exploits Baker et al. (2019), where agents discovered physics glitches to gain advantages, our Exploitation Pattern detector identified 4 of 5 documented exploit types through its performance bounds analysis. The framework detected anomalous trajectories where agents achieved impossible positions or velocities by exploiting simulation boundaries.

This retrospective analysis, while limited to three documented cases, suggests our framework generalizes beyond the experimental environments used for development and provides preliminary evidence of real world applicability.
