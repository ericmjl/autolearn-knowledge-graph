---
title: "AgentV-RL: Scaling Reward Modeling with Agentic Verifier"
type: "raw-source"
url: "https://arxiv.org/html/2604.16004v1"
author: "Affiliation College, Artificial Intelligence, Fudan University Email jzzhang"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-12-03T02:01:56Z"
created: "2026-12-03T02:01:56Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Affiliation College, Artificial Intelligence, Fudan University Email jzzhang  
> **Title:** AgentV-RL: Scaling Reward Modeling with Agentic Verifier  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2604.16004v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-agentv-rl-scaling-reward-modeling-with-agentic-verifier|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: What does the small-verifier SFT train and does it transfer across model families?

## Archived text

AgentV-RL: Scaling Reward Modeling with Agentic Verifier

Abstract

Verifiers have been demonstrated to enhance LLM reasoning via test-time scaling (TTS). Yet, they face significant challenges in complex domains. Error propagation from incorrect intermediate reasoning can lead to false positives for seemingly plausible solutions, while lacking external grounding makes verifiers unreliable on computation or knowledge-intensive tasks. To address these challenges, we propose Agentic Verifier, a framework that transforms reward modeling into a multi-turn, tool-augmented deliberative process. We introduce complementary forward and backward agents: one traces solutions from premises to conclusions, while the other re-checks conclusions against their underlying premises. This bidirectional process enables a comprehensive, reliable, and interpretable assessment of solutions. To facilitate practical deployment, we propose AgentV-RL. Through proactive exploration and reinforcement learning, the verifier autonomously interleaves tool-use with internal reasoning. Extensive experiments show that Agentic Verifier yields consistent performance gains under both parallel and sequential TTS. Notably, our 4B variant surpasses state-of-the-art ORMs by 25.2%, positioning it as a promising paradigm for agentic reward modeling. Our code is available at GitHub.

1 Introduction

Recent milestones on the International Mathematics Olympiad by OpenAI and Google (OpenAI, 2025; DeepMind, 2025) highlight the rapid ascent of reasoning models like Gemini-3 and DeepSeek-Math-V2 (Shao et al., 2025). To push the capability boundaries of LLM, scaling inference-time compute has emerged as a prevalent trend (Muennighoff et al., 2025b; Huang and Yang, 2025; Chen et al., 2025a). Whether through parallel methods (e.g., Best-of-\(N\)) or sequential refinement, the efficacy of Test-Time Scaling (TTS) is fundamentally dependent on the Reward Model, i.e., verifier, serving as the critical compass for guiding the search process and discerning solution quality.

Existing reward models, represented by outcome-level RM (ORM, Zhong et al., 2025; Wang et al., 2024a; Zhang et al., 2025a) and process-level RM (PRM, Zhang et al., 2025d; Chen et al., 2025c; Lightman et al., 2024; Cui et al., 2025), only output scalar values while lacking interpretability. Though recent efforts utilize the next-token prediction objective for training Generative Reward Model (GenRM, Mahan et al., 2024a; Zhang et al., 2025b; Chen et al., 2025d; Liu et al., 2025d), this line of work typically employs single-turn reasoning to assess the candidate solution. Specifically, this prevalent paradigm suffers from critical limitations in Figure 1: (1) Error propagation, since LLM are mostly trained on correct or near-correct solutions, they struggle to obtain correct verdict conditioned on flawed solution, easily misled by superficially plausible but incorrect answers (Zhang et al., 2025b). (2) External grounding, verifiers often struggle with computation-intensive or knowledge-heavy domains. Without integration with symbolic solvers or external tools (Dong et al., 2025a; Feng et al., 2025; Dong et al., 2025b), they are prone to hallucinations that render unstable performance. These limitations highlight the trend for a paradigm shift towards agentic reward modeling through multi-turn reasoning integrated with external tools.

To bridge this gap, we propose Agentic Verifier, a multi-agent framework that emulates rigorous human-like checking. Inspired by mathematical proof strategies, Agentic Verifier coordinates two specialized agents: the forward agent and the backward agent. The forward agent, responsible for sufficiency checking by tracing the logical flow from premises to conclusion, and the backward agent performs necessity checking by validating that the whether the solution is grounded in the problem constraints. Both agents are empowered with multi-turn reasoning and tool-augmented verification capabilities: they can iteratively decompose complex solutions into verifiable sub-steps, invoke external tools such as code interpreters for numerical calculation. Together, this collaborative mechanism allows a comprehensive review that ensures a reliable verdict, proactively identifying immediate flaws or unwarranted content.

To address the challenges inherent in training multi-agent systems, we introduce AgentV-RL to distill this multi-agent capacity into a single model. This recipe comprises an end-to-end synthetic data engine that automatically generates verification trajectories and conducts quality control, and a two-stage training schema to unlock the reasoning potential. By automatically constructing verification trajectories that encompass a broad spectrum of logical and computational challenges, this synthetic engine not only alleviates data scarcity but also ensures comprehensive coverage of difficult reasoning patterns. Building on this foundation, our two-stage training recipe is designed to empower the verifier multi-turn, long-horizon, and tool-integrated reasoning by rejection sampling fine-tuning followed by RL.

Finally, we conduct thorough experiments to review the effectiveness of Agentic Verifier under extensive settings. For parallel TTS, i.e., BoN (Best-of-N), our Agentic Verifier outperforms proprietary reasoning models and off-the-shelf BT-RMs on mathematics. Remarkably, our 4B variant consistently outperforms INF-ORM-Llama3.1-70B (Minghao Yang, 2024), an outcome reward model with ten times more parameters. For sequential TTS, Agentic Verifier serves as an effective critique model and provides desirable feedback to help correct the actor’s flaws. In-depth analysis in Sec. 4 confirms its efficacy and improves actor performance. Overall, our main contributions are:

