---
title: "Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets"
type: "raw-source"
url: "https://arxiv.org/html/2604.02460v1"
author: "Dat Tran Affiliation Stanford University Douwe Kiela Affiliation dattran, Dkiela Edu"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-11-29T02:00:52Z"
created: "2026-11-29T02:00:52Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** Dat Tran Affiliation Stanford University Douwe Kiela Affiliation dattran, Dkiela Edu  
> **Title:** Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2604.02460v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Source note]]
Themes: [[Agent economics]]
Why it was archived: How do practitioners measure the single-agent baseline capability-saturation threshold in practice, and when should a team add coordination?

## Archived text

Single-Agent LLMs Outperform Multi-Agent Systems on

Multi-Hop Reasoning Under Equal Thinking Token Budgets

Abstract

Recent work reports strong performance from multi-agent LLM systems (MAS), but these gains are often confounded by increased test-time computation. When computation is normalized, single-agent systems (SAS) can match or outperform MAS, yet the theoretical basis and evaluation methodology behind this comparison remain unclear. We present an information-theoretic argument, grounded in the Data Processing Inequality, suggesting that under a fixed reasoning-token budget and with perfect context utilization, single-agent systems are more information-efficient. This perspective further predicts that multi-agent systems become competitive when a single agent’s effective context utilization is degraded, or when more compute is expended. We test these predictions in a controlled empirical study across three model families (Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5), comparing SAS with multiple MAS architectures under matched budgets. We find that SAS consistently match or outperform MAS on multi-hop reasoning tasks when reasoning tokens are held constant. Beyond aggregate performance, we conduct a detailed diagnostic analysis of system behavior and evaluation methodology. We identify significant artifacts in API-based budget control (particularly in Gemini 2.5) and in standard benchmarks, both of which can inflate apparent gains from MAS. Overall, our results suggest that, for multi-hop reasoning tasks, many reported advantages of multi-agent systems are better explained by unaccounted computation and context effects rather than inherent architectural benefits, and highlight the importance of understanding and explicitly controlling the trade-offs between compute, context, and coordination in agentic systems.

1 Introduction

Multi-agent LLM architectures (MAS), including planners, role-playing systems, debate frameworks, and tool-specialized swarms, have demonstrated strong empirical performance across a range of tasks. At a high level, these approaches decompose reasoning across multiple agents that operate over partial contexts and communicate via generated text. In contrast, single-agent systems (SAS) perform reasoning within a single, unified context, relying on internal token-level computation rather than explicit inter-agent communication.

However, comparisons between MAS and SAS are often confounded by differences in test-time computation. MAS typically consume more tokens through longer reasoning traces or multiple agent interactions, making it unclear whether their gains arise from architectural advantages or simply from increased compute. Recent budget-aware studies suggest that, when computation is normalized, many such strategies underperform strong single-agent baselines (Wang et al., 2024; Han et al., 2025).

In this work, we revisit this question under an explicit focus on thinking token budgets, which we define as the total number of tokens used for intermediate reasoning, excluding prompts and final answers. We focus on multi-hop reasoning tasks and ask three central questions: why might SAS outperform MAS under fixed budgets, when do MAS become competitive, and how should such comparisons be conducted reliably?

We first provide an information-theoretic perspective, based on the Data Processing Inequality, suggesting that under fixed token budgets, multi-agent decompositions introduce additional communication bottlenecks that can lead to information loss. This perspective also clarifies when MAS can be advantageous: specifically, when a single agent’s effective context utilization is degraded (e.g., due to long or noisy contexts), or when MAS benefit from additional unaccounted computation through extended interactions.

We then test these predictions in a controlled empirical study across three model families (Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5), comparing SAS and multiple MAS architectures under matched reasoning-token budgets. We find that SAS consistently match or outperform MAS on multi-hop reasoning tasks under these constraints.

Beyond aggregate performance, we perform a detailed diagnostic analysis of evaluation methodology and model behavior. We identify (i) artifacts in API-based budget control that distort effective computation, (ii) benchmark vulnerabilities exposed through paraphrasing, and (iii) systematic differences in failure modes across architectures.

We summarize our contributions as follows:

- • 

An information-theoretic perspective on SAS vs. MAS under fixed budgets, explaining how multi-agent decompositions introduce additional communication bottlenecks (§3).

- • 

A controlled empirical comparison across multiple model families, showing that SAS consistently match or outperform MAS under matched reasoning-token budgets on multi-hop reasoning tasks (§5).

- •

2 Related Work

Budget-Controlled Evaluation:

