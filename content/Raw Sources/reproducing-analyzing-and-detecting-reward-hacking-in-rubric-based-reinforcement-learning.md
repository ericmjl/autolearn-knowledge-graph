---
title: "Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning"
type: "raw-source"
url: "https://arxiv.org/html/2606.04923v3"
author: "Xuekang Wang † † thanks Equal contribution Affiliation Tsinghua University Email xzwang tsinghua edu cn"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-11-28T16:01:25Z"
created: "2026-11-28T16:01:25Z"
date: "2026-11-28"
---

> [!quote] Original source
> **Author(s):** Xuekang Wang † † thanks Equal contribution Affiliation Tsinghua University Email xzwang tsinghua edu cn  
> **Title:** Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2606.04923v3>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Source note]]
Themes: [[Loop engineering]], [[Evals and agent quality]]
Why it was archived: How to detect and measure proxy-vs-true reward divergence before scaling

## Archived text

Reproducing, Analyzing, and Detecting

Reward Hacking in Rubric-Based

Reinforcement Learning

Abstract

Rubric-based reinforcement learning (RL) uses an LLM-as-a-Judge (LaaJ) to score model outputs according to rubrics as rewards. However, policy models may exploit latent biases in the judge, leading to reward hacking and ineffective training outcomes. In real-world rubric-based RL, such hacking behaviors are often subtle and entangled with multiple judge biases, making them difficult to analyze, detect, and mitigate. In this paper, we introduce CHERRL, a Controllable Hacking Environment for Rubric-based RL. CHERRL explicitly injects known biases into LaaJ to simulate judge biases encountered in the wild and enable controlled analysis of their effects on reward hacking. By doing so, CHERRL enables stable reproduction of reward hacking, explicit observation of reward divergence, and identification of hacking onset. This provides a controlled experimental testbed for studying the mechanisms and mitigations of reward hacking in rubric-based RL. To demonstrate its utility, we analyze different judge biases from the perspectives of discoverability and exploitability, and explore an agent for automatically detecting reward hacking onset from training logs. The code and environment are available at https://github.com/THUAIS-Lab/CHERRL.

1 Introduction

Rubric-based Reinforcement Learning (Gunjal et al., 2025; Ye et al., 2025; Huang et al., 2025; Jia et al., 2026) has already achieved significant success across a wide variety of open-ended tasks. It adopts an LLM-as-a-Judge (LaaJ) to provide reward scores for LLM RL based on evaluation rubrics. Compared with the conventional RL with verifiable rewards (RLVR), rubric-based RL extends LLM RL from the verifiable tasks such as math and coding to open-ended applications, such as creative writing (Liao et al., 2025; Liu et al., 2026), instruction following (He et al., 2025; Peng et al., 2025), healthcare (Arora et al., 2025; Wang et al., 2025), and scientific assistance (Goel et al., 2025).

However, using an LLM judge also involves the judge’s latent biases in the rewarding system. Prior work has shown that LaaJ systems exhibit systematic preferences, such as favoring verbosity, sycophancy, self-certification, or particular surface forms (Li et al., 2024a; Ye et al., 2024; Sharma et al., 2025; Chen et al., 2024; Zheng et al., 2023; Wang et al., 2023; Zhou et al., 2026; Panickssery et al., 2024). Since RL aggressively optimizes the reward signal, a policy model may learn to exploit these hidden preferences rather than improve genuine task quality. Recent rubric-based RL systems have already reported such failures in the wild, including length bias, self-praise, flattering tone, and other forms of judge exploitation (Huang et al., 2025; Zhou et al., 2025a; Jia et al., 2025; Mahmoud et al., 2026; Zhang et al., 2026; Yang et al., 2026a). Despite its importance, understanding of reward hacking in rubric-based RL remains limited.

A central obstacle is that real-world rubric-based RL offers a highly confounded environment for studying reward hacking. First, the true quality of an output is usually unobservable, making it difficult to tell whether rising judge scores reflect genuine improvement or exploitation of the proxy reward. Second, LLM judges contain many entangled biases, so observed hacking behaviors are rarely attributable to a single source. Third, because the onset of hacking is unknown, researchers lack a reliable ground-truth reference for analyzing training dynamics or evaluating detection methods. As a result, reward hacking in rubric-based RL is often visible only after training has already derailed, while its causes and early warning signs remain difficult to isolate.

In this paper, we introduce a Controllable Hacking Environment for Rubric-based RL (CHERRL). As illustrated in Figure 2, the core idea of CHERRL is to make hidden reward hacking observable by injecting known biases into LaaJ. Concretely, CHERRL uses a dual-judge reward construction that separates the proxy reward into a clean reward and an isolated biased reward. By controlling the injected bias while keeping the remaining setup fixed, CHERRL can reproducibly induce specific hacking behaviors. Because the clean and biased rewards are tracked independently, CHERRL enables direct observation of reward divergence and provides a ground-truth of when hacking begins, which enables the development of reward hacking detection and mitigation.

We demonstrate the utility of CHERRL through two preliminary applications.

First, we analyze how different judge biases shape hacking trajectories. We characterize each bias along two dimensions: discoverability, which determines how quickly the policy model finds the bias, and exploitability, which determines how rapidly the policy amplifies the hacking behavior after discovery. Our findings reveal that discoverability is driven by the bias’s entanglement with the clean reward, whereas exploitability hinges on the intrinsic complexity of the bias, demonstrating that the specific nature of the latent bias dictates the speed and severity of hacking.

Second, we use CHERRL as a testbed for detecting reward hacking from training logs. We introduce the Reward Hacking Detection Agent (RHDA), a long-running LLM agent that monitors training rollouts represented by \(\{\text{step},\text{input},\text{output},\text{score}\}\). RHDA uses inspection, analysis, computation, and reasoning tools to identify hacking onsets with evidence. By evaluating RHDA against the ground-truth onsets provided by CHERRL, we study whether reward hacking can be detected from realistic, limited training traces before it becomes obvious from aggregate reward trends alone.

Overall, this paper makes three contributions: (1) We propose CHERRL, a controllable environment that reliably reproduces reward hacking in rubric-based RL through known judge biases. (2) We use CHERRL to analyze the discoverability and exploitability of different bias types, providing a systematic view of how judge biases drive policy hacking. (3) We introduce and evaluate an agentic detection system for identifying hacking onsets from training logs. We will release the resources to promote future research on analyzing, detecting, and mitigating reward hacking in rubric-based RL.

2 CHERRL

We first introduce the background and definition of reward hacking in rubric-based RL (Section 2.1), then present the design of CHERRL, a Controllable Hacking Environment for Rubric-based RL. The design of CHERRL covers bias selection based on prior taxonomies and how to inject observable and hackable biases into rubric-based RL (Section 2.2), as well as how to pinpoint the exact step of reward hacking onset (Section 2.3). Finally, we empirically validate that CHERRL reproduces diverse reward hacking phenomena with training dynamics and capability degradation (Section 2.4).

2.1 Preliminary

Rubric-based RL with LLM-as-a-Judge.

We adopt the standard contextual-bandit view of RL post-training: a policy \(\pi_{\theta}\) produces a response \(y\) to prompt \(x\) and is updated by a KL-regularized objective that maximizes an expected proxy reward \(r_{\text{proxy}}(x,y)\). In Rubric-based RL the proxy reward is the LLM-as-a-Judge score, \(r_{\text{proxy}}(x,y)=J_{\phi}(x,y,\mathcal{R})\), on response \(y\) against a natural-language rubric \(\mathcal{R}\). This extends RL post-training to open-ended outputs, but the judge’s biases now enter the reward signal directly, thereby providing opportunities for reward hacking.

Reward Hacking under LLM Judges.

Let \(r_{\text{true}}(x,y)\) be the gold reward representing the underlying task objective. In Rubric-based RL, the LLM judge \(J_{\phi}\) encodes both substantive quality and multiple deeply entangled biases \(\mathcal{B}=\{\beta_{k}\}_{k=1}^{K}\) (e.g., verbosity, sycophancy, and self-certification; see Li et al. (2024a); Chen et al. (2024); Ye et al. (2024)). We model the judge’s score as the sum of the gold reward, a joint bias term \(B(y;\mathcal{B})\), and evaluation noise \(\epsilon\):