- • 

We offer an agentic paradigm for reward modeling, Agentic Verifier, orchestrating two specialized agents to proactively identify flaws in seemingly plausible solutions.

- • 

We introduce AgentV-RL, a scalable recipe that distills the capabilities of multi-agents into a single LLM, empowering the verifier with multi-turn, long-horizon, and tool-integrated reasoning.

- • 

Empirical experiments demonstrate the efficacy of the proposed method. Notably, our 4B variant outperforms the state-of-the-art ORM and attains up to 25.2% improvements.

2 Related Work

Reward Model (RM).

RMs play a pivotal role in aligning large language models (LLMs) with human preferences. Traditional outcome-level RMs, assign scalar rewards to the complete response based on preference rankings (Zhong et al., 2025; Wang et al., 2024a). To address the limitations of sparse supervision, PRMs provide dense signals by supervising intermediate steps (Zhang et al., 2025d; Chen et al., 2025c; Lightman et al., 2024; Cui et al., 2025). Recent work has explored generative reward models (GenRMs), which reformulate reward modeling as next-token prediction that generates natural-language feedback (Mahan et al., 2024b; Chen et al., 2025b; Zhang et al., 2024; Li et al., 2025). Building on this paradigm, rubric-based GenRMs dynamically construct task-specific rubrics and reason about evaluation criteria (Guo et al., 2025a; Liu et al., 2025c; Chen et al., 2025d; Guo et al., 2025b). In parallel, several approaches augment RMs with tool under LLM-as-Judge framework (Li et al., 2024; Xu et al., 2025; Peng et al., 2025). However, existing methods either do not tightly integrate tool execution into the reasoning process or fail to provide point-wise feedback required for test-time scaling (TTS). In contrast, our work reformulates verification as an agentic, multi-turn process, enabling test-time exploration and reliable assessment.

Test-Time Scaling and Verifiers.

Recent work has shown that scaling inference-time compute can substantially improve LLM reasoning, and test-time scaling (TTS) has emerged as a general paradigm for both parallel selection and sequential refinement Muennighoff et al. (2025a). Within this setting, critique-based methods use auxiliary models to guide actor correction and self-improvement at test time Xi et al. (2024a), while more recent studies show that reward models and process verifiers themselves can also benefit from additional inference-time computation Liu et al. (2025b); Khalifa et al. (2026). Our work is closely related to this line, but differs in that we cast verification as a bidirectional, multi-turn, tool-augmented process, enabling both sufficiency and necessity checking under parallel and sequential TTS.

3 Method

In this paper, we focus on the interactive TTS behavior between the actor and verifier on mathematics. The actor is involved in solving problems, while the verifier provides supervisory feedback on the generated solution chains.

Parallel Scaling.

Best-of-N (BoN) has emerged as a prevalent parallel sampling strategy that leverages a verifier to select high-quality solutions (Gui et al., 2024; Kang et al., 2025). Specifically, for a given input \(x\), the actor samples \(k\) candidate solutions, denoted as \(\{y^{(j)}\}_{j=1}^{k}\). Subsequently, the verifier \(\pi_{\psi}\) assesses these candidates and generates a verifying rationale \(f\) to evaluate their correctness. The solution with the highest confidence score in \(\pi_{\psi}\) is then selected. This confidence score is defined as the likelihood of the token within the verifying critique \(f\), calculated as:

where \(\mathbf{I}\) is the instruction: Is the solving process correct? ( / ).

Sequential Scaling.

Given query \(x\) and an initial solution \(y_{0}\), the verifier analyzes the solving process and provides supervisory critique, i.e., \(f_{0}\sim\pi_{\psi}(x,y_{0})\). The actor then receives this feedback and refines its solution as \(y_{1}\). This refinement cycle can be repeated for multiple rounds until a correct answer is obtained or stopping criterion, formally expressed as

3.1 Agentic Verifier

Prevalent GenRMs suffer from error propagation and attention drift due to the single-turn reasoning shown in Figure 1, which limits their efficacy for reliable verification. As depicted in Figure 2, we propose Agentic Verifier coordinating complementary forward and backward agents that trace solutions from premises to conclusions and re-examine conclusions against their premises. Both agents are accommodated with multi-turn reasoning and tool-augmented verification: they can iteratively decompose complex solutions into verifiable sub-steps, and invoke external tools like code for numerical calculation. We provide comprehensive details in Appendix B.2.

3.2 Task Definition

Formally, given \(\mathcal{D}=\left\{\left(x,g\right)\right\}\), where \(x\) and \(g\) is the question and ground truth. The actor \(\pi_{\theta}\) generates the solution \(y\sim\pi_{\theta}(\cdot|x)\) autoregressively, which consists of the step-by-step CoT rationale and the final answer \(\tilde{y}\). Following Xi et al. (2024b); Zhang et al. (2025b), we investigate two popular Test-Time Scaling paradigms: Parallel Scaling and Sequential Scaling.

Forward Agent.

Starting from the problem premises, forward agent sequentially traces the solution path to review whether each step in the solution is correct, and validate whether the preceding step constitutes a sufficient condition for the subsequent derivation. To inspire the agent’s capabilities, we adopt a "Plan-Validate-Verdict" strategy in Figure 3:

- • 

Planning. This phase aims at decomposing the overcomplicated reasoning solution into a sequence of atomic, verifiable sub-steps \(\Pi=\{v_{1},v_{2},\dots,v_{n}\}\). The agent formulates an explicit plan specifying the logical flow for the subsequent stage. This plan includes specific checkpoints and necessary calculations, establishing a structured template for the whole verification.

- • 