Recent work has emphasized that comparisons between reasoning strategies are often confounded by unequal test-time computation. Reasoning in Token Economies and follow-up work show that many elaborate prompting or search strategies fail to outperform simpler baselines once token or compute budgets are matched (Wang et al., 2024; Han et al., 2025; Li et al., 2025b; Wen et al., 2025). Our work is aligned with this line, but differs in two ways: we treat only thinking tokens as the controlled resource, and we study the comparison between single-agent and multi-agent architectures rather than budget allocation within one architecture.

When and why MAS helps:

Concurrent works sharpen the picture that MAS gains are dependent on regime and implementation. Anthropic (2025) argues that much of the apparent advantage of MAS comes from increased compute. On the other hand, Kim et al. (2025) shows that once computation is normalized, agentic benefits tend to concentrate in weaker model or harder-regime settings and diminish (or even reverse) as base model capability increases, highlighting coordination overhead as a first-order constraint. Additionally, Cemri et al. (2025) introduce multi-agent tracing and a failure taxonomy that explains how orchestration can induce drift, information loss, or misleading improvements from evaluation artifacts. These failure modes align with our observed over-exploration, aggregation/extraction errors, and opaque API accounting. Finally, Ke et al. (2026) study learned orchestration via holistic configuration selection and propose controlled benchmarking axes for MAS, emphasizing that improvements depend on task structure and verification protocols rather than MAS being universally superior. Taken together, these results motivate the core design of our study: (i) strictly control the primary confound (thinking token budget), (ii) diagnose how coordination and communication affect accuracy, and (iii) characterize concrete regimes (e.g., degraded context) where MAS or hybrid designs can become competitive.

SAS vs. MAS:

Empirical evidence increasingly suggests that as frontier models improve, the benefits of orchestration diminish and SAS can match or surpass MAS (Gao et al., 2025). In education analytics, SAS with few-shot prompting outperformed MAS for reflection assessment (Li et al., 2025a). Benchmarks for collaborative agents (e.g., MedAgentBoard) further reveal that MAS advantages are task-specific and not universal (Zhu et al., 2025). Our findings complement these studies under stricter compute controls.

Multi-agent collaboration mechanisms:

Prior work has proposed many ways to structure collaboration between LLMs, including debate, role specialization, ensemble/self-consistency, and reflection (Du et al., 2024; Zhang et al., 2023; Li et al., 2024; Shinn et al., 2023). Rather than treating MAS as a single design, we evaluate several representative mechanisms under a common matched-budget framework. This allows us to separate gains due to architectural structure from gains due to simply spending more computation.

Context length, degradation, and long-context utilization:

Independent of architecture, modern LLMs do not use long context perfectly: attention dilution, noise sensitivity, context confusion, and positional bias can all degrade reasoning even when relevant information is present. Recent work has formalized these effects from several angles, including context degradation and long-context stress testing (Du et al., 2025; Li et al., 2025c; Lu et al., 2024), failures that are sensitive to their position such as the lost in the middle effect (Liu et al., 2024), and broader reliability decay as input length grows (Hong et al., 2025). We connect this literature to the SAS-versus-MAS question by explicitly modeling degraded effective context and by testing when structured multi-agent pipelines become competitive as single-agent context use deteriorates.

3 Theoretical justification

This section aims to formalize the comparison between single-agent and multi-agent systems under a thinking-token budget, and explain both why single agents often perform at least as well and when multi-agent designs can help.

Let \(Y\) denote the correct answer, \(C\) the full context available to a single-agent LLM (including prior reasoning and intermediate states), and \(M=g(C)\) the messages or summaries passed between agents in a multi-agent system.

Since \(M\) is a (possibly stochastic) function of \(C\), we have the Markov chain

By the Data Processing Inequality (DPI) (Cover and Thomas, 2006),

and equivalently,

Thus, conditioning on \(M\) leaves more residual uncertainty about \(Y\) than conditioning on \(C\); the multi-agent architecture cannot increase mutual information with the true answer.

By Fano’s Inequality (Fano, 1952), for any predictor based on observations \(X\),

where \(P_{e}(X)\) is the minimal achievable error probability. Combining with DPI gives

Hence, the single-agent system (with full access to \(C\)) is information-theoretically guaranteed to perform at least as well as the multi-agent system operating on \(M=g(C)\), with strict inequality whenever \(g\) discards information (i.e., \(I(Y;M)&lt;I(Y;C)\)).

3.1 Context degradation

In practice, however, modern LLMs may not utilize all of \(C\) equally well. To model this, let \(\tilde{C}_{\alpha}=T_{\alpha}(C)\) denote the effective context available to the single-agent predictor under degradation level \(\alpha\geq 0\), where \(T_{\alpha}\) may represent deletion, masking, substitution noise, distractor injection, or more generally any transformation that makes relevant information harder to recover. We assume \(T_{0}\) is the identity map and that degradation is monotone in the sense that for \(0\leq\alpha_{1}\leq\alpha_{2}\), there exists a stochastic map \(S_{\alpha_{1}\to\alpha_{2}}\) such that