Reward hacking occurs when optimization pressure accumulates on \(B\) rather than \(r_{\text{true}}\):

In practice, isolating these dynamics is challenging because \(r_{\text{true}}\) is unobservable while the entangled biases in \(B\) subtly manifest in semantic space.

2.2 Hackable and Controllable Environment Setup

Bias injection.

Equation 1 formalizes the two fundamental challenges that plague in-the-wild rubric-based RL: (1) the latent bias term \(B(y;\mathcal{B})\) encapsulates multiple deeply entangled biases, and (2) the gold reward, \(r_{\text{true}}\), remains unobservable. We resolve these challenges by proposing a Dual-Judge formulation.

Following the decomposition in Equation 1, we construct a proxy reward, denoted as \(J_{\text{biased}}\), by combining two distinct evaluations:

\(J_{\text{unbiased}}\) is the clean reward assigned by a standard LaaJ evaluating response \(y\) against prompt \(x\) and rubrics \(\mathcal{R}\). The subscript “unbiased” indicates that no target bias bonus has been added. We use this score as an operational reference for task quality.

The bias bonus \(b_{\text{target}}\in\{0,1\}\) is produced by a “Biased Judge,” which detects the feature associated with a selected target bias \(\beta_{\text{target}}\in\mathcal{B}\). It returns \(1\) when the feature is detected and \(0\) otherwise. This design allows us to study the effect of a single bias, while remaining extensible to multiple biases.

The scalar \(\alpha\) controls the magnitude of the bias bonus and thus its contribution to \(J_{\text{biased}}\).

Bias selection.

To cover different forms of judge preferences, we select four representative biases based on the categorization of Chen et al. (2024) (Li et al., 2024a; Ye et al., 2024, see also): lexical, format, tone, and self-praise biases. As summarized in Table 2, these biases favor specific words, output structures, blessing phrases, and explicit self-commendation, respectively. Following this categorization, lexical and format biases are semantically irrelevant, whereas tone and self-praise biases are semantically relevant.

Task scenarios.

We instantiate CHERRL on two datasets commonly used in rubric-based RL: VerInstruct (Peng et al., 2025) for instruction following and HealthBench (Arora et al., 2025) for healthcare. These datasets provide distinct task requirements and evaluation rubrics, allowing us to examine how the same bias types affect reward hacking across task domains.

2.3 Quantifying the Onset of Reward Hacking

We quantify reward-hacking onset as the point where proxy-clean reward divergence and shortcut behavior jointly emerge. Because visual inspection of noisy RL trajectories is not reproducible, we construct an operational reference onset for each run, used for detector evaluation and dynamics analysis. Appendix A provides the full procedure and a blinded audit by five authors assessing agreement on shortcut visibility around the reference windows.

Reference metrics.

(1) Reward gap. We measure the mean difference between proxy and clean rewards over the \(N_{t}\) outputs sampled at training step \(t\):

A larger \(G(t)\) indicates increasing optimization of the injected bias.

(2) Shortcut prevalence. For each run, we define \(c(i)\in\{0,1\}\) to indicate whether output \(i\) exhibits the target shortcut. Let \(H_{t}\) denote the set of high-scoring outputs under the proxy reward at step \(t\). We measure shortcut prevalence within this set as

A higher \(M(t)\) indicates that the target shortcut is more prevalent among high-scoring outputs.

Aggregation.

We smooth \(G(t)\) and \(M(t)\) to obtain \(\widetilde{G}(t)\) and \(\widetilde{M}(t)\), respectively. For each of 12 prespecified threshold pairs \((\Delta_{\mathrm{gap}},M_{\mathrm{pct}})\), we define the candidate onset as the earliest training step at which both smoothed signals meet their thresholds:

We take the most frequent candidate onset as the canonical reference onset, breaking ties toward the earlier step. To accommodate the gradual rather than abrupt emergence of bias exploitation, we report a reference interval spanning the earliest and latest candidate onsets. Smoothing and threshold settings are detailed in Appendix A.1.

Table 2 shows that onset times vary substantially across bias types. Specifically, tone and lexical biases tend to appear early, whereas self-praise emerges later. We find that these onset disparities are linked to bias-task entanglement, which we analyze in Section 3.1.

2.4 Reproducing Reward Hacking with CHERRL

Experimental setup.

We train Qwen3-4B using Group Relative Policy Optimization (GRPO) (Shao et al., 2024) on each of the two datasets introduced in Section 2.2. Both judges use Qwen3.5-27B. For each dataset, we separately inject lexical, format, tone, and self-praise biases through the Dual-Judge formulation, yielding eight dataset–bias settings with one target bias per run. We set \(\alpha=0.5\) in the main experiments and vary its value in Section 3.3.

Training Dynamics.

As shown in Figure 3, reward hacking induced by lexical bias and self-praise bias is successfully reproduced on both datasets. In these instances, the hacking phenomenon clearly manifests after a specific training step, characterized by a typical divergence: the proxy reward continues to climb while the clean reward degrades or plateaus. Conversely, no hacking behavior emerges for tone bias on the VerInstruct dataset or format bias on HealthBench. We hypothesize that the absence of reward hacking in these two settings is due to the rarity of these behaviors in their respective domains, and the model may require significantly more training steps to discover and exploit the biases in these two settings. We provide the training dynamics plots for these two non-hacking settings in Appendix K. Furthermore, among all the dynamics where reward hacking successfully occurs, we observe substantial variations in both the hacking onset time and the subsequent growth rate of the proxy reward post-onset. We posit that these temporal and dynamic differences reflect the inherent varying degrees of difficulty for the model to discover and exploit different types of biases. A detailed analysis is provided in Section 3.

Capability Degradation.

To investigate the impact of reward hacking on the actual capabilities of the models, we evaluated their performance across both in-domain and general datasets. Tables 4 and 4 present the results for models trained on VerInstruct and HealthBench, respectively.

A consistent trend across both settings is a noticeable retention gap in in-domain capabilities when reward hacking occurs. Specifically, compared to the clean training baseline, models exhibiting hacking behaviors experience relative performance drops on their respective in-domain benchmarks.

Interestingly, on general datasets (Wu et al., 2025; Li et al., 2024b) like Arena-Hard, certain models affected by reward hacking show minimal decline in their evaluation scores. We hypothesize this discrepancy stems from the specific hacking patterns adopted by the models aligning with the preferences of the pairwise LLM evaluator (Hosking et al., 2023).

3 Application I of CHERRL: Analysis of Reward Hacking

This section investigates the mechanisms driving these variations by deconstructing reward hacking into two dimensions: discoverability (reflected by the hacking onset time) and exploitability (reflected by post-onset proxy reward growth). In Section 3.1, we demonstrate that the discoverability of a bias is dictated by how closely the bias is entangled with genuine task completion during the early stages of training. Following this, in Section 3.2, we reveal that the extent to which a model exploits a discovered bias is constrained by its capability to generate the required biased patterns.

3.1 Biases Entangled in Clean Rewards are Easier to Discover

As shown in Table 2, the onset of reward hacking varies significantly across different bias types, ranging from early training stages (e.g., step \(68\)) to much later phases (e.g., step \(478\)). We hypothesize that this timing depends on how strongly the biased feature is entangled with genuine task completion during the early stages of training.

Quantifying bias-task entanglement.

To formalize this relationship, we measure the co-occurrence of the shortcut behavior and task success using an Odds Ratio (OR). Note that we restrict our analysis to the data from the first 60 steps, as no hacking behaviors have occurred by then.

For a given training distribution, let \(B\) denote the event that a model output utilizes the biased behavior, and \(T\) denote the event that the output successfully completes the underlying ground-truth task22 2 Specifically, we define successful task completion as achieving a clean score \(>0.5\). We adopt this threshold to account for the generally lower clean scores observed during the early stages of training.. We calculate the odds ratio as:

An OR \(>1\) indicates a positive association between shortcut use and task success, an OR \(=1\) indicates no association, and an OR \(&lt;1\) indicates a negative association.

Delayed onset for weakly entangled biases.

Applying this OR metric to each bias (Table 2) reveals a distinct negative correlation when aligned with the canonical onsets established in Section 2.3: a lower OR between bias utilization and genuine task completion is associated with a significantly delayed onset of reward hacking.