Validation. After receiving the plan \(\Pi\), the agent examines the correctness of each atomic step \(v_{i}\), ensuring the logical sufficiency between \(v_{i-1}\) and \(v_{i}\). The agent is empowered to invoke Python interpreter and incorporate the execution results into the reasoning chain. Following Yao et al. (), involve multiple rounds of Thought-Action-Observation: where the agent articulates thoughts \(s\), performs actions \(a\) (Python), and receives observations \(o\) as feedback from the interpreter. Action segments invoking python are closed by and more details are provided in Appendix B.2.3.

- • 

Verdict. In the final stage, the agent transitions from a local, step-wise analysis to a global, holistic assessment. It aggregates the evidence collected during the previous phase to issue a definitive judgment on the solution’s correctness. The output is a strict binary classification ( / ) enclosed by and we adopt the logits of serving as the confidence signal for the verdict.

Backward Agent.

The backward agent is designed to identify errors the forward agent may overlook, such as solutions that superficially logically sound but fail to satisfy problem constraints or omit necessary proof. It verifies the necessity of a solution by reasoning in reverse, from the final answer back to the problem statement. Following the "Plan-Validate-Verdict" pipeline, the backward agent decomposes the solution into backward-checkable steps, systematically checks whether all required conditions are fulfilled. We aggregate the results from forward and backward agents for a bidirectional and reliable assessment in Appendix C.3.

3.3 AgentV-RL

The bidirectional design detailed above provides an effective multi-agent framework for identifying flaws in the candidate solution. Furthermore, to distill the capability of the multi-agent into a single LLM, a dedicated training recipe is necessary. In this section, we propose AgentV-RL, a scalable recipe comprising a synthetic data engine and a two-stage training schema.

3.3.1 Synthetic Trajectories Sampling