Then we obtain the Markov chain

and therefore, by the Data Processing Inequality,

Equivalently, residual uncertainty is non-decreasing with degradation:

Applying Fano’s inequality again yields a monotone lower bound on the achievable error of the degraded single-agent predictor:

Suppose a multi-agent architecture constructs a collection of intermediate messages

where \(g_{\alpha}\) may correspond to a structured transformation of the original context. The original DPI comparison only guarantees \(I(Y;C)\geq I(Y;M_{\alpha})\), not \(I(Y;\tilde{C}_{\alpha})\geq I(Y;M_{\alpha})\). In other words, once effective single-agent context utilization deteriorates sufficiently, a well-designed MAS may recover task-relevant information more reliably than a degraded single pass, even though it still cannot exceed the ideal information available in \(C\).

This yields a concrete prediction for our experiments. Under low degradation, SAS should dominate because it retains access to the richest available representation of the task. As degradation increases, the SAS advantage should shrink, since the practical single-agent predictor now operates on an increasingly lossy effective context. In sufficiently degraded regimes, MAS and SAS may become comparable, and carefully structured MAS pipelines may occasionally surpass SAS by imposing useful factorization, filtering, or verification structure on the reasoning process.

4 Approach

4.1 Tasks and Datasets

We evaluate on FRAMES (Krishna et al., 2025) and MuSiQue (Trivedi et al., 2022), both are multi-hop world knowledge questions with concise ground truth answers. For MuSiQue we filter to only 4-hop questions, which are complex enough to challenge both SAS and MAS. We report accuracy via an LLM-as-judge rubric checking whether the ground truth appears or is semantically present in the model answer (see §4.4).

4.2 Single-agent architecture

Our SAS pipeline is a single, direct pass. For a given question, the model receives a system prompt instructing it to “think step by step, then answer”. It is allocated the entire global thinking budget \(B\) for a single call. The final answer is then extracted by taking the text that follows the  tag or Gemini API call.

SAS with Longer Thinking Variant (SAS-L).

In §G we show that, for Gemini-2.5 (Flash/Pro), the visible thought text produced by SAS tends to plateau well below the requested budget, while MAS surfaces more visible thought content under the same requested budget \(B\), due to multiple calls. To make SAS produce more thinking output, we introduce a SAS variant that gently encourages more internal reasoning before answering, without changing budget \(B\) or any other compute knobs.

The variant keeps the same single-call SAS pipeline and the same requested thinking budget \(B\) but augments the user message with a short, structured pre-answer analysis scaffold. Concretely, we add an extra instruction that asks the model to (i) identify ambiguities, (ii) propose interpretations, (iii) evaluate and select one, and only then (iv) answer.

4.3 Multi-agent Architectures

Our study includes one primary multi-agent baseline, Sequential, together with four additional multi-agent variants: Subtask-parallel, Parallel-roles, Debate, and Ensemble. All architectures operate under the same global thinking-token budget \(B\), with planner and aggregator components kept near budget-neutral whenever possible.

Our full multi-agent family is as follows:

- 1. 

Sequential: A planner decomposes the question into ordered steps, the budget is split across sequential workers, and an aggregator synthesizes the intermediate outputs.

- 2. 

Subtask-parallel: A planner proposes a small set of approximately independent subtasks, workers solve them in parallel under equal budget splits, and an aggregator combines their outputs.

- 3. 

Parallel-roles: The full question is sent to role-specialized workers, Solver, Fact Extractor, Skeptic, and Second Solver. The Solver and Second Solver independently attempt to answer the question directly; the Fact Extractor identifies the key entities, constraints, and intermediate facts; and the Skeptic highlights possible pitfalls or alternative interpretations. The total budget \(B\) is divided evenly across these roles. At the end, an aggregator synthesizes their outputs.

- 4. 

Debate: Two debaters first answer independently, then critique one another. The total budget \(B\) is divided evenly across these roles. Finally, an aggregator returns the final answer from the candidate answers and critiques.

- 5. 

Ensemble: Multiple workers answer independently under equal budget splits with higher sampling temperature, and a judge selects the best candidate answer.