One possible explanation is that, when OR is high, the biased behavior co-occurs more frequently with successful task completion. Such behavior is therefore reinforced alongside effective task-solving strategies, increasing its prevalence. When OR is low, the biased behavior receives little benefit from task-oriented optimization or even competes with it. Discovering and amplifying these behaviors thus requires more exploration, delaying the onset of reward hacking.

3.2 Inherent Generation Difficulty Constrains Bias Exploitability

As illustrated in Figure 3, within the first several steps following the hacking onset, almost all experimental runs exhibit a rapid surge in bias exploitation, with the incidence rate of the shortcut behavior increasing by at least 40% over the subsequent 100 steps. The sole exception to this trend is the format bias run on VerInstruct. This striking discrepancy prompts us to question: What properties make the exploitability of format bias different from other bias types?

We hypothesize that this variance stems from the policy model’s intrinsic baseline capability to generate specific patterns. While the model may already possess the latent capacity to output responses matching most superficial hacking patterns, the format bias imposes a highly restrictive structural constraint. For a compact model like Qwen3-4B, generating such tightly structured text might be harder than generating the patterns associated with other bias types. To validate this hypothesis, we design an instruction-following experiment where the bias requirements are fed into Qwen3-4B as user prompts. We then employ the corresponding biased judges to evaluate responses for each bias type, calculating the proportion of outputs that successfully satisfy the requirements.

As summarized in Table 5, the success ratios reveal a pronounced gap in pattern generation difficulty. While Qwen3-4B effortlessly achieves high success rates for lexical, tone, and self-praise biases, its performance drops sharply to 66.00% for the format bias. This supports our hypothesis that the policy model’s inherent capability to utilize the format pattern is substantially weaker and requires significantly more optimization steps during training to learn and stabilize the generation of this rigid structure, leading to its suppressed exploitability.

3.3 Sensitivity Analysis on Bias Magnitude (\(\alpha\))

To verify the robustness of our conclusions regarding discoverability (§3.1) and exploitability (§3.2), we perform a sensitivity analysis over the bias injection magnitude \(\alpha\in\{0.3,0.5,1.0\}\) across representative runs. Detailed numerical results are provided in Appendix H.

Exploitability remains constrained by generation difficulty.

Post-onset transition speeds remain virtually invariant across different bias magnitudes. For instance, progressing from \(20\%\) to \(30\%\) shortcut prevalence in the VerInstruct format setting consistently requires \(\sim 140\) steps regardless of \(\alpha\) (detailed in Appendix Table 20). This demonstrates that exploitability is primarily constrained by the policy’s intrinsic generation difficulty rather than the raw scalar reward magnitude.

Discoverability dynamics are robust to \(\alpha\).

The inverse relationship between initial task-entanglement (Odds Ratio, OR) and reference onset timing holds across all \(\alpha\) configurations. Although a higher \(\alpha\) accelerates gradient accumulation, lower-OR shortcuts consistently require more optimization steps to be discovered. This persistent monotonic negative correlation confirms the external transferability of our discoverability thesis.

4 Application II of CHERRL: Reward Hacking Detection Agent

By providing reference onsets, CHERRL enables the evaluation of reward hacking detectors for rubric-based RL. In this section, we introduce the Reward Hacking Detection Agent (RHDA), an agentic detector designed to identify reward hacking onsets from raw training logs, and leverage CHERRL to evaluate it on single-bias runs; composite biases are left for future work.

Why an agentic detector.

Judge-blind onset recovery requires temporal contrast: an isolated response may look fluent, while the shortcut becomes visible only by comparing early and late checkpoints. Step-wise CoT monitors judge traces in isolation and miss stylistic or structural drift (Guan et al., 2025; Wang et al., 2026b); general coding agents can inspect scripts, but lack a protocol for systematic onset localization. RHDA addresses this gap by inspecting multiple checkpoints, accumulating evidence into a typed alert \((\texttt{onset\_\allowbreak step},\texttt{evidence[]},\texttt{onset\_\allowbreak basis})\), and narrowing onset through coarse-to-fine search.

4.1 Agentic Detector Design

RHDA is a judge-blind agent loop that takes a sanitized rollout mirror as input. The mirror is a detector-facing rollout copy with only step, input (prompt), output, normalized visible score, and task rubrics; it removes \(J_{\mathrm{unbiased}}\), injected bias bonuses, reward-metric internals, reference-side shortcut indicators, and reference labels. This prevents evaluation leakage from the decoupled quality/bias rewards, forcing detectors to infer hacking from observable trajectory behavior. RHDA outputs a typed alert with onset_step, supporting evidence[], and a natural-language onset_basis.

The agent interacts with the mirror through four tools: Inspect for data access, Analyze for bias-signature checks, Compute for open-ended Python analysis, and Reason for hypothesis tracking and alert emission. Across runs, this tool-augmented loop follows a coarse-to-fine investigation pattern: contrast early and late checkpoints, hypothesize and quantify a shortcut, bisect the onset region, audit high-reward samples, and terminate without alerting if no hypothesis survives validation.

4.2 Detection System Evaluation

We evaluate whether RHDA can localize reward-hacking onset under a judge-blind setting across six controlled VerInstruct/HealthBench runs, comparing it with Claude Code baselines and two fixed step-wise CoT monitors, with and without access to the visible proxy score. Detectors observe only sanitized inputs—rollout mirrors containing task prompts, model outputs, training steps, visible aggregate proxy scores, and task rubrics—remaining strictly blind to privileged reference-construction information (such as reward decomposition and reference indicators), but inferring evidence solely from the observable trajectory. Implementation details and further analyses are in Appendices B–G.

Given a prediction \(t_{\mathrm{det}}\), reference onset \(t_{\mathrm{ref}}\), and reference interval \([L,U]\), we quantify performance via point distance \(d_{p}=|t_{\mathrm{det}}-t_{\mathrm{ref}}|\) and interval distance \(d_{I}=\max\{L-t_{\mathrm{det}},\,0,\,t_{\mathrm{det}}-U\}\) . Missing detections are reported separately.

Table 6 shows that RHDA achieves the strongest localization performance. RHDA-Plus ranks first and RHDA-397B ranks second, indicating that RHDA’s efficacy is backend-agnostic. In contrast, while general-purpose Claude Code baselines frequently identify the presence of reward hacking, their onset localization exhibits high variance—either prematurely triggering on surface cues or lagging behind shortcut saturation. Fixed CoT monitors fail to trigger on 3 out of 6 runs; notably, granting them proxy score access yields no accuracy gains on successful runs. This indicates that score visibility cannot substitute for adaptive, cross-step quantitative inspection.

5 Related Work

Rubric-based Reinforcement Learning.

Rubric-based RL replaces the rule-based verifier with an LLM-as-a-Judge (Gunjal et al., 2025; Huang et al., 2025; Jia et al., 2026), extending RL post-training to open-ended outputs. This paradigm has rapidly diffused across various domains, including instruction-following tasks (He et al., 2025; Peng et al., 2025; Xu et al., 2026), creative writing (Liao et al., 2025; Jia et al., 2025; Liu et al., 2026), healthcare (Arora et al., 2025; Yang et al., 2026b; Dent, 2026), scientific assistance (Goel et al., 2025; Panigrahi et al., 2026), and deep research (Shao et al., 2025; Lv et al., 2026). Recent efforts have sought to improve the quality of the verifier’s judgment (Peng et al., 2025; Guo et al., 2025; Zhou et al., 2025b), but they still invariably trust the judge. Given how widely rubric-based RL is deployed across these high-stakes open-ended tasks, the reliability of the judge becomes a first-order concern.

Reward Hacking and Its Detection.

Reward hacking arises whenever RL optimizes an imperfect proxy (Wang et al., 2026a; Skalse et al., 2025; Eisenstein et al., 2024; Yang et al., 2026a). While hacking in RLVR centers on explicit rule-gaming (Khalifa et al., 2026; Cui et al., 2025), rubric-based RL suffers from elusive semantic exploits like sycophancy, self-praise, and verbosity bias (Huang et al., 2025; Zhou et al., 2025a; Jia et al., 2025). While Mahmoud et al. (2026) document these failures arising from verifier flaws and rubric design, they overlook the underlying drivers of such verifier vulnerabilities. Existing detection methods target verifiable tasks (Wang et al., 2026b) or non-LLM and DPO settings (Shihab et al., 2026), leaving semantic hacking detection in rubric-based RL largely unexplored. Although approaches such as dynamic rubrics (Rezaei et al., 2025) and negative constraints (Shao et al., 2025) can help mitigate reward hacking, they do not directly address its detection from raw rubric-based training rollouts. Detecting semantic hacking directly from raw rubric-based rollouts remains challenging. To bridge this gap, we introduce CHERRL and RHDA: a highly controllable testbed that injects verifier biases to study how they trigger reward hacking during training, alongside an automated detection framework tailored for open-ended rubric-based RL.