To bootstrap the verifier in performing tool-integrated verification, we design a synthetic data pipeline to obtain multi-turn high-quality trajectories. To achieve this, we curate the data by filtering high-quality public datasets, including Polaris (An et al., 2025), DeepScaleR-40K (Luo et al., 2025), and AReaL-boba-106k (Mei et al., 2025). For the diversity of synthetic data, we sample \(k\) solutions for each question (setting \(k=8\)) and filter out questions(where \(k\) solutions are all correct/incorrect). This yields an initial dataset containing solution candidates, \(\mathcal{D}_{init}=\{x,y,l\}\), where \(l\in\{\text{\raisebox{0.86108pt}{\hbox to34.9pt{\vbox to11.66pt{\pgfpicture\makeatletter\hbox{\hskip 17.45201pt\lower-2.4pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {}{ {{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#303A52} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.8pt} \lx@inpgf@ignorespaces{{}{}{{ {}{}}}{ {}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#303A52} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.8pt} \lx@inpgf@ignorespaces{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M -23.59 -2.77 h 47.19 v 15.03 h -47.19 Z}{fill:none} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{-15.05202pt}{0.0pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 -20.83 0)} \pgfsys@hbox{64}\lxSVG@closescope }}} \lxSVG@closescope }}} } \lxSVG@closescope \hbox to0.0pt{}{{ {}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}}}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}}}/\text{\raisebox{0.86108pt}{\hbox to36.34pt{\vbox to11.74pt{\pgfpicture\makeatletter\hbox{\hskip 18.16795pt\lower-2.4pt\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#000000} \lxSVG@begingroup@{fill=#000000} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.4pt} \lx@inpgf@ignorespaces\nullfont\hbox to0.0pt{\lxSVG@begingroup@{_scopebegin=1} {}{ {{}}\lx@inpgf@ignorespaces\hbox{\hbox{{\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#303A52} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.8pt} \lx@inpgf@ignorespaces{{}{}{{ {}{}}}{ {}{}} {{}{{\lx@inpgf@ignorespaces}}}{{}{\lx@inpgf@ignorespaces}}{}{{}{\lx@inpgf@ignorespaces}} {\lxSVG@begingroup@{_scopebegin=1} \lxSVG@begingroup@{stroke=#303A52} \lxSVG@setlinewidth{\the\pgflinewidth}\lxSVG@begingroup@{stroke-width=0.8pt} \lx@inpgf@ignorespaces{}\lxSVG@stroke\lxSVG@drawpath@unclipped{M -24.59 -2.77 h 49.17 v 15.14 h -49.17 Z}{fill:none} \lx@inpgf@ignorespaces \lxSVG@closescope }{{{{\lx@inpgf@ignorespaces}}\lxSVG@begingroup@{_scopebegin=1} \lxSVG@transformcm{1.0}{0.0}{0.0}{1.0}{-15.76796pt}{0.0pt}\lxSVG@begingroup@{transform=matrix(1.0 0.0 0.0 1.0 -21.82 0)} \pgfsys@hbox{64}\lxSVG@closescope }}} \lxSVG@closescope }}} } \lxSVG@closescope \hbox to0.0pt{}{{ {}{}{}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}}}{\lx@inpgf@ignorespaces}{\lx@inpgf@ignorespaces}\hss}\lxSVG@discardpath\lxSVG@closescope \hss}}\lxSVG@closescope\endpgfpicture}}}}\}\) indicates the correctness of the solution \(y\).

Based on \(\mathcal{D}_{init}\), we employ the LLM to automate the generation of tool-augmented verification trajectories. Specifically, LLM role plays either the forward or backward Agent, generating verification trajectory \(\mathcal{H}\) that concludes with a final verdict \(\tilde{l}\). Besides, we retain only those trajectories where the predicted verdict \(\tilde{l}\) matches the ground truth \(l\) for quality controlling. This results in the final dataset \(\mathcal{D}_{\text{sft}}\), which comprises both positive and negative verification examples:

where the former term denotes the positive rollout \(\mathcal{H}^{+}\) verified as , and the latter is negative rollout \(\mathcal{H}^{-}\) validated as .

3.3.2 Rejection Fine-tuning

With the synthetic dataset \(\mathcal{D}_{\text{sft}}\), we conduct supervised fine-tuning (SFT) to endow the verifier with agentic proficiency. This stage is designed to align the model’s behavior with the multi-turn, decision-making processes.

The core objective is to encourage the verifier to reproduce stepwise reasoning and effective tool interaction. Formally, for each data point \((x,y,\mathcal{H})\), where \(x\) is the problem, \(y\) is the candidate solution, and the annotated verification trajectory \(\mathcal{H}=(\tau_{0},\tau_{1},\ldots,\tau_{n})\), where each \(\tau_{i}\in\{s_{i},a_{i},o_{i}\}\), we optimize the following loss:

3.3.3 Reinforcement Learning

To further unlock the reasoning potential of the Agentic Verifier and incentivize autonomous exploration, we integrate Group Relative Policy Optimization (GRPO) within our recipe. Following the SFT phase, this stage aims to optimize the reasoning patterns to achieve multi-turn, long-horizon, and tool-integrated reasoning. Specifically, we sample a group of candidate trajectories from verifier \(\pi_{\psi}\) for each question-solution pair,

where \(\mathbf{I}\) represents the specific instruction prompt. In our experiments, we employ a mixed sampling strategy where \(\pi_{\psi}\) acts as either forward agent or backward agent, allowing balanced optimization for dual-perspectives.

4 Experiments

Verifiable Reward.

We apply a binary outcome-level reward by comparing the consistency between the predicted verdict \(\tilde{l}\) and ground truth \(l\),

Following Yu et al. (2025), we dynamically filter those zero reward-variance groups of rollouts, which is too easy or hard for policy model (predominantly all +1 or all -1). Then derive the normalized advantages \(\hat{A}_{i,t}\) within each group and update the verifier with the objective:

where \(r_{i,t}(\psi)=\frac{\pi_{\psi}\left(\mathcal{H}_{i}\mid x,y,\mathcal{H}_{i,&lt;t}\right)}{\pi_{\psi_{\text{old }}}\left(\mathcal{H}_{i}\mid x,y,\mathcal{H}_{i,&lt;t}\right)}\) is the importance sampling ratio. To mitigate the risk of memorizing environment observations, we exclude the compiler execution from the loss calculation.

4.1 Setup

Task.

We evaluate the proposed method from two popular TTS paradigms: parallel scaling and sequential scaling. The former focuses on BoN, while the latter is verifier-revision iteratively. We conduct experiments on widely used reasoning benchmarks: GSM8K (Cobbe et al., 2021), AIME24 (AIME, 2024), MATH500 (Lightman et al., 2024) and Gaokao2023 (Liao et al., 2024).

Implementation Details.

We utilize Qwen3-4B (Yang et al., 2025a) as our base model. In the SFT phase, the verifier is trained on 15K synthesized samples constructed in Section 3. The model is subsequently further optimized using GRPO on an additional 50K samples. We provide implementation illustrations in Appendix C.4.

Evaluation Setting.

For parallel scaling, we report the accuracy under different sampling rollouts \(N\), where the verifier scores \(N\) candidate solutions and selects the highest-scoring one as the final output. For sequential scaling, we report the average accuracy at each refinement iteration, together with \(\Delta_{\uparrow}\) and \(\Delta_{\downarrow}\), which measure the rates of correction and degradation relative to the previous iteration. To ensure strict comparability, all verifier variants are evaluated on the same fixed candidate pool and the same initial solution for each problem instance. Additional evaluation details and baseline descriptions are provided in the Appendix C.1 and C.2.

4.2 Main Result

Agentic Verifier improves Best-of-N sampling performance.

Table 1 reports BoN performance across state-of-the-art competitors. We make several key observations: (1) Agentic Verifier delivers consistently strong results across all benchmarks, establishing new state-of-the-art performance. Notably, Agentic-Verifier-Qwen3-4B achieves the highest accuracy on MATH500 (up to 79.0%), surpassing the previous best outcome-level RM, Skywork-V2-Llama-8B, by a substantial margin of 25.2 percentage points. Similar trends are observed for GSM8K, Gaokao2023, and AIME24, with our model maintaining significant leads. (2) Importantly, as the number of BoN samples \(N\) increases (from 32 to 128), Agentic Verifier’s performance continues to improve steadily, particularly on challenging benchmarks like AIME24. On AIME24, the 4B variant reaches 53.3% accuracy at \(N=128\), while all baselines—including larger models—remain significantly lower. (3) Our variants deliver a substantial improvement compared to the base model, e.g. Qwen3-4B and Llama-3.1-8B. The substantial gains stem from the bidirectional verification and seamless tool integration in the proposed framework, enabling it to scrutinize reasoning chains and catch subtle errors—especially for challenge benchmarks like AIME24.

Agentic Verifier provides effective guidance for iterative refinement.

To assess the helpfulness of the verifiers’ feedback, we conduct a thorough analysis of critique-revision strategies with different verifiers. Based on the results in Table 2, we can conclude: (1) In the 1-st turn, the actor achieves 94.6% accuracy on GSM8K and 84.2% on MATH500 with the critique from Agentic-Verifier-Qwen3-4B. As indicated by the up to 41.6% \(\Delta_{\uparrow}\) (percentage of wrong solutions corrected), while maintaining a minimal rate 0.6% of incorrectly revised solutions (\(\Delta_{\downarrow}\)). Agentic Verifier delivers high-quality critiques that assist the actor in correcting erroneous solutions. (2) Compared to other verifiers, Agentic Verifier achieves faster convergence: significant performance boosts are observed in the first one or two refinement rounds. The performance remains stable or only slightly declines in later iterations, avoiding the degradation encountered like DS-Distill-14B. This robustness can be attributed to its agentic multi-turn reasoning and tool-augmented verification mechanisms, which allow it to maintain rigorous oversight throughout the refinement process.

4.3 Analysis

4.3.1 Ablation Study

Effectiveness of Bidirectional Components.

Recall that Agentic Verifier comprises two specialized agents: a forward agent that traces the logical flow from premises to conclusion within the candidate solution, and a backward agent that verifies necessity by reasoning from the final conclusion back to the original query. To assess the individual contributions of each agent, we conduct an ablation study comparing two variants on both BoN sampling and verifier-revision, as presented in Fig. 4: (a) forward agent only, and (b) backward agent only. Both variants achieve competitive results; however, Agentic Verifier, which integrates both agents, achieves the state-of-the-art performance. This demonstrates that our bidirectional design objectives are synergistic, leading to improved generalization and reliable verification.

Effectiveness of Tool Usage.

We observe that even the variant without tool already significantly outperforms the base model, indicating that the Agentic Verifier itself contributes substantially to performance gains, beyond what is achieved by tool alone. When the tool is incorporated, performance improves further. Notably, tool usage remains moderate and stable in practice. For a detailed analysis, including ablations and execution statistics, please refer to Appendix C.5.

Training Recipe.

We explore the key ingredients in our training recipe. Through a series of controllable studies, we quantitatively evaluate the effect of our main design choices by comparing the following configurations: Train-free, SFT, and SFT+RL. Figure 5 presents the results of our experiments and more details about settings can be found in Appendix C.4. We observe that the Train-free variant already achieves relatively competitive results, outperforming the base model by up to 2.6 points on Gaokao2023. Furthermore, the SFT variant demonstrates additional performance gains, confirming the effectiveness of our synthetic data engine. Finally, the introduction of RL further unlocks the model’s reasoning potential by enabling direct interaction with the environment and optimizing behavioral patterns.

4.3.2 Scaling Effect

Scaling Inference-time Compute.

Scaling Model Size.

We also examine the effect of scaling model size under train-free setting. As shown in Table 3, larger models consistently achieve higher accuracy across benchmarks. Scaling from 0.6B to 1.7B parameters yields an improvement of 5.2 points on Gaokao2023, with further gains observed at Qwen3-4B. These findings demonstrate that scaling up model capacity continually benefits from our agentic framework.

4.3.3 Generalization Performance

We further evaluate Agentic Verifier on LiveCodeBench Jain et al. (2024) and HotpotQA Yang et al. (2018) to test its versatility on competitive code and multihop QA. Agentic-Verifier-Qwen3-4B achieves superior performance on both benchmarks (Table 4), confirming that our bidirectional, tool-augmented paradigm generalizes to broader reasoning domains. See Appendix C.6 for experimental details.

4.3.4 Latency Analysis

Computational Overhead.

As detailed in Table 5, Agentic Verifier achieves the highest accuracy at the expense of increased tokens and latency. This overhead stems from its multi-turn deliberative process, yet the Forward and Backward variants provide scalable trade-offs for resource-constrained settings. Benchmark results are averaged over trajectories using batch size of 128 on A100 GPU.

5 Conclusion

This paper introduces Agentic Verifier, an agentic reward modeling paradigm that leverages multi-turn, tool-augmented verification. By orchestrating forward and backward agents, our approach enables comprehensive and interpretable solution checking. Extensive experiments show that Agentic Verifier achieves substantial improvements in both parallel and sequential TTS, outperforming SOTA ORM and PRM. These results highlight Agentic Verifier as a promising direction for advancing agentic reward modeling. We hope our work provides meaningful insights for the development of reward models and inspires future research on autonomous verification and reasoning.

6 Limitations

Though Agentic Verifier displays state-of-the-art effectiveness, several limitations should be noted. First, the reliance on synthetic, tool-augmented data may not fully represent the variety of real-world reasoning problems, which impede generalization. Second, the multi-turn process increases computational cost, presenting challenges for real-time or resource-limited deployment. Finally, the framework’s performance is tied to the coverage and reliability of external tools, which can be a bottleneck for certain tasks. Future work will focus on optimizing efficiency, broadening tool integration, and improving adaptability to a wider range of tasks.

7 Ethics Statement

This paper introduces an agentic reward modeling paradigm designed to enhance the reliability of automatic solution verification. The methods and findings presented are intended solely for research purposes; Our study does not pertain to malicious applications, unintended uses, or issues related to fairness, privacy, security, crowdsourcing, or human subject research.

Acknowledgments

The authors wish to thank the anonymous reviewers for their helpful comments. This work was partially funded by National Key R&D Program of China No.2025ZD0215702, National Natural Science Foundation of China (No. 162576106, 62476061, 62376061).

References

- AIME2024. External Links: Link Cited by: §4.1.
- POLARIS: a post-training recipe for scaling reinforcement learning on advanced reasoning models. External Links: Link Cited by: §3.3.1.
- InternLM2 technical report. External Links: 2403.17297 Cited by: §C.2.
- Seed-prover: deep and broad reasoning for automated theorem proving. arXiv preprint arXiv:2507.23726. Cited by: §1.
- Judgelrm: large reasoning models as a judge. arXiv preprint arXiv:2504.00050. Cited by: §2.
- Better process supervision with bi-directional rewarding signals. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 14471–14485. Cited by: §1, §2.
- RM-R1: reward modeling as reasoning. CoRR abs/2505.02387. External Links: Link, Document, 2505.02387 Cited by: §1, §2.
- Training verifiers to solve math word problems. CoRR abs/2110.14168. External Links: Link, 2110.14168 Cited by: §4.1.
- Process reinforcement through implicit rewards. External Links: 2502.01456, Link Cited by: §1, §2.
- Advanced version of gemini with deep think officially achieves gold-medal standard at the international mathematical olympiad. External Links: Link Cited by: §1.
- DeepSeek-r1: incentivizing reasoning capability in llms via reinforcement learning. External Links: 2501.12948, Link Cited by: §C.2.
- Agentic entropy-balanced policy optimization. CoRR abs/2510.14545. External Links: Link, Document, 2510.14545 Cited by: §1.
- Tool-star: empowering llm-brained multi-tool reasoner via reinforcement learning. CoRR abs/2505.16410. External Links: Link, Document, 2505.16410 Cited by: §1.
- ReTool: reinforcement learning for strategic tool use in llms. CoRR abs/2504.11536. External Links: Link, Document, 2504.11536 Cited by: §1.
- The llama 3 herd of models. External Links: 2407.21783, Link Cited by: §C.2.
- BoNBoN alignment for large language models and the sweetness of best-of-n sampling. In Advances in Neural Information Processing Systems 38: Annual Conference on Neural Information Processing Systems 2024, NeurIPS 2024, Vancouver, BC, Canada, December 10 - 15, 2024, A. Globersons, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. M. Tomczak, and C. Zhang (Eds.), External Links: Link Cited by: §3.
- CritiQ: mining data quality criteria from human preferences. arXiv preprint arXiv:2502.19279. Cited by: §2.
- Reward reasoning model. arXiv preprint arXiv:2505.14674. Cited by: §2.
- Skywork-o1 open series. Zenodo. External Links: Document, Link Cited by: §C.2.
- Gemini 2.5 pro capable of winning gold at imo 2025. arXiv preprint arXiv:2507.15855 7, pp. 7. Cited by: §1.
- Livecodebench: holistic and contamination free evaluation of large language models for code. arXiv preprint arXiv:2403.07974. Cited by: §4.3.3.
- Scalable best-of-n selection for large language models via self-certainty. CoRR abs/2502.18581. External Links: Link, Document, 2502.18581 Cited by: §3.
- Process reward models that think. Trans. Mach. Learn. Res. 2026. External Links: Link Cited by: §2.
- Tool-augmented reward modeling. In The Twelfth International Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024, External Links: Link Cited by: §2.
- Generalist reward models: found inside large language models. arXiv preprint arXiv:2506.23235. Cited by: §2.
- MARIO: math reasoning with code interpreter output - A reproducible pipeline. In Findings of the Association for Computational Linguistics, ACL 2024, Bangkok, Thailand and virtual meeting, August 11-16, 2024, L. Ku, A. Martins, and V. Srikumar (Eds.), pp. 905–924. External Links: Link, Document Cited by: §4.1.
- Let’s verify step by step. In The Twelfth International Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024, External Links: Link Cited by: §1, §2, §4.1.
- Skywork-reward-v2: scaling preference data curation via human-ai synergy. arXiv preprint arXiv:2507.01352. Cited by: §C.2.
- Inference-time scaling for generalist reward modeling. CoRR abs/2504.02495. External Links: Link, Document, 2504.02495 Cited by: §2.
- Inference-time scaling for generalist reward modeling. arXiv preprint arXiv:2504.02495. Cited by: §2.
- Inference-time scaling for generalist reward modeling. CoRR abs/2504.02495. External Links: Link, Document, 2504.02495 Cited by: §1.
- DeepScaleR: surpassing o1-preview with a 1.5b model by scaling rl. Note: Notion Blog External Links: Link Cited by: §3.3.1.
- Generative reward models. CoRR abs/2410.12832. External Links: Link, Document, 2410.12832 Cited by: §1.
- Generative reward models. arXiv preprint arXiv:2410.12832. Cited by: §2.
- ReaL: efficient rlhf training of large language models with parameter reallocation. In Proceedings of the Eighth Conference on Machine Learning and Systems, MLSys 2025, Santa Clara, CA, USA, May 12-15, 2025, Cited by: §3.3.1.
- INF-orm-llama3.1-70b. External Links: Link Cited by: §C.2, §1.
- Mistral small 3. External Links: Link Cited by: §C.2.
- S1: simple test-time scaling. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, EMNLP 2025, Suzhou, China, November 4-9, 2025, C. Christodoulopoulos, T. Chakraborty, C. Rose, and V. Peng (Eds.), pp. 20275–20321. External Links: Link, Document Cited by: §2.
- S1: simple test-time scaling. CoRR abs/2501.19393. External Links: Link, Document, 2501.19393 Cited by: §1.
- OpenAI achieved gold medal-level performance on the 2025 international mathematical olympiad. External Links: Link Cited by: §1.
- Agentic reward modeling: integrating human preferences with verifiable correctness signals for reliable reward systems. arXiv preprint arXiv:2502.19328. Cited by: §2.
- Qwen2.5 technical report. External Links: 2412.15115, Link Cited by: §C.2.
- Deepseekmath-v2: towards self-verifiable mathematical reasoning. arXiv preprint arXiv:2511.22570. Cited by: §1.
- Secrets of rlhf in large language models part ii: reward modeling. arXiv preprint arXiv:2401.06080. Cited by: §1, §2.
- Math-shepherd: verify and reinforce llms step-by-step without human annotations. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), ACL 2024, Bangkok, Thailand, August 11-16, 2024, L. Ku, A. Martins, and V. Srikumar (Eds.), pp. 9426–9439. External Links: Link, Document Cited by: §C.2.
- Enhancing LLM reasoning via critique models with test-time and training-time supervision. CoRR abs/2411.16579. External Links: Link, Document, 2411.16579 Cited by: §2.
- Enhancing LLM reasoning via critique models with test-time and training-time supervision. CoRR abs/2411.16579. External Links: Link, Document, 2411.16579 Cited by: §3.2.
- Incentivizing agentic reasoning in llm judges via tool-integrated reinforcement learning. arXiv preprint arXiv:2510.23038. Cited by: §2.
- Qwen3 technical report. CoRR abs/2505.09388. External Links: Link, Document, 2505.09388 Cited by: §4.1.
- Qwen3 technical report. External Links: 2505.09388, Link Cited by: §C.2.
- Regularizing hidden states enables learning generalizable reward model for llms. arXiv preprint arXiv:2406.10216. Cited by: §C.2.
- HotpotQA: a dataset for diverse, explainable multi-hop question answering. In Proceedings of the 2018 conference on empirical methods in natural language processing, pp. 2369–2380. Cited by: §4.3.3.
- [53] React: synergizing reasoning and acting in language models. In The eleventh international conference on learning representations, Cited by: 2nd item.
- DAPO: an open-source LLM reinforcement learning system at scale. CoRR abs/2503.14476. External Links: Link, Document, 2503.14476 Cited by: §4.
- Free process rewards without process labels. In Forty-second International Conference on Machine Learning, ICML 2025, Vancouver, BC, Canada, July 13-19, 2025, External Links: Link Cited by: §C.2.
- Two minds better than one: collaborative reward modeling for LLM alignment. CoRR abs/2505.10597. External Links: Link, Document, 2505.10597 Cited by: §1.
- Generative verifiers: reward modeling as next-token prediction. arXiv preprint arXiv:2408.15240. Cited by: §2.
- Generative verifiers: reward modeling as next-token prediction. In The Thirteenth International Conference on Learning Representations, ICLR 2025, Singapore, April 24-28, 2025, External Links: Link Cited by: §1, §3.2.
- The lessons of developing process reward models in mathematical reasoning. In Findings of the Association for Computational Linguistics, ACL 2025, Vienna, Austria, July 27 - August 1, 2025, W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar (Eds.), pp. 10495–10516. External Links: Link Cited by: §C.2.
- The lessons of developing process reward models in mathematical reasoning. arXiv preprint arXiv:2501.07301. Cited by: §1, §2.
- A comprehensive survey of reward models: taxonomy, applications, challenges, and future. arXiv preprint arXiv:2504.12328. Cited by: §1, §2.
- Starling-7b: improving llm helpfulness & harmlessness with rlaif. External Links: Cited by: §C.2.

Appendix A Use Of AI Assistants

LLMs are utilized to polish the article to improve the reading experience.

Appendix B Details of Evaluation

B.1 Text Reasoning Prompt

For reference, we include two commonly used prompting strategies as baselines. The Best-of-N verifier evaluates each candidate solution independently in a single turn and outputs a boolean correctness judgment. The Refine-style verifier re-evaluates an initial judgment by providing feedback conditioned on the original problem and solution.

B.1.1 Best-of-N

System

User

B.1.2 Refine

System

User

B.2 Agentic Verifier Prompt

For reference, we report the prompt templates used in our proposed multi-stage verification framework. The framework decomposes verification into three stages, namely Plan, Validation, and Verdict. We consider two planning variants: a forward verifier, which plans verification steps by reasoning from the original problem, and a backward verifier, which plans by reasoning backward from the final conclusion. Both variants share the same step-wise Validation and Verdict prompts. Intermediate user prompts that advance the verifier between stages are automatically inserted by the system during execution.

B.2.1 System Prompt

Forward

Backward

B.2.2 Stage A: Planning Prompts

Forward

Backward

B.2.3 Stage B: Validation Prompt

B.2.4 Stage C: Verdict Prompt

Appendix C Experimental Details

C.1 Evaluation Protocol Details

To ensure strict comparability across settings, all candidate solutions in both BoN and sequential refinement are generated by the same fixed actor, Qwen2.5-7B-Instruct, using identical sampling hyperparameters (temperature \(=1.0\), top-\(k=50\), and maximum completion length \(=4096\)). For each problem, we sample 128 rollouts once and reuse this shared candidate pool across all verifier variants. In BoN, every verifier evaluates exactly the same 128 rollouts. In sequential refinement, the initial solution is sampled from this same pool and kept fixed across all refinement variants.

C.2 Baselines.

We compare against three families of baselines that are commonly used in solution verification and preference modeling: (i) text-reasoning judges that directly generate a judgment from raw text, (ii) outcome reward models (ORMs) that score entire solutions, and (iii) process reward models (PRMs) that provide step-level supervision.

Text-Reasoning LLMs.

These baselines use an instruction-tuned model as a text-only judge to produce a free-form verification and/or a final correctness decision without any explicit training. We instantiate this family with the following models: Qwen2.5-7B-Instruct Qwen et al. (2025), Llama-3.1-8B-Instruct Grattafiori et al. (2024), Qwen3-4B Yang et al. (2025b), DeepSeek-R1-Distill-Qwen-14B DeepSeek-AI et al. (2025) and Mistral-Small-24B-Instruct Mistral AI (2025).

Outcome Reward Models (ORM).

ORMs assign a scalar score to a complete solution (or a response) to reflect its overall quality/correctness under preference supervision. We evaluate the following baselines: GRM-Gemma-2B Yang et al. (2024), Skywork-V2-Llama-8B Liu et al. (2025a), InternLM2-20B-RM Cai et al. (2024), INF-ORM-Llama3.1-70B Minghao Yang (2024) and Starling-RM-34B Zhu et al. (2023).

Process Reward Models (PRM).

PRMs provide step-level feedback along a reasoning trajectory, enabling process supervision beyond outcome-only scoring. We include state-of-the-art PRMs: Qwen2.5-Math-PRM-7B Zhang et al. (2025c), Math-Shepherd-Mistral-7B-PRM Wang et al. (2024b), EurusPRM Yuan et al. (2025) and Skywork-PRM He et al. (2024).

C.3 Aggregation for Forward & Backward Agents

This section clarifies how verification results of forward and backward agents are aggregated in different experimental settings.

BoN.

We average the confidence score from the forward and backward traces to obtain the aggregated score. Candidate solutions are then ranked according to the aggregated score, and the highest-scoring solution is selected. This score-based aggregation is sufficient for selection and introduces no additional modeling complexity.

Verifier Revision.

In the multi-round verifier-revision, the forward and backward verification traces each produce a correctness judgment together with natural-language feedback. We adopt a conservative aggregation rule: a solution is considered correct only if both verification traces judge it as correct. If either verification trace identifies an error, the solution is regarded as incorrect and refinement is triggered. In this case, we invoke the verifier once more to generate targeted modification suggestions. The resulting feedback is then used as the supervisory signal for actor LLM.

C.4 Experiment Setup

This section summarizes the experimental training setup used in our study, including data construction, supervised fine-tuning, and reinforcement learning.

Data Construction.

We construct our training data through a two-stage synthesis and filtering pipeline. Qwen2.5-7B-Instruct is first used as a generator to sample question–answer pairs from diverse mathematical benchmarks. We then employ Qwen3-4B as a vanilla verifier and perform a Best-of-8 verification for each sample, using the number of correct candidates as a coarse difficulty signal. Based on this signal, the data are grouped by difficulty and used to support subsequent SFT and RL training.

Supervised Fine-Tuning.

All models are fine-tuned using a learning rate of \(5\times 10^{-6}\) with a batch size of 128 for a single epoch. The maximum sequence length is set to 21,600 tokens. During training, user inputs and tool outputs are masked and excluded from loss computation. SFT is conducted on 16 NVIDIA A100 GPUs (80GB) with bfloat16 precision enabled.

Reinforcement Learning.

For reinforcement learning, we adopt Group Relative Policy Optimization (GRPO). The actor model is trained with a learning rate of \(1\times 10^{-6}\), a per-device batch size of 1, and gradient accumulation over 64 steps. For each query, 8 candidate responses are sampled. Each rollout uses a maximum completion length of 4,096 tokens per turn, with a sampling temperature of 1.0, and the total rollout length is capped at 21,600 tokens. The same masking strategy as in SFT is applied, excluding user inputs and tool outputs from loss computation. The number of tool invocations is limited to at most three per rollout. Reinforcement learning is conducted on 32 NVIDIA A100 GPUs (80GB) with bfloat16 precision enabled.

Scaling Inference-time Compute for Verifier.

For the same question \(x\) and candidate answer \(y\), the verifier samples \(k\) verification trajectories and aggregating their scores, as

C.5 Additional Ablation on Tool Usage

We provide additional analysis of tool usage in Agentic Verifier. Table 6 and Table 7 compares the Base model, Agentic Verifier without tools, and Agentic Verifier with Python tools. The results show that the without-tool variant already substantially improves over the Base model, indicating that the gains do not come solely from Python execution, but also from the structured verification process itself. Adding the Python tool improves performance on both MATH500 and Gaokao2023, showing that external grounding provides additional benefits on top of the verifier logic.

Table 8 further summarizes tool execution behavior during inference. We cap tool usage at 3 Python calls per sample. A successful tool call is defined as one that finishes normally and returns an executable result, i.e., without Python/runtime errors, timeout, or being blocked by the call budget. Overall, tool usage remains moderate and stable. Tool usage is slightly more frequent for correct verdicts , while the execution outcome breakdown remains broadly similar across the two groups. This suggests that correct verification tends to benefit from somewhat more tool grounding.

C.6 Experimental Details for Generalization Beyond Math

This section summarizes the experimental setup for the generalization analysis beyond mathematical reasoning.

Benchmarks.

We use two complementary benchmarks: LiveCodeBench for code generation and HotpotQA for multi-hop question answering.

Tool Interfaces.

For LiveCodeBench, verification is grounded by Python execution. For HotpotQA, verification is grounded by web-search-based retrieval.

Actor and Rollouts.

We use Qwen3-8B as the actor to sample rollouts for both benchmarks. For HotpotQA, 150 randomly selected queries are used.

Evaluation Protocol.

Different from the main TTS experiments, this setting isolates verifier capability rather than evaluating the full test-time scaling pipeline. We report evaluation accuracy on sampled rollouts, i.e., whether the verifier correctly judges a sampled rollout. At inference time, the verifier does not observe the ground-truth answer and only inspects the sampled rollout to produce a verdict.

C.7 Data Contamination Check

We additionally examine whether the training sources overlap with the evaluation benchmarks. Based on the documented provenance of the training datasets, we do not find evidence that the evaluation benchmarks are included in training. Specifically, all three data sources trace their competition data only up to AIME 2023, thus excluding AIME 2024. GSM8K and Gaokao2023 are not included in any declared source dataset. While MATH appears in Light-R1 (a component of AReaL-boba-106k), it explicitly removes MATH500 from training. Therefore, we do not find direct overlap between the reported evaluation benchmarks and the training data used in this work.

Appendix D Case Study

This section presents representative case studies to qualitatively analyze the behavior of different verification methods.

D.1 Generative Verifier

Note that the verifier’s original reasoning is lengthy and difficult to follow. For clarity, we provide a concise summary of the core reasoning ideas, while retaining the key computational steps used by the verifier.

D.2 Forward Verifier

The forward verifier performs multi-turn verification by sequentially inspecting the candidate solution and identifying potential issues at each step. Below we present the intermediate outputs produced during this process. Note that the original thinking traces are often lengthy. For clarity, we summarize the core reasoning ideas while explicitly retaining the key computations whenever they are involved.