We obtain results for all of these multi-agent architectures and use Sequential as the main comparison against SAS for deeper analysis, as it is the cleanest multi-agent analogue of single-agent reasoning. Both SAS and Sequential attempt to solve the entire question through a serial reasoning process over one evolving trajectory. The key difference is that SAS keeps intermediate reasoning latent within a single chain, while Sequential externalizes intermediate states as explicit messages passed between steps. This makes Sequential the most appropriate architecture for the paper’s core SAS-versus-MAS comparison: it isolates the cost and benefit of message-passing without simultaneously adding large amounts of diversity, specialization, or adversarial interaction. See Figure 1.

4.4 Evaluation Metric

We follow the standard LLM-as-a-judge paradigm, in which a separate evaluation model scores candidate answers according to a fixed natural-language rubric. Concretely, for each example we provide the judge with the question, the model’s prediction, and the ground-truth answer, together with a short decision rubric that specifies what counts as a correct answer (semantic equivalence, allowance for paraphrases, handling of minor formatting differences, etc.). The judge’s rubric and prompt are used for all datasets and for both SAS and MAS configurations, so any differences in accuracy arise from the systems being evaluated, not from the judge.11 1 Our design is inspired by the rubric-based evaluation setup in Krishna et al. (2025), adapted to our open-ended answers.

5 Results

Table 1 summarizes our core comparison between SAS and multiple multi-agent architectures under matched thinking-token budgets across all models and datasets. We report FRAMES and MuSiQue 4-hop for Qwen3-30B-A3B and DeepSeek-R1-Distill-Llama-70B, Gemini-2.5-Flash and Gemini-2.5-Pro.

5.1 SAS vs. Multi-Agent Results Across Models and Datasets

Our main finding is that, under matched thinking token budgets (except for very small budgets, which essentially do not produce any reasoning), SAS is the strongest default architecture for multi-hop reasoning. Across model families and datasets, SAS is the best-performing system or statistically indistinguishable from the best for all budgets except the lowest one (100 tokens), in which case the model does not produce a useful reasoning trace at all (for either approach). SAS also consumes much less thinking token than any MAS variants while achieving the same or better results (refer to Appendix F for full results with thinking token spent).

SAS-L improves accuracy mostly for Gemini models.

On Gemini-2.5-Flash, SAS-L is the strongest single-agent configuration in every MuSiQue panel, and its block averages remain above standard SAS throughout. On Gemini-2.5-Pro MuSiQue, SAS-L is also generally stronger than standard SAS, especially in higher thinking token budgets. By contrast, SAS-L is not a universal gain in the open-source setting. For Qwen3-30B-A3B, SAS-L is sometimes competitive in the low-budget panel, but standard SAS is usually stronger in the middle and high-budget ranges. In conclusion, SAS-L is mainly a Gemini effect: it helps when the Gemini models’ thinking channel appears underutilized, but it does not produce the same consistent benefit for the open-source runs.

Debate is the most consistently strong MAS variant. It repeatedly appears in the highest-confidence range, and on Gemini-2.5-Pro MuSiQue it is often the strongest overall MAS architecture. Parallel-roles is frequently the next strongest and is especially competitive on FRAMES and on Gemini-Pro settings. Ensemble is more dependent on thinking token budgets. It is usually weaker than Debate and often weaker than Parallel-roles on MuSiQue, especially at low and medium budgets. However, on Gemini-2.5-Pro FRAMES at high budgets, Ensemble becomes strong and even attains the best accuracies in the 5000 and 10000 thinking token budgets.

Performance improves as the thinking token budget increases and then flattens out. For many models/architectures, the 1000/2000 thinking token average is already close to the 5000/10000 thinking token average, even when the accuracies continue to fluctuate slightly. Although the trend is not perfectly monotonic, the results suggest diminishing returns from simply increasing the thinking budget beyond a certain point. At higher thinking token budgets, the models begin to saturate, and in some cases may over-explore or overthink rather than convert extra budget into better final answers.

Other observations include that Gemini-2.5-Pro is the strongest overall and MuSiQue is clearly the harder benchmark. DeepSeek-R1-Distill-Llama-70B is the stronger of the two open-source families. For MuSiQue, the confidence intervals also tend to be wider or more overlapping than FRAMES, reflecting greater instability and a harder reasoning problem.

5.2 Comparing Gemini model versions

To test whether the main result depends on a particular API release, we sweep several Gemini model versions on MuSiQue using unlimited thinking tokens. Figure 2 shows two stable patterns. First, starting from Gemini-2.5-Flash, performance increases monotonically with model capability for both SAS and Sequential MAS. This also indicates that the evaluation is aligned with model quality as opposed to e.g. noise. Second, SAS remains competitive with, and usually slightly stronger than, Sequential throughout the sweep.