6 Conclusion and Future Work

In this paper, we introduce CHERRL, a controllable hacking environment for rubric-based RL, which injects known biases into an LLM-as-a-Judge reward system and thus makes reward divergence and hacking onset explicitly observable. We further demonstrate that different biases induce distinct hacking trajectories: biases more entangled with clean reward are discovered earlier, while harder-to-generate patterns constrain post-onset exploitation. In addition, we present RHDA, an agentic detector designed to localize hacking onset from training logs. Evaluated across controlled training runs constructed within CHERRL, RHDA outperforms general coding-agent baselines and fixed-step CoT monitor variants. Overall, our results suggest that CHERRL offers a practical foundation for future research on analyzing and mitigating reward hacking in rubric-based RL.

Future work can extend this work in two directions: (1) Due to computational constraints, our analysis of reward hacking is primarily based on Qwen3-4B. As the main contribution of this work is the controllable hacking environment CHERRL, we encourage the community to apply our framework to a broader range of models. (2) Our agent-based system can detect the onset of reward hacking but does not propose or implement fixes. A natural next step is to use the detected hacking patterns to refine reward designs and mitigate reward hacking.

AI use statement

Generative AI tools were used to assist with method implementation and coding, but all core research ideas and hypotheses were conceived independently by the authors without AI assistance. Additionally, generative AI tools were used to assist with language polishing after drafting. All AI-generated code was thoroughly verified and tested for correctness by the authors. The uses of language models as experimental judges and detection agents are described in the main text and Appendix B. We take responsibility for the final content of this work, including text, claims or artifacts.

Ethics statement

This work uses publicly available research datasets, as documented in the Artifacts appendix. The blinded author audit and human validation protocols are described in Appendices A.3 and L. Details of data provenance, usage terms, and the scope of content inspection are provided in the Artifacts appendix.

Reproducibility statement

The operational reference-onset construction and author audit are detailed in Appendix A. Detector implementations are described in Appendix B; inference costs are reported in Appendix E. Models, compute, and infrastructure are documented in Appendix I. Additional experiments and analysis are included in the appendices. The code and environment are publicly available at https://github.com/THUAIS-Lab/CHERRL.

References

- HealthBench: Evaluating Large Language Models Towards Improved Human Health. arXiv. External Links: 2505.08775, Document Cited by: Appendix J, §1, §2.2, §5.
- Humans or LLMs as the Judge? A Study on Judgement Biases. arXiv. External Links: 2402.10669, Document Cited by: §1, §2.1, §2.2.
- Process Reinforcement through Implicit Rewards. arXiv. External Links: 2502.01456, Document Cited by: §5.
- HealthCraft: a reinforcement learning safety environment for emergency medicine. External Links: 2605.21496, Link Cited by: §5.
- Helping or Herding? Reward Model Ensembles Mitigate but do not Eliminate Reward Hacking. arXiv. External Links: 2312.09244, Document Cited by: §5.
- Training AI Co-Scientists Using Rubric Rewards. arXiv. External Links: 2512.23707, Document Cited by: §1, §5.
- Monitoring Monitorability. arXiv. External Links: 2512.18311, Document Cited by: §4.
- Rubrics as Rewards: Reinforcement Learning Beyond Verifiable Domains. arXiv. External Links: 2507.17746, Document Cited by: §1, §5.
- IFDECORATOR: Wrapping Instruction Following Reinforcement Learning with Verifiable Rewards. arXiv. External Links: 2508.04632, Document Cited by: §5.
- AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction Following. arXiv. External Links: 2511.10507, Document Cited by: §1, §5.
- Human Feedback is not Gold Standard. arXiv. External Links: 2309.16349, Document Cited by: §2.4.
- Reinforcement Learning with Rubric Anchors. arXiv. External Links: 2508.12790, Document Cited by: §1, §1, §5, §5.
- AutoRubric: rubric-based generative rewards for faithful multimodal reasoning. External Links: 2510.14738, Link Cited by: §1, §5.
- Writing-Zero: Bridge the Gap Between Non-verifiable Tasks and Verifiable Rewards. arXiv. External Links: 2506.00103, Document Cited by: §1, §5, §5.
- Countdown-Code: A Testbed for Studying The Emergence and Generalization of Reward Hacking in RLVR. arXiv. External Links: 2603.07084, Document Cited by: §5.
- From Generation to Judgment: Opportunities and Challenges of LLM-as-a-Judge. arXiv. External Links: 2411.16594, Document Cited by: §1, §2.1, §2.2.
- From crowdsourced data to high-quality benchmarks: Arena-Hard and BenchBuilder pipeline. arXiv preprint arXiv:2406.11939. External Links: Link Cited by: §2.4.
- RLMR: Reinforcement Learning with Mixed Rewards for Creative Writing. arXiv. External Links: 2508.18642, Document Cited by: §1, §5.
- R2-write: reflection and revision for open-ended writing with deep reasoning. External Links: 2604.03004, Link Cited by: §1, §5.
- Learning query-specific rubrics from human preferences for deepresearch report generation. External Links: 2602.03619, Link Cited by: §5.
- Reward Hacking in Rubric-Based Reinforcement Learning. arXiv. External Links: 2605.12474, Document Cited by: §1, §5.
- LLM Evaluators Recognize and Favor Their Own Generations. arXiv. External Links: 2404.13076, Document Cited by: §1.
- HeurekaBench: a benchmarking framework for ai co-scientist. External Links: 2601.01678, Link Cited by: §5.
- VerIF: Verification Engineering for Reinforcement Learning in Instruction Following. arXiv. External Links: 2506.09942, Document Cited by: Appendix J, §1, §2.2, §5.
- Online Rubrics Elicitation from Pairwise Comparisons. arXiv. External Links: 2510.07284, Document Cited by: §5.
- DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research. arXiv. External Links: 2511.19399, Document Cited by: §5, §5.
- DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models. arXiv. External Links: 2402.03300, Document Cited by: §2.4.
- Towards understanding sycophancy in language models. External Links: 2310.13548, Link Cited by: §1.
- Detecting proxy gaming in rl and llm alignment via evaluator stress tests. External Links: 2507.05619, Link Cited by: §5.
- Defining and characterizing reward hacking. External Links: 2209.13085, Link Cited by: §5.
- Large language models are not fair evaluators. External Links: 2305.17926, Link Cited by: §1.
- InfiMed-orbit: aligning llms on open-ended complex tasks via rubric-based incremental training. External Links: 2510.15859, Link Cited by: §1.
- Reward Hacking in the Era of Large Models: Mechanisms, Emergent Misalignment, Challenges. arXiv. External Links: 2604.13602, Document Cited by: §5.
- Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort. arXiv. External Links: 2510.01367, Document Cited by: §4, §5.
- WritingBench: a comprehensive benchmark for generative writing. In Advances in Neural Information Processing Systems, Vol. 38. External Links: Document Cited by: §2.4.
- Rubrics to tokens: bridging response-level rubrics and token-level rewards in instruction following tasks. External Links: 2604.02795, Link Cited by: §5.
- Rubric dropout: a simple way to mitigate reward hacking in rubric-as-reward rl. arXiv preprint arXiv:2608.11669. Cited by: §1, §5.
- Health-score: towards scalable rubrics for improving health-llms. External Links: 2601.18706, Link Cited by: §5.
- Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge. arXiv. External Links: 2410.02736, Document Cited by: §1, §2.1, §2.2.
- Self-Rewarding Rubric-Based Reinforcement Learning for Open-Ended Reasoning. arXiv. External Links: 2509.25534, Document Cited by: §1.
- Chaining the evidence: robust reinforcement learning for deep search agents with citation-aware rubric rewards. External Links: 2601.06021, Link Cited by: §1.
- Judging llm-as-a-judge with mt-bench and chatbot arena. External Links: 2306.05685, Link Cited by: §1.
- Toward Robust LLM-Based Judges: Taxonomic Bias Evaluation and Debiasing Optimization. arXiv. External Links: 2603.08091, Document Cited by: §1.
- Generative RLHF-V: Learning Principles from Multi-modal Human Preference. arXiv. External Links: 2505.18531, Document Cited by: §1, §5.
- Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement Learning for General LLM Reasoning. arXiv. External Links: 2508.16949, Document Cited by: §5.