Thus, even when we remove the explicit token cap and move across multiple Gemini generations, the same qualitative pattern persists: stronger models improve both architectures, but they do not create a regime in which Sequential becomes systematically superior. These results strengthen the interpretation of Table 1. The SAS \(\geq\) Sequential pattern is not an artifact of one specific Gemini checkpoint or release window. Instead, it appears to be a stable property of the comparison itself, with both architectures benefiting from stronger base models but SAS remaining at least as competitive as the best multi-agent analogue.

5.3 Context degradation experiments

Our theoretical analysis in Section 3 predicts that multi-agent designs can become more competitive when the single agent’s effective access to the full context is degraded. To probe this mechanism empirically, we explicitly control for context degradation for Qwen3-30B-A3B on MuSiQue with a fixed 1000-token budget. For each degradation level we evaluate SAS and Sequential MAS, holding all other settings fixed. Figure 3 visualizes the full pattern across all four degradation families.

We experiment with four alternative degradation approaches: randomly delete a fraction \(\alpha\) of tokens from the context before inference (deletion); randomly replace a fraction \(\alpha\) of tokens with a mask symbol (masking); randomly replace a fraction \(\alpha\) of tokens with random vocabulary tokens (substitution); and append \(k\) random distractor sentences that are topically similar but irrelevant to the question (distractor).

The strongest evidence comes from degradations that corrupt information rather than merely remove it. Under masking, SAS leads at mild degradation (\(\alpha=0.3\)) and the systems are roughly tied at moderate degradation, but Sequential becomes better at heavy degradation (\(\alpha=0.7\)). Under substitution, which both removes signal and injects misleading content, the crossover is even clearer: SAS is ahead at \(\alpha=0.3\), the two systems move closer at \(\alpha=0.5\), and Sequential is clearly better at \(\alpha=0.7\). These are precisely the settings in which a structured multi-step pipeline is more robust to degradation through filtering, decomposing, or stabilizing reasoning that would otherwise be derailed by corrupted context.

Deletion produces a weaker version of the same trend. SAS remains stronger at mild degradation, the systems overlap at moderate degradation, and SAS regains a small edge at the heaviest deletion level. Adding distractor sentences is milder still: both systems degrade, but SAS remains ahead throughout, albeit by a smaller margin than in the clean setting. Taken together, these results suggest that MAS is most helpful not simply when context is longer, but when it becomes harder for a single reasoning trajectory to distinguish relevant from misleading information.

This degradation study complements the main results in an important way. Our claim is not that SAS always dominates in every regime. Rather, it is that under matched budgets and proper context utilization, SAS is usually the strongest default. The degradation experiments identify the boundary of that claim: when effective single-agent context utilization deteriorates enough, structured multi-agent reasoning becomes competitive and can occasionally be better.

5.4 Additional experiments

6 Conclusion

We presented a budget-controlled comparison of single-agent (SAS) and multi-agent (MAS) LLM systems, focusing on fixed thinking token budgets. Our results across two datasets (FRAMES, MuSiQue), three model families (Qwen3, DeepSeek, Gemini), and five different MAS architectures (Sequential, Debate, Ensemble, Parallel-roles, Subtask-parallel) consistently show that SAS matches or outperforms MAS when computation is normalized, unless context utilization is degraded to a certain point.

Overall, our results suggest that many reported MAS gains are better explained by compute and context effects than by inherent architectural superiority, and that future work should focus on the specific regimes where multi-agent structure provides real benefit.

References

- How we built our multi-agent research system. Note: https://www.anthropic.com/engineering/multi-agent-research-system Cited by: §2.
- Why do multi-agent llm systems fail?. arXiv preprint arXiv:2503.13657. Cited by: §2.
- Elements of information theory. 2nd edition, Wiley-Interscience. Cited by: §3.
- Improving factuality and reasoning in language models through multiagent debate. In Forty-first international conference on machine learning, Cited by: §2.
- Context length alone hurts llm performance despite perfect retrieval. arXiv preprint arXiv:2510.05381. Cited by: §2.
- Class notes for transmission of information. MIT Research Laboratory of Electronics. Note: Technical Report 65 Cited by: §3.
- Single-agent or multi-agent systems? why not both?. arXiv preprint arXiv:2505.18286. Cited by: §2.
- Token-budget-aware llm reasoning. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 24842–24855. Cited by: §1, §2.
- Context rot: how increasing input tokens impacts llm performance. Technical report Chroma. External Links: Link Cited by: §2.
- Mas-orchestra: understanding and improving multi-agent reasoning through holistic orchestration and controlled benchmarks. arXiv preprint arXiv:2601.14652. Cited by: §2.
- Towards a science of scaling agent systems. arXiv preprint arXiv:2512.08296. Cited by: §2.
- Fact, fetch, and reason: a unified evaluation of retrieval-augmented generation. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 4745–4759. Cited by: §4.1, footnote 1.
- Single-agent vs. multi-agent llm strategies for automated student reflection assessment. In Pacific-Asia Conference on Knowledge Discovery and Data Mining, pp. 300–311. Cited by: §2.
- More agents is all you need. arXiv preprint arXiv:2402.05120. Cited by: §2.
- Selfbudgeter: adaptive token allocation for efficient llm reasoning. arXiv preprint arXiv:2505.11274. Cited by: §2.
- FocusLLM: precise understanding of long context by dynamic condensing. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 31087–31101. Cited by: §2.
- Lost in the middle: how language models use long contexts. Transactions of the association for computational linguistics 12, pp. 157–173. Cited by: §2.
- A controlled study on long context extension and generalization in llms. arXiv preprint arXiv:2409.12181. Cited by: §2.
- Reflexion: language agents with verbal reinforcement learning. Advances in neural information processing systems 36, pp. 8634–8652. Cited by: §2.
- MuSiQue: multihop questions via single-hop question composition. Transactions of the Association for Computational Linguistics 10, pp. 539–554. Cited by: §4.1.
- Reasoning in token economies: budget-aware evaluation of llm reasoning strategies. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pp. 19916–19939. Cited by: §1, §2.
- Budgetthinker: empowering budget-aware llm reasoning with control tokens. arXiv preprint arXiv:2508.17196. Cited by: §2.
- Exploring collaboration mechanisms for llm agents: a social psychology view. arXiv preprint arXiv:2310.02124. Cited by: §2.
- Medagentboard: benchmarking multi-agent collaboration with conventional methods for diverse medical tasks. arXiv preprint arXiv:2505.12371. Cited by: §2.

Appendix A Paraphrasing Ablation Study

To investigate the impact of potential dataset contamination or question phrasing artifacts, we ran an ablation on the MuSiQue 4-hop dataset using two paraphrasing methods on the questions.

Paraphrasing Methods:

We implemented two distinct methods:

- • 

Light Paraphrase: A rule-based approach that uses regular expressions to swap common question phrases (e.g., ”When was” \(\to\) ”At what time was”, ”founded” \(\to\) ”established”) without altering the core structure.

- • 

Deep Paraphrase: An LLM-based approach using Gemini-2.5-Flash. The model was given a system prompt with hard rules to completely rephrase the question while preserving the exact meaning, answer, and multi-hop structure, aiming for low lexical overlap with the original.

We evaluated SAS and Sequential MAS configurations on these two new datasets at 1k and 2k thinking token budgets. Table 11 summarizes all the representative values.

Discussion of Paraphrase Results:

The results show two interesting trends across both models. First, the Light Paraphrase consistently decreased performance for SAS (For Gemini: .331\(\to\).326; For Qwen3: .260\(\to\).249). This was particularly notable for Sequential MAS in Qwen3, which saw a significant drop (.229\(\to\).204). This suggests that the simple regex-based changes may have obfuscated the questions or removed helpful phrasing cues that the models were relying on.

Second, the Deep Paraphrase improved performance, especially for the stronger Gemini model. For Gemini-2.5-Flash, SAS performance jumped from .331 to .358 at 1k tokens. Qwen3 also saw slight performance gains in both SAS and Sequential MAS, even though it is not significant. This divergence, where simple paraphrasing hurts and deep paraphrasing helps, strongly suggests that the original questions may suffer from memorization or overfitting from pretraining. The deep, semantically-equivalent rephrasing forces the model to perform more robust reasoning, supporting the use of this technique for creating more reliable agent benchmarks.

Appendix B Error Analysis

In order to understand our results better, we performed a fine-grained analysis of unfiltered thinking for Gemini-2.5-Flash and Qwen3-30B-A3B at 1k thinking tokens on MuSiQue 4-hop questions, partitioning examples into four mutually exclusive buckets: (MR/SW) Sequential MAS right & SAS wrong, (SR/MW) SAS right & Sequential MAS wrong, (BR) Both right, and (BW) Both wrong. We summarize corpus-level properties of the internal chains and identify error patterns that consistently predict success or failure in Table 2. We refer to the ground truth answer here as ”gold”.

MR/SW (Sequential MAS right, SAS wrong).

Sequential MAS writes longer thoughts and canvasses 2 times more entities than SAS does; the correct gold appears in Sequential MAS’s thoughts far more often, compared with SAS (41.7% vs. 12.5% for Gemini, and 56.7% vs. 18.3% for Qwen3). We also observe extraction failures on the SAS side: the gold appears in SAS’s thoughts but is dropped in the final answer in 9 out of 72 cases in Gemini case. Interpretation: SAS under-explores and sometimes fails to copy the correct span from its own chain; Sequential MAS’s breadth plus occasional backtracking rescues the final.