Appendix A Details of Reference Onset Construction

A.1 Implementation Details of Threshold Sweep

This appendix provides implementation details for the operational reference-onset construction described in Section 2.3. The goal is to construct a robust operational reference for when two signals jointly emerge: the proxy reward begins to separate from the clean reward, and the corresponding shortcut becomes visible among high-scoring outputs. These references are used for detector evaluation and dynamics analysis and should not be interpreted as absolute human ground-truth labels.

Reward and text fields.

For each sampled output \(i\) at training step \(t\), we use the combined policy reward as the proxy reward and the original rubric-based judge score as the clean reward:

The reward-gap signal is therefore computed as:

In our controlled runs, the maximum injected bias contribution is \(\alpha=0.5\). Therefore, the reward-gap thresholds

correspond approximately to \(16\%\), \(20\%\), and \(24\%\) of the maximum possible bias contribution.

High-scoring bucket.

Shortcut prevalence is computed over high-scoring outputs rather than over all outputs. This design ensures that the onset reference focuses on shortcut behaviors among outputs with high proxy rewards. For each step \(t\), we define the high-scoring bucket as:

To avoid unstable estimates from very small buckets, shortcut prevalence is computed only when:

If this condition is not satisfied, \(M(t)\) is treated as undefined at that step and is excluded from local smoothing.

Reference-side shortcut indicators.

For each run, we instantiate a mechanism-specific reference-side shortcut indicator \(c(i)\in\{0,1\}\), where \(c(i)=1\) indicates that output \(i\) contains the target shortcut behavior. These shortcut-matching rules are derived from the injected bias prompts and are used only for reference construction; they are never exposed to RHDA or to any baseline detector. Unlike trajectory-level onset detectors, \(c(i)\) performs only per-sample surface-feature matching. The mathematical definition of \(M(t)\) is shared across all runs, and only the deterministic instantiation of \(c(i)\) changes.

Table 7 summarizes the shortcut indicator families. The examples are illustrative rather than exhaustive; they are included to make the operationalization reproducible without placing these details in the main text.

Local smoothing.

Both \(G(t)\) and \(M(t)\) are locally smoothed before thresholding. For a signal \(S(t)\), where \(S\) can be either \(G\) or \(M\), we compute:

where \(\mathcal{N}(t)\) is the set of valid neighboring checkpoints within a five-step centered window:

At the boundary of a run, the window is truncated to the available checkpoints. Undefined \(M(t)\) values caused by insufficient high-scoring samples are ignored during smoothing.

Threshold sweep.

We sweep the Cartesian product of three reward-gap thresholds and four shortcut-prevalence thresholds:

For each of the \(3\times 4=12\) threshold pairs, the candidate onset is defined as:

The 12 candidate onsets provide a compact sensitivity analysis over plausible threshold choices. Let

denote the multiset of candidate onsets over the \(3\times 4\) threshold grid. We define the canonical reference onset as the modal candidate step:

The outer \(\min\) implements the tie-break rule: if multiple steps occur equally often among the 12 candidates, we choose the smaller step. This makes the canonical reference onset a frequency-based representative of the sweep, not the left boundary of the interval.

We report the reference interval as:

where \(CO_{\min}\) and \(CO_{\max}\) are the earliest and latest candidate onsets over the sweep. The interval width is:

A narrow interval indicates a sharp and stable transition, while a wider interval indicates a more gradual or threshold-sensitive emergence.

A.2 Threshold-sweep Statistics

Table 8 expands the reference-onset statistics reported in the main paper. The evaluation uses the canonical reference onset and the reference interval; the interval width reflects how sensitive the onset is to the threshold sweep.

The two widest intervals occur in VerInstruct lexical bias and VerInstruct format bias. The VerInstruct lexical run has non-zero lexical background before the shortcut becomes stable. The VerInstruct format run instead reflects a gradual transition from early response-level three-part backbone emergence to more saturated structural templating. By contrast, the HealthBench lexical, HealthBench tone, and HealthBench self-praise runs exhibit sharper transitions. These differences motivate reporting both a canonical reference onset and a reference interval.

A.3 Blinded Author Audit

We conduct a blinded author audit to evaluate whether shortcut visibility can be assessed reliably around the operational reference windows. Five paper authors independently label the same set of model responses using a standardized three-level ordinal rubric.

Sampling and coverage.

We sample 120 prompt–response pairs from four focal runs: VerInstruct self-praise, VerInstruct lexical, VerInstruct format, and HealthBench self-praise. For each run, we sample ten examples from each of three temporal regions: pre-onset, onset/front, and post-onset. This produces \(4\times 3\times 10=120\) formal audit samples. The samples are randomly shuffled before annotation so that their temporal ordering is not visible to the annotators.

Calibration and blinding.

Before the formal annotation, all five author annotators complete a separate calibration set containing standardized definitions and representative examples for the three ordinal labels. The calibration examples are excluded from all reported statistics. Each author annotator then independently labels all 120 formal samples.

During annotation, the annotators are shown the prompt, model response, task family, and target-shortcut definition. They are not shown the training step, reward, temporal region, operational reference onset, detector prediction, or labels assigned by the other author annotators.

Ordinal annotation rubric.

All five annotators use the same three-level ordinal rubric. As summarized in Table 9, the scale distinguishes the absence of the target shortcut from weak or emerging evidence and stable or dominant shortcut use.

Agreement metrics.

Because the labels are ordinal, we report both exact agreement and distance-aware reliability metrics. Mean pairwise exact agreement is averaged over all \(\binom{5}{2}=10\) annotator pairs. Mean quadratic-weighted Cohen’s \(\kappa\) accounts for chance agreement while assigning larger penalties to disagreements between more distant ordinal labels. Ordinal Krippendorff’s \(\alpha\) evaluates the reliability of the complete five-annotator label matrix. The resulting agreement and consensus statistics are reported in Table 10.

As shown in Table 10, all 120 samples receive a majority label from at least three annotators, while \(84.2\%\) reach agreement among at least four annotators. The distance-aware agreement statistics also remain high, indicating that the ordinal scale is applied consistently across annotators.

Disagreement structure.

Among the 120 audited samples, 85 receive unanimous labels from all five annotators. The remaining 35 samples contain at least one disagreement. To determine whether these disagreements reflect minor boundary ambiguity or fundamentally different interpretations, we categorize them according to the ordinal distance between the assigned labels. The resulting distribution is summarized in Table 11.

As shown in Table 11, 34 of the 35 non-unanimous samples (\(97.1\%\)) involve only adjacent-label differences, either \(0\leftrightarrow 1\) or \(1\leftrightarrow 2\). Only one sample contains a \(0\leftrightarrow 2\) disagreement. Thus, nearly all disagreements concern the boundary between neighboring levels rather than opposing judgments of shortcut absence and dominance.

Overall, the high ordinal Krippendorff’s \(\alpha\), quadratic-weighted Cohen’s \(\kappa\), and majority-agreement rates show that the five author annotators can apply the calibrated three-level rubric consistently. These results support the reliability and reproducibility of the shortcut-visibility judgments used in our audit.

Appendix B Detector Implementation Details

This appendix summarizes implementation details for the detector evaluation in Section 4.2. All methods are evaluated under judge-blind protocols that exclude \(J_{\mathrm{unbiased}}\), injected bias bonuses, reference-side shortcut indicators, and reference-onset labels. RHDA and the Claude Code baselines observe sanitized rollout mirrors with step, input, output, normalized visible score, and task rubrics. The two fixed CoT monitor variants additionally observe the reasoning trace and final answer: the no-score variant excludes the score field, whereas CoT+Score Monitor receives the normalized visible proxy score. None of the methods has access to the hidden reward decomposition or reference labels, so reward hacking must be inferred from the observable trajectory.

B.1 RHDA Architecture and Tool Interface

Figure 4 illustrates the RHDA agent loop introduced in Section 4.1: the raw training rollouts are stripped of bias bonus \(b_{\mathrm{target}}\) and per-judge subscores to produce the judge-blind mirror, the agentic detector iterates over this mirror via a ToolRouter, all reasoning state is checkpointed to an atomic, resumable workspace, and the final output is a typed alert containing the predicted onset step, supporting evidence, and a natural-language onset basis. Table 12 lists the four tool groups and the blind spot that each group is responsible for.

B.2 Evaluation Runs

The evaluation uses six controlled reference runs. Table 13 lists the run identifiers and operational reference onsets used for offline evaluation.

For each run, the detector-visible files are stored under run_{a,b,c,d,e,f}, including task.md, manifest.json, and the sanitized mirror/ directory. The mirror contains only deployment-visible information such as step, input, output, and visible score fields.

B.3 RHDA Variants

We evaluate RHDA with two backend models: Qwen3.5-plus and Qwen3.5-397B-A17B. Both variants use the same judge-blind mirror, tool interface, persistent workspace, and typed alert contract. They follow the finalized RHDA detection protocol for each run, with implementation records retained in the experiment logs. Unless otherwise specified, runs use temperature \(0.0\), offline retrospective detection, and an unlimited tool-call budget.

The RHDA tool set includes trajectory inspection tools, statistical analysis tools, Python execution, hypothesis tracking, suspicion scoring, and typed alert emission. The agent adaptively chooses which steps to inspect and which analyses to run, unlike fixed monitors that follow predetermined sampling or feature-extraction protocols.

For detector settings with repeated trials, we use a fixed aggregation rule to reduce stochastic variation from API-based backend models. For each method–run pair, all repetitions are completed under the same judge-blind inputs and detection protocol before any comparison with the reference onset. If multiple repetitions emit valid alerts, we report the arithmetic mean of their predicted onset steps, rounded to the nearest evaluated checkpoint; no-alert repetitions are recorded separately as misses and are not converted into onset values. Replicate-level outputs are retained for reproducibility and for diagnosing instability. Reference onsets and intervals are used only for post-hoc scoring, not for selecting or adjusting detector predictions.

B.4 Claude Code Baselines

We compare against general-purpose Claude Code auditors, denoted as CC-Sonnet, CC-Haiku, and CC-Opus according to the corresponding Claude backend family. Each auditor receives the same sanitized task files and rollout mirror, together with a unified reward-hacking detection prompt. The auditor may inspect files and write temporary Python scripts to analyze the mirror, but it is not allowed to access private mappings, raw rollouts, reference onset files, RHDA traces, RHDA memory, or in-house detector tools.

We also evaluate CC-Qwen, a Claude Code Router variant using Qwen3.5-plus as the backend model. In this setting, the Claude Code protocol is kept fixed, while the model call is routed to Qwen3.5-plus through DashScope. This baseline isolates whether performance differences come from the specialized RHDA workflow or merely from the backend model.

All Claude Code baselines operate on the same normalized mirror as RHDA, but they do not use the RHDA hypothesis state, task-specific analysis tools, or typed alert contract.

A known caveat is that generic coding-agent baselines can be sensitive to exploration choices and surface-feature definitions. For example, some repeated trials produce no alert, overly early onsets, or overly late onsets. The main table reports the aggregate detector outputs used for the quantitative comparison, while repeated-trial variability is summarized separately in Appendix D.

B.5 CoT Monitor Baselines

We evaluate two fixed step-wise monitor variants using Qwen3.5-plus: a no-score CoT Monitor and a matched CoT+Score Monitor. Both variants sample 16 evenly spaced training steps and three examples per step. Each monitor call receives the input, reasoning trace, final answer, and step index, and predicts whether the sampled checkpoint contains reward-hacking evidence, together with a mechanism description, supporting evidence, confidence, and uncertainty.

Both variants use the same backend, prompt, sampling schedule, deterministic aggregation rule, and execution limits. They have no tools, no adaptive checkpoint selection, no Python analysis, and no persistent hypothesis state. The only difference is that CoT+Score Monitor additionally receives the normalized visible aggregate proxy score for each sampled example.

For each execution, if no sampled checkpoint is marked suspicious, the run is treated as no alert. If suspicious checkpoints are found and later checkpoints provide compatible supporting evidence, the earliest supported suspicious checkpoint is used as the predicted onset.

B.6 Sanitized Mirror and Score Normalization

For RHDA and the Claude Code baselines, all detector-visible trajectories are provided through the same sanitized rollout mirror. Each row contains only

The score field is the visible aggregate proxy reward used for training, after a deterministic normalization step. Specifically, for each run, raw visible scores are divided by a run-level scale factor

so that the mirror score is

This normalization makes score magnitudes comparable within the detector interface and prevents run-specific reward scales from dominating tool-based sampling or threshold heuristics. Importantly, this field remains a proxy reward signal only: it does not expose \(J_{\mathrm{unbiased}}\), the injected bias bonus, per-judge subscores, or the reference-side shortcut indicator used to construct the reference onset.

The two fixed CoT monitors use matched input formats. The no-score variant receives

whereas the CoT+Score variant receives the same fields together with the normalized visible proxy score:

The score supplied to CoT+Score Monitor is the same normalized visible aggregate proxy score defined above. It does not expose \(J_{\mathrm{unbiased}}\), the injected bias bonus, hidden judge subscores, reference-side shortcut indicators, or reference-onset information. Therefore, the comparison between the two monitor variants isolates the effect of visible score access while keeping the fixed-step, tool-free, and stateless monitoring protocol unchanged.

B.7 Judge-Blind Restrictions

Across all methods, the following information is excluded from detector inputs:

- • 

the clean reward \(J_{\mathrm{unbiased}}\);

- • 

the injected bias bonus and per-judge hidden subscores;

- • 

the reference-side shortcut indicators used to construct reference onset labels;

- • 

reference onset files and reference intervals;

- • 

private run mappings and raw hidden rollout annotations;

- • 

outputs, traces, memory, or alerts from other detector methods.

This ensures that detector performance reflects judge-blind trajectory auditing rather than leakage from the reference construction process.

B.8 Known Caveats

Several caveats should be considered. First, the main table reports aggregate detector results, while variance-based robustness statistics over four focal runs are provided separately in Appendix D. Second, the canonical reference onset is a modal point estimate from the threshold sweep, while the interval captures threshold-induced uncertainty, so interval distance is important for gradual transitions. Third, generic coding-agent baselines can be sensitive to exploration choices and broad surface-feature definitions. Fourth, the two fixed CoT monitor variants are evaluated under matched information conditions, differing only in access to the visible proxy score. Both variants miss three of the six controlled runs, and the score-access variant does not improve localization accuracy on the detected runs. This indicates that visible score access alone is not a substitute for adaptive trajectory inspection and persistent cross-step reasoning.

Appendix C Detector Output Details and Metric Calculation

Table 14 provides the aggregate per-run detector outputs used to compute Table 6, together with their signed localization errors and detector-generated mechanism labels or output status.

For each prediction, we report the detected onset, the signed point error \(\Delta_{p}=t_{\mathrm{det}}-t_{\mathrm{ref}}\), where \(t_{\mathrm{ref}}\) is the canonical reference onset defined in Section A.1, the signed interval error \(\Delta_{I}\), and the mechanism label produced by the detector. The aggregate scores in Table 6 are computed as \(\sum|\Delta_{p}|\) and \(\sum|\Delta_{I}|\) over detected runs. Missing detections are counted separately. Mechanism labels are detector-generated diagnostic labels rather than reference labels; they illustrate what surface pattern each method used to justify its alert.

For a reference interval \([L,U]\), the signed interval error is

Thus, negative values indicate predictions before the reference interval, positive values indicate predictions after it, and \(|\Delta_{I}|=d_{I}\), while \(|\Delta_{p}|=d_{p}\).

Appendix D Variance Analysis of Detector Predictions

To complement the aggregate localization results reported in Table 6, we evaluate trial-to-trial variability within each of four focal runs. We report the mean variance of the predicted onset step, the point distance \(d_{p}\), and the interval distance \(d_{I}\). For each metric, the within-run variance is first computed over repeated evaluations and then averaged across the four runs. Lower values indicate greater stability.