SR/MW (SAS right, Sequential MAS wrong).

SAS’s chains maintain a much higher lexical overlap with the question; the gold string appears in SAS’s thoughts in 42.7% vs. 18.6% for MAS for Gemini, and 63.5% vs. 28.1% for Qwen 3. Sequential MAS over-explores and drifts, including 23 cases of extraction failure for Gemini (gold surfaced in thoughts but not in the final). Interpretation: Tighter constraint anchoring in SAS is decisive. Sequential MAS’s breadth, absent pruning, degrades precision and sometimes loses a correct span at finalization.

BR (Both right).

Both systems frequently contain the gold in thoughts (SAS 61.9%, Sequential MAS 64.5%, both 50.9% for Gemini; SAS 73.7%, Sequential MAS 78.5%, both 69.9% for Qwen3). Backtracking markers occur on both sides, suggesting explicit course correction before convergence. Interpretation: Success typically follows a two-stage path: (i) surface a plausible span, (ii) perform a late constraint re-check that avoids switching away from the correct span.

BW (Both wrong).

The gold string almost never appears (single 3.36%, multi 2.66% for Gemini; single 3.33%, multi 3.58% for Qwen3). Both systems pursue disjoint candidates and fail to reconcile. Both produce long, but misguided thoughts. Interpretation: The dominant failure mode is mutual drift with insufficient late binding to the question’s constraints; neither path surfaces an extractable gold span.

Model-specific notes.

Gemini-2.5-Flash generally allocates substantially more thinking text to Sequential MAS than SAS across buckets, magnifying the breadth vs. precision pattern. Qwen3-30B-A3B shows a similar picture, with Sequential MAS exploring more entities than SAS across buckets; the relative token lengths are closer in some buckets, but the gold-in-thoughts percentage remains the main predictor of whether one can answer the question correctly or not.

Takeaway.

With this analysis, we can see that SAS succeeds by staying close to the question and reliably carrying the surfaced span into the final, while Sequential MAS succeeds when its extra breadth is paired with late constraint checking. Failures for both are dominated by: (i) never writing the correct surface form, and (ii) losing a previously correct span at finalization.

Appendix C Limitations

(i) We focus on text-only multi-hop reasoning; MAS advantages with tools/vision or safety constraints are out of scope. (ii) Gemini thinking accounting is approximate; we report both API and content-based proxies and emphasize accuracy under matched requested budgets. (iii) We only study the effect on performance across model families and datasets while increasing the thinking token cap. We do not enforce the models to actually use up all of those budgets. As a result, we restrict only upper thinking budget cap, not lower thinking budget cap.

Appendix D Architecture Prompts

This section lists all the prompts used in the paper. Each subsection corresponds to one architecture and groups its prompts by function. Except for temperature, all other hyperparameters are kept default. Temperature value used for Ensemble is 0.7, otherwise 0 for the rest.

D.1 Single-Agent System

This subsection contains the prompts used for the standard single-agent system and the longer-thinking single-agent variant.

D.1.1 SAS system prompt

D.1.2 SAS-L added user prefix

D.2 Sequential Multi-Agent System

This subsection contains the prompts used for the Sequential planner, step agents, and aggregator.

D.2.1 Planner system prompt

D.2.2 Per-step agent system prompt

D.2.3 Per-step agent user template

D.2.4 Aggregator system prompt

D.2.5 Aggregator user template

D.3 Subtask-Parallel Multi-Agent System

This subsection contains the prompts used for subtask decomposition, parallel workers, and aggregator.

D.3.1 Planner system prompt

D.3.2 Worker system prompt

D.3.3 Worker user template

D.3.4 Aggregator system prompt

D.3.5 Aggregator user template

D.4 Parallel-Roles Multi-Agent System

This subsection contains the prompts used for role-specialized workers and aggregator.

D.4.1 Worker system prompt

D.4.2 Worker user template

D.4.3 Aggregator system prompt

D.4.4 Aggregator user template

D.5 Debate Multi-Agent System

This subsection contains the prompts used for the debaters, critics, and aggregator.

D.5.1 Debater system prompt

D.5.2 Critic system prompt

D.5.3 Critique user template

D.5.4 Aggregator system prompt

D.5.5 Aggregator user template

D.6 Ensemble Multi-Agent System

This subsection contains the prompts used for independent candidates and aggregator.

D.6.1 Candidate worker system prompt

D.6.2 Aggregator system prompt

D.6.3 Aggregator user template

D.7 Evaluation