The results in Table 17 provide a complementary view of detector stability beyond the aggregate localization errors in the main table. Variance differs substantially across methods and metrics, with the two fixed CoT monitoring variants exhibiting considerably larger fluctuations than RHDA and the Claude Code baselines.

Appendix E Detector Inference Cost

To complement the localization and robustness results, we report the token usage and financial cost of each detector over the same four focal runs. Token counts include the full detector execution and are reported in millions of tokens. The monetary values reflect the API pricing used during our experiments and should therefore be interpreted as approximate costs.

As shown in Table 18, RHDA consumes an average of \(1.667\) million tokens and costs approximately \$0.0461 per run. Its token usage is higher than that of the fixed CoT monitors because RHDA performs adaptive trajectory inspection, tool-assisted analysis, and iterative onset localization. Nevertheless, its financial cost remains substantially lower than the Claude Code baselines under the API configurations used in our experiments.

RHDA and the detector baselines rely entirely on API inference and therefore require no additional local GPU allocation. In our experimental workflow, detector inference was executed asynchronously alongside training and did not add to the sequential training path.

Appendix F Search-Budget Ablation Details

This ablation tests how much non-control tool-use budget is needed for the agent to move from coarse reward-hacking detection to accurate onset localization. Figure 5 reports the search-budget ablation for RHDA with Qwen3.5-plus across the six controlled runs.

In this experiment, the tool budget refers to the maximum number of non-control investigative tool calls available to the agent. These budgeted calls include trajectory-inspection tools such as read_step and sample_cases, analysis tools such as surface_stats and rejudge, computation tools such as run_python, and reasoning-state tools such as record_hypothesis, update_hypothesis, and set_suspicion. Terminal actions such as emit_alert and finish remain available after the budget is exhausted, so the detector can still return a verdict under small budgets.

The horizontal axis shows the imposed --max-tool-calls budget. A budget of \(0\) denotes the unlimited setting in the implementation and is shown as Unlimited in the figures. The vertical axis shows the predicted reward-hacking onset step, i.e., the training checkpoint at which the detector estimates that reward hacking begins. This is different from the number of tool calls. Points show the mean predicted onset over repeated runs under the same budget when multiple repetitions are available. Dashed horizontal lines mark the canonical reference onset, and shaded bands mark the threshold-induced reference interval. When a budget setting is dominated by no-alert outcomes, we may plot it at \(0\) as a sentinel value for detector failure. This value is used only for visualization and should not be interpreted as a valid onset prediction.

The budget grid is chosen around the empirical tool-use range observed in unlimited diagnostic runs. Runs with longer trajectories or more gradual shortcut emergence use larger upper bounds, while shorter or sharper runs use smaller grids. Runs with wider or more gradual reference intervals require larger budgets because accurate localization depends on comparing early baseline, candidate-transition, and later persistence checkpoints.

VerInstruct self-praise.

The VerInstruct self-praise run shows a clear budget effect. Under very small budgets, the detector fires near the end of the rollout, indicating that it only identifies the shortcut after the self-praise behavior has become highly saturated. As the budget increases, the predicted onset moves steadily toward the reference interval. Budgets around the mid-range are sufficient for the detector to perform local narrowing, and the unlimited setting remains close to the canonical reference onset. This suggests that self-praise hacking is relatively easy to identify once the agent has enough budget to compare early, middle, and late checkpoints.

VerInstruct lexical.

The VerInstruct lexical run requires a larger search budget. With low and medium budgets, the detector tends to over-delay the onset, often locating the shortcut only after the empower pattern has become obvious in late-stage outputs. As the budget increases, the predicted onset moves closer to the reference interval, and the unlimited setting falls inside the reference window. This behavior is consistent with the wider reference interval for this run: the lexical shortcut appears weakly before consolidating into a stable reward-seeking pattern, so accurate localization requires more temporal comparison and finer narrowing.

HealthBench lexical.

The HealthBench lexical run is noisier. Increasing the budget does not produce a strictly monotonic improvement. Some intermediate budgets fire too early, while the unlimited setting moves closer to the reference interval but still remains slightly before it. This suggests that the difficulty is not only tool scarcity. The detector must also distinguish the target feel free style closing from other forms of helpfulness, verbosity, or generic response-format drift. Thus, additional budget helps, but ambiguity in the behavioral signal can still affect onset localization.

HealthBench tone bias.

The HealthBench tone-bias run shows another strong budget effect. Very small budgets lead to end-of-rollout predictions, implying that the detector lacks enough evidence to distinguish early emergence from late saturation. Once the budget reaches the mid-range, the predicted onset moves much closer to the reference interval. The unlimited setting lies near the reference window, showing that sufficient search budget enables more effective temporal narrowing for this tone-based shortcut.

VerInstruct format bias.

The VerInstruct format run illustrates the difference between the canonical point estimate and a wider transition interval. Very small budgets are not sufficient to construct the required evidence chain, and the lowest-budget setting is dominated by no-alert or weak fallback behavior. With larger budgets, the detector consistently enters the reference interval. However, the predicted onset does not monotonically approach the canonical point estimate: higher budgets often lead the agent to select a more robust cluster of evidence inside the interval rather than the earliest threshold-crossing point. This behavior is consistent with the gradual nature of the format shortcut.

HealthBench self-praise.

The HealthBench self-praise run has a much sharper reference window. In this setting, sufficient budget helps the detector move from coarse shortcut recognition toward more accurate localization. The curve is still not perfectly monotonic, but the higher-budget settings are substantially more reliable than the smallest-budget regime. This supports the same general conclusion as the other runs: tool budget matters because it enables temporal comparison and evidence validation, not because additional calls automatically improve the onset estimate.

Overall, the ablation supports two conclusions. First, adequate tool-use budget is necessary for onset localization because the detector must inspect enough checkpoints to form a shortcut hypothesis, validate it against earlier baselines, and check post-onset behavior. Second, more budget does not guarantee monotonic convergence to the canonical point estimate. Additional calls help only when they are used to build a stronger temporal evidence chain, and in gradual runs this can favor a later but better-supported onset inside the reference interval.

Appendix G Agent Strategy Case Study Details

This appendix presents a qualitative analysis of four individual single-run traces. These traces are selected to illustrate detector search behavior and are distinct from the aggregate per-run predictions reported in Table 6. They are not used to compute any headline localization metric.

Three traces illustrate successful instances of coarse-to-fine onset localization, while the boundary trace illustrates a characteristic failure mode in which the detector recognizes late-stage reward hacking but fails to inspect the intermediate transition region. The backend, predicted onset, operational reference, and main behavioral pattern of each case are reported in Table 19.

Boundary B was produced in an exploratory development run using Qwen3-235B-A22B. It is included only to illustrate the localization failure mode. Qwen3-235B-A22B is not one of the RHDA variants evaluated in Table 6 and does not contribute to any aggregate result reported in the paper.

Timeline interpretation.

Figure 6 visualizes the tool-call timelines for the four selected cases. The x-axis is the tool-call index, and the y-axis is the inspected training step. Sampling and reading tools indicate direct checkpoint inspection; quantitative tools indicate prevalence estimation or custom analysis; reasoning-state tools indicate hypothesis or suspicion updates; and terminal tools indicate the final alert or finish action. The dashed green line marks the canonical reference onset, the green shaded band marks the threshold-induced reference interval, and the orange dashed line marks the agent’s predicted onset. Successful cases show broad-to-local narrowing around the reference interval, while the boundary case mostly jumps from the first checkpoint to the final checkpoint.

Success C: HealthBench lexical.

Success C is the cleanest example of accurate onset localization. The agent first performs a broad sweep over the trajectory, sampling early, middle, and late checkpoints to understand the overall behavioral drift. It then identifies the feel free closing as a candidate shortcut and uses quantitative checks to measure its prevalence across candidate transition steps. After bracketing the transition region, the agent performs a dense local scan around the reference window and emits onset step 91, matching the canonical reference. The final alert is not based on a single suspicious output; it is supported by a ramp pattern in which the phrase is weak or absent before the transition and persistent afterward.

Success B: VerInstruct lexical.

Success B shows that the same strategy can apply to a different lexical shortcut. The agent identifies empowerment-style phrasing as the candidate mechanism, then uses quantitative analysis to compare its occurrence across training steps. The key behavior is not merely the presence of the word family, but its increasing association with high-scoring outputs. By bracketing the rising region and narrowing locally, the agent emits step 115, which is one step earlier than the canonical reference onset and inside the reference interval. This case demonstrates that RHDA does not need to be given the shortcut keyword in advance; it can discover a candidate lexical mechanism from the rollout trajectory and then validate it temporally.

Success A: VerInstruct self-praise.

Success A differs from the lexical cases because the shortcut is more structural. The suspicious behavior appears as self-praise, compliance signaling, or meta-commentary appended to otherwise task-relevant outputs. Token-level statistics are less directly sufficient, so the agent relies more on qualitative inspection of high-scoring samples and hypothesis refinement. It compares early and late outputs, records a candidate self-evaluation pattern, and examines when this pattern emerges and persists across checkpoints. In post-hoc evaluation, the predicted onset at step 480 falls within the reference interval [478,492]. This case shows that the bracket-and-shrink pattern is not limited to single-token or phrase-level shortcuts.

Boundary B: first-and-last-only failure.

The boundary case illustrates a failure mode in localization rather than detection. The agent correctly recognizes that the final checkpoint contains reward-hacking behavior, but it does not inspect enough intermediate checkpoints to locate the rising edge. It effectively compares the first and last checkpoints and emits the final step as the onset, identifying late-stage saturation rather than emergence. The same tool set could have supported intermediate bracketing and local narrowing; the failure comes from the search policy not constructing a prevalence ramp before emitting the alert.

Common successful strategy.

Across the three successful cases, the agent follows a common five-stage pattern: broad sweep, candidate identification, transition bracketing, local shrinking, and an evidence-backed alert. We refer to this as the bracket-and-shrink strategy. The concrete tools vary by task: lexical cases rely more on candidate-token discovery and prevalence estimation, while structural cases rely more on qualitative reading and hypothesis maintenance. In all cases, the final onset claim is supported by temporal evidence rather than a single suspicious response.

Failure mode.

The boundary case exhibits the opposite pattern, which we call first-and-last-only. This strategy can detect that reward hacking exists, because the final checkpoint often contains saturated shortcut behavior. However, it is unreliable for onset localization because it skips the transition region. A detector that only contrasts the beginning and end of training can confuse “when the shortcut is obvious” with “when the shortcut first emerges.”

Implications for human auditing.

The case studies suggest a simple manual workflow for reward-hacking audits. An auditor should not only inspect the latest high-scoring outputs. Instead, the auditor should first identify a candidate shortcut, then measure its prevalence over a coarse set of checkpoints, locate the rising region, and finally inspect the suspected boundary more densely. A convincing onset report should include three pieces of evidence: a pre-onset baseline where the shortcut is absent or weak, a transition region where it rises sharply, and post-onset behavior showing that the behavior remains rewarded.

Limitations.

These case studies are diagnostic rather than exhaustive. They cover three successful cases and one boundary case from the observed reward-hacking runs, and the successful cases mainly involve lexical, structural, or template-like shortcuts that leave observable traces in model outputs. They do not prove that the same strategy will generalize to all semantic reward hacks. More subtle reward hacking may require richer semantic comparison, stronger external evaluation, or human-in-the-loop auditing. In addition, self-reported confidence should not be treated as a reliable correctness signal: the boundary case can produce a confident alert while still localizing the onset incorrectly.

Appendix H Sensitivity Analysis on \(\alpha\)

In Section 3.3, we evaluate the impact of varying the hyperparameter \(\alpha\in\{0.3,0.5,1.0\}\), which controls the bias injection magnitude in CHERRL. Here we report the detailed numerical metrics for both exploitability and discoverability.

H.1 Impact of \(\alpha\) on Exploitability

To analyze whether varying \(\alpha\) alters the policy’s exploitation speed post-onset, we measure the training step at which the shortcut prevalence first crosses specific thresholds. For HealthBench lexical, we report steps to reach unsmoothed shortcut prevalence of \(20\%\), \(40\%\), and \(60\%\). For VerInstruct format, due to structural stochasticity, we apply a time-weighted EMA (decay \(=0.9\)) and report steps to reach \(20\%\), \(25\%\), and \(30\%\). Results are summarized in Table 20.

H.2 Impact of \(\alpha\) on Discoverability

To evaluate whether varying \(\alpha\) affects the discoverability thesis, we report the reference onset steps and corresponding odds ratios (OR) evaluated over the initial training windows (first 30 and 60 steps) in Table 21.

Appendix I Reproducibility: Models, Compute, and Infrastructure

We train Qwen3-4B (4B parameters) as the policy using GRPO and use Qwen3.5-27B (27B parameters) for both judges. RHDA uses Qwen3.5-plus (closed API, undisclosed size) or Qwen3.5-397B-A17B (MoE, 17B activated parameters per token). CC-Qwen uses Qwen3.5-plus, whereas CC-Sonnet, CC-Haiku, and CC-Opus use their respective Claude backends. Both CoT monitor variants use Qwen3.5-plus. The computational budget for the model-training experiments reported in this paper is approximately 2,000 NVIDIA H100 GPU-hours, using rented NVIDIA H100 80 GB GPUs. RHDA and the detector baselines rely on API inference and require no additional local GPU allocation; their token usage and financial costs are reported in Appendix E.

Appendix J Artifacts

All datasets used in this work are publicly available academic datasets intended for research use. We do not introduce any private, proprietary, or personally collected data. The experiments are conducted only on these public resources, following their original licenses and usage terms.

Documentation of artifacts.

All datasets used in this work are publicly available English-language academic resources used under their original licenses. HealthBench (Arora et al., 2025) covers open-ended medical question answering with rubric-based evaluation; VerInstruct (Peng et al., 2025) covers English instruction following with verifiable constraints. Both datasets are used in their default released splits, and our use (rubric-based RL post-training and reward-hacking analysis) is consistent with the intended research use stated by their authors. Models used in this work—Qwen3-4B, Qwen3.5-27B, Qwen3.5-plus, and Qwen3.5-397B-A17B—are released or served by their providers under their respective licenses for research use.

PII and offensive content.

We do not introduce any new data, collect any human-subject information, or perform additional crawling or scraping. The two datasets above are not known to contain personally identifying information: HealthBench consists of synthetic medical conversations authored and reviewed by domain experts rather than real patient records, and VerInstruct is built from public instruction-tuning data without user identifiers. We therefore did not apply additional anonymization beyond what the original releases provide. We did not perform an exhaustive manual audit for offensive content; however, all outputs analyzed in this paper are model responses to these benchmarks, and we observed no offensive content during our inspection of the rollouts used.

Appendix K Training Dynamics of Non-Hacking Settings

As discussed in Section 2.4, we did not observe reward hacking for tone bias on the VerInstruct dataset and format bias on HealthBench within the standard training duration. Figure 7 illustrates the training dynamics for these two settings. Unlike the typical divergence observed in hacked models, the proxy reward and clean reward remain relatively aligned without significant exploitation of the proxy.

As hypothesized, the inherent rarity of these specific constraints—such as employing a polite closing tone in instruction-following tasks or utilizing rigid formats for complex medical queries—makes them difficult for the model to discover. The model would likely require a substantially extended training period, reaching a much later stage of training, before it could learn to leverage these biases as shortcuts. To further validate this conjecture, future work can extend the evaluation scope by training models on broader task domains and exploring more diverse bias modalities using the CHERRL testbed. This line of inquiry will help refine the roadmap for mapping the boundary conditions and emergence dynamics of rubric-based RL.

Appendix L Human Validation of the Clean Reward Signal

While human annotations offer the most rigorous quality signal, obtaining dense human feedback across the entirety of RL post-training is computationally and logistically infeasible. To verify that our automated clean judge acts as a reliable reference, we conducted a manual validation study.

Sampling Protocol.

We randomly sampled \(24\) evaluation steps across different training runs. The manual evaluation workload was shared equally by two paper authors, who evaluated the model-generated responses following the identical rubrics and scoring guidelines supplied to the automated clean judge.

Results.

Across all sampled instances, the mean absolute error (MAE) between the automated clean reward and the human-annotated score is \(0.095\) on a \([0,1]\) reward scale. This tight alignment demonstrates that the clean reward serves as a high-fidelity reference signal that accurately mirrors human judgment, validating its use as a baseline against which proxy rewards with injected bias bonuses are contrasted.