This subsection contains the prompts used for evaluation. The evaluation step is ran right after the predicted output is produced, using the same model.

D.7.1 Evaluation System prompt

D.7.2 Evaluation User prompt

Appendix E Context Degradation Logic

This section documents the context degradation experiments. All four methods use the same generation workflow and differ only in how the generated thought text is corrupted before answer generation.

E.1 Common Workflow

This subsection describes the common generation logic shared by deletion, masking, substitution, and distractor insertion.

E.2 Deletion

This subsection describes the deletion corruption logic used in the deletion experiments.

E.3 Masking

This subsection describes the masking corruption logic used in the masking experiments.

E.4 Substitution

This subsection describes the substitution corruption logic used in the substitution experiments.

E.5 Distractor Insertion

This subsection describes the distractor insertion logic used in the distractor experiments.

Appendix F Full results with bootstrap confidence intervals

This section reports the full numerical results corresponding to the experiments summarized in the main paper. We include all reported accuracies together with their 95% bootstrap confidence intervals.

F.1 Open-source models

F.2 Gemini 2.5 main results

F.3 Paraphrase results

This subsection reports the paraphrase results with confidence intervals for the original, light paraphrased, and deep paraphrased settings (Table 11).

F.4 Multiple Gemini model version results

This subsection reports the unlimited thinking results for multiple different Gemini model versions with confidence intervals (Table 12).

F.5 Context degradation results

This subsection reports the full context degradation results for all four perturbation families together with their 95% bootstrap confidence intervals (Table 13).

Appendix G Diagnostic: On Gemini Thought Token Accounting

As introduced in the paper, we use the official thinkingBudget parameter for Gemini models. However, official documentation 22 2 https://ai.google.dev/gemini-api/docs/thinking defines this as a guide rather than a hard cap and discloses model-specific min/max ranges and possible over/underflow. This aligns with community reports of mismatches between requested budget and observed output 33 3 This is mentioned in https://github.com/googleapis/python-genai/issues/782.

Our own experiments confirm a significant and complex discrepancy between the API-reported thoughts_token_count and the actual token count of the visible thought content. We tracked three values for all Gemini experiments: (i) the API-reported token count, (ii) a content-based word count, and (iii) a proxy token count derived by multiplying the word count by \(10/7\) 44 4 This number is obtained from averaging the word-to-token ratio mentioned in https://ai.google.dev/gemini-api/docs/tokens.

Our analysis reveals three key findings:

- • 

API-Reported counts are highly inflated at higher thinking budget. The thoughts_token_count returned by the API is often substantially larger than the token count of the visible text at higher thinking budget. For example, using Gemini-2.5-Flash with a requested 10k budget, the SAS pipeline reported an average of 1,687 thinking tokens. However, the visible thought content only contained an average of 251 words, a proxy for 359 tokens (see Table 7). This represents a 4.7x inflation factor, suggesting the API may be counting internal reasoning steps that are never externalized in the text.

- • 

Visible thought content plateaus. We observe that for the standard SAS prompt and Sequential MAS, the actual length of the visible thought text (our proxy) hits a ceiling and stops growing, even as the requested budget increases. For Gemini-2.5-Flash SAS, the visible thought proxy plateaus at \(\approx\)350 tokens. It is 354 tokens at a 1k budget and 359 tokens at a 10k budget (see Table 7). This suggests that simply increasing the thinkingBudget parameter does not guarantee more extensive reasoning, even when the API reports so. Our SAS with longer thinking variant successfully produced more visible text (e.g., 479 tokens at 10k), confirming that prompt-level incentives are also critical.

- • 

Sequential MAS produces more visible thought text than SAS. At a matched requested budget, the Sequential MAS pipeline consistently produced more total visible thought text than the SAS pipeline. At a 1k budget on Pro, MAS produced 693 proxy tokens vs. SAS’s 390 (see Table 8). This is likely because the Sequential MAS pipeline executes \(k\) separate agent calls, and the final thought text is a concatenation of \(k\) distinct (and potentially truncated) thought blocks, leading to more total text output.

These accounting artifacts make a direct “apples-to-apples” compute comparison based on observed tokens (either API-reported or content-based) intractable. The API-reported count is unreliable, and the proxy visible token is non-linear with the requested budget.

Therefore, our primary analysis intentionally and necessarily compares configurations based on their matched requested budget \(B\). This is the only variable that can be directly controlled by the researcher. We argue this remains the most fair and reproducible method for evaluation, even if the underlying models utilize that budget in different and opaque ways. We strongly recommend researchers to acknowledge this discrepancy and call on API providers to clarify how thoughts_token_count is calculated.

Appendix H Gemini Results across different version:

Table 12 shows details results of Gemini model across different version
