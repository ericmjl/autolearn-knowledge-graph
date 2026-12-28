---
type: "raw-source"
title: "BayesJudge: Uncertainty-Aware Bayesian Meta-Evaluation of Human and LLM Judgments"
url: "https://arxiv.org/html/2610.11116v1"
url_aliases: []
url_sha256: "83847a409359bd61"
fetched_at: "2026-12-28T17:01:03Z"
fetch_status: "ok"
added: "2026-12-28T17:01:03Z"
---

# BayesJudge: Uncertainty-Aware Bayesian Meta-Evaluation of Human and LLM Judgments

- What this is: Web page from arxiv.org, by Jiahao Zhang Affiliation South China Normal University Email jerrycu scnu edu cn, dated 2026-01-31.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Does holding output quality fixed actually remove LLM judge bias, or does the label bias persist?
- Link: <https://arxiv.org/html/2610.11116v1>

---

BayesJudge: Uncertainty-Aware Bayesian Meta-Evaluation of Human and LLM Judgments
Abstract
AI evaluation pipelines often produce conflicting judgments rather than clean labels. In pairwise LLM evaluation, this conflict is especially visible: disagreement can arise from ambiguous items, underspecified rubrics, heterogeneous or unstable human raters, or an LLM judge whose verdict changes when the response order is swapped. We propose BayesJudge, an online Bayesian meta-evaluation layer for conflicting human-LLM judgment streams. For each comparison, BayesJudge estimates a panel-relative posterior verdict distribution over the two responses, with a tie or ambiguity state when such labels are available. At the same time, it estimates rater-specific human confusion matrices and LLM presentation-order bias. The method uses tie-open labels to keep ambiguity observable and paired order-swapped judge calls to separate response quality from presentation effects. We formulate the exact online posterior recursion and use a scalable Rao–Blackwellized assumed-density SMC approximation for streaming inference. Controlled synthetic experiments demonstrate recovery of prespecified evaluator parameters and illustrate two protocol-level identifiability mechanisms: tie-open labels expose ambiguity mass, and order-swapped paired judgments separate item preference from position bias. On real-world SummEval dataset, BayesJudge successfully detects systematic presentation-order effects in LLM judge outputs, infers distinct expert and crowdworker behavior signatures without rater metadata, and produces posterior uncertainty estimates that correlate with human disagreement. Our code is available at https://anonymous.4open.science/r/BayesJudge-0879.
1 Introduction
Modern AI systems are increasingly trained and evaluated from pairewise judgment data rather than objective labels. In production annotation and evaluation pipelines, the same item can receive conflicting labels from different raters, or even from the same rater at different times. These conflicts are often caused not only by mistakes, but also by underspecified standard operating procedures or rubrics, ambiguous items, corner cases, subjective preferences, expertise differences, fatigue, and systematic cognitive biases (Dawid and Skene, 1979; Whitehill et al., 2009; Uma et al., 2021; Abercrombie et al., 2025; Fleisig et al., 2023; Fleisig et al., 2024). Collapsing such observations to a single majority label discards operationally useful information: it hides which items require rubric clarification, which evaluators are unreliable or biased, and which decisions should be routed to additional review.
To address the prohibitive cost of human annotation, LLM-as-a-judge has emerged as a scalable surrogate for pairwise comparison at scale (Zheng et al., 2023; Chiang et al., 2024; Lambert et al., 2025; Tan et al., 2024). However, LLM judges exhibit systematic biases that compromise their reliability as evaluation proxies, most notably position bias (favoring responses presented in specific slots) and length bias (preferring longer outputs regardless of quality) (Shi et al., 2025; Li et al., 2025b; Gu et al., 2024; Pombal et al., 2026; Park et al., 2024; Wei et al., 2024; Haldar and Hockenmaier, 2025). These artifacts are not random noise but structural distortions inherent to the judge model’s training and inference dynamics, making them particularly insidious when LLM judgments are naively aggregated or used to supervise downstream model training.
Consider the example in Figure 1, experts may perceive two responses as nearly equivalent, crowd raters may lean toward one candidate, and an LLM judge may reverse its verdict upon swapping the pairwise presentation order. Majority vote and a single LLM query collapse this rich evidence into a hard label; a naive swap rule merely discards it or forces a tie. The conflict itself is informative: it may reflect item ambiguity, rater-specific confusion, or presentation-order bias—sources that BayesJudge jointly models to infer a posterior verdict distribution rather than a single hard winner.
Existing work has largely pursued two disjoint directions. On one hand, LLM judge debiasing methods (Soumik, 2026; Fujinuma, 2025; Li et al., 2025a; Zhao et al., 2026) focus on mitigating position and length artifacts without accounting for their alignment target—human annotator biases. On the other hand, human annotator noise modeling (HO and YIN, 2021; Gemalmaz and Yin, 2021; Anwar et al., 2024; Li et al., 2023) estimates rater confusion but ignores how LLM judge biases propagate into aggregate evaluation outcomes. More critically, both paradigms output single-point aggregate estimates that suppress genuine noise and disagreement. This suppression is particularly harmful in open-ended evaluation settings lacking objective ground truth, where the very existence of substantive disagreement carries diagnostic value about item ambiguity and evaluator reliability.
A natural question thus arises:
When human annotations themselves exhibit disagreement and LLM evaluations carry systematic biases, how can we transform these conflicting pieces of evidence into quantifiable assessment inferences?
In this paper, we frame the evaluation scenario as a streaming setting: the framework continuously receives evaluation tasks, and a well-designed system should improve over time—accumulating evaluator bias patterns to infer stable preference structures, which is critical for reliable aggregation. To this end, we propose BayesJudge, a Bayesian meta-evaluation framework that treats conflicting human and LLM judgments as evidence rather than noise. The framework jointly infers item-level ambiguity, human rater confusion patterns, and LLM position bias—the latter being particularly pronounced in pairwise comparison settings. Rather than compressing multi-source judgments into a single hard label, BayesJudge outputs a posterior verdict distribution over \(\{A,\text{Tie},B\}\) for each comparison, and reveals the sources behind the conflict: whether the item itself is near-tie, whether raters exhibit systematic bias, or whether the LLM is influenced by presentation order. We employ tie-open labels and paired AB/BA order swaps as protocol-level identification instruments, enabling these factors to be disentangled and quantified during streaming inference, thereby achieving increasingly accurate online evaluation through continual learning.
This framing also changes the practical output of evaluation. In production settings, the relevant question is often not only “which response wins,” but also “why did evaluators disagree?” A high-entropy posterior can route an item to expert review or rubric clarification; inferred human confusion matrices can identify rater-specific failure modes; and inferred LLM position bias can audit automated evaluation pipelines. Thus BayesJudge reports a posterior verdict together with quality-control signals about the evaluation process itself.
Our contributions are as follows: (i) We propose BayesJudge, a Bayesian meta-evaluation framework that treats conflicting human and LLM judgments as evidence, producing posterior verdict distributions and evaluator diagnostics rather than collapsing to a single hard label. (ii) We prove that tie-open labels and paired order swaps serve as protocol-level identification instruments for item-level tie mass and LLM position bias, respectively. (iii) We derive an exact online posterior recursion and develop a scalable Rao–Blackwellized assumed-density SMC filter for real-time streaming inference and evaluator parameter updates. (iv) We validate on synthetic and SummEval datasets, demonstrating accurate parameter recovery, unsupervised discovery of rater-type signatures, detection of LLM position effects, and posterior uncertainty that aligns with real human disagreement.
2 Related Work
Conflicting labels and disagreement-aware annotation.
Classical aggregation methods treat annotations as noisy observations of a latent label (Dawid and Skene, 1979; Whitehill et al., 2009). Recent work views disagreement as signal rather than noise (Uma et al., 2021). We adopt this perspective for pairwise human–LLM streams, jointly inferring item ambiguity, rater confusion, and presentation effects.
Pairwise LLM evaluation.
Pairwise comparison has become the dominant paradigm for LLM evaluation, underlying crowdsourced leaderboards such as Chatbot Arena (Chiang et al., 2024), as well as automated benchmarks including MT-Bench (Zheng et al., 2023), RewardBench (Lambert et al., 2025), and JudgeBench (Tan et al., 2024). These platforms typically collect preference-style judgments and aggregate them into scalar win rates or Elo scores. By design, this aggregation treats conflicting or low-confidence judgments as noise to be averaged out, and it does not explicitly model why a judge might disagree with itself or with humans.
LLM evaluator bias and instability.
Empirical studies have shown that LLM judges are not invariant measurement devices: their verdicts can depend on presentation order, response length, prompt phrasing, and sampling variation (Zheng et al., 2023; Shi et al., 2025; Wei et al., 2024; Haldar and Hockenmaier, 2025). Among these, position bias is the most widely studied artifact, often detected via ad-hoc swap tests that compare AB and BA outputs.
Calibration and online inference.
Recent methods calibrate win rates or train distributional judges (Gao et al., 2024; Chen et al., 2025; Polo et al., 2025). We instead model the observation process itself, using standard online Bayes filtering adapted to the local–global structure of pairwise evaluation.
3 BayesJudge: Model and Online Inference
Data and coordinates.
We observe a stream of pairwise comparisons \(D_{1:T}=\{D_{t}\}_{t=1}^{T}\), where each item is \(D_{t}=(x_{t},Y_{t}^{H},Y_{t}^{L})\) with \(x_{t}=(q_{t},r_{t}^{A},r_{t}^{B})\). Human labels are \(Y_{t}^{H}=\{y_{tr}^{H}\}_{r\in R_{t}}\) and LLM labels are paired AB/BA judgments \(Y_{t}^{L}=\{y_{tj}^{L,(AB)},y_{tj}^{L,(BA)}\}_{j\in J_{t}}\) over \(\mathcal{K}=\{A,T,B\}\), where \(T\) denotes tie, ambiguity, or effective equivalence.
Let \(\tilde{y}_{tj}^{L,(o)}\) denote the raw prompt-position output under order \(o\in\{AB,BA\}\), where the prompt emits \(A\), \(B\), or \(C\) and \(C\) denotes a tie. We use
for the AB prompt. For the BA prompt, Assistant A is the original response \(B\) and Assistant B is the original response \(A\), so
We set \(y_{tj}^{L,(o)}=h_{o}(\tilde{y}_{tj}^{L,(o)})\) and define \(Y_{t}^{L}=\{y_{tj}^{L,(AB)},y_{tj}^{L,(BA)}\}_{j\in J_{t}}\). Thus the coordinates \(A\) and \(B\) in every formula always refer to the original candidates, not to prompt positions.
Latent verdict.
Each item has local latent parameters \(\eta_{t}=(\theta_{t},\tau_{t})\in\mathbb{R}^{2}\). The parameter \(\theta_{t}\) controls directional preference and \(\tau_{t}\) controls tie or ambiguity mass. We use the ternary Bradley–Terry–Davidson-style map (Bradley and Terry, 1952; Davidson, 1970) with prior \(\eta_{t}\sim\mathcal{N}(\mu_{0},\Sigma_{0})\):
For the human channel it is useful to introduce an item-level latent verdict \(z_{t}\mid\eta_{t}\sim\operatorname{Cat}(g(\eta_{t}))\). This common \(z_{t}\) couples multiple human labels for the same item and gives the usual Dawid–Skene interpretation of rows of a confusion matrix.
Human and LLM observation channels.
Each human rater \(r\) has a row-stochastic confusion matrix \(C_{r}\in[0,1]^{3\times 3}\), with rows indexing the item-level latent verdict and columns indexing observed labels. Conditional on \(z_{t}=k\),
with \(\lambda_{\rm diag}>\lambda_{\rm off}>0\) for a proper Dirichlet prior. After marginalizing \(z_{t}\), the joint human-label likelihood for item \(t\) is
For one human label this reduces to \((C_{r}^{\top}g(\eta_{t}))_{y_{tr}^{H}}\); for multiple labels, Equation (5) is the common-verdict likelihood used by the responsibility update.
For an LLM judge \(j\), let \(\beta_{j}\in\mathbb{R}\) denote presentation-position bias and let \(s_{AB}=+1\), \(s_{BA}=-1\). Under order \(o\in\{AB,BA\}\), define
and the paired swap likelihood
The sign flip in \(\xi_{tj}^{(o)}\) is the key structure: \(\theta_{t}\) is order-invariant, whereas the judge bias enters with opposite signs.
Online target and streaming approximation.
Let \(\Phi=(\{C_{r}\}_{r\in\mathcal{R}},\{\beta_{j}\}_{j\in\mathcal{J}})\) denote the global evaluator parameters. The item likelihood factorizes as
and, because \(\eta_{t}\) is local while \(\Phi\) is shared across the stream, the exact global posterior satisfies
BayesJudge approximates this recursion with a Rao–Blackwellized assumed-density SMC filter. At time \(t\), particles represent the joint judge-bias vector \(\{\boldsymbol{\beta}_{t}^{(m)},w_{t}^{(m)}\}_{m=1}^{M}\), \(\boldsymbol{\beta}_{t}^{(m)}=(\beta_{j,t}^{(m)})_{j\in\mathcal{J}}\), \(\sum_{m=1}^{M}w_{t}^{(m)}=1\), and each human rater keeps Dirichlet sufficient statistics \(\alpha_{r,k,\ell}^{(t)}\) with posterior mean \(\widehat{C}_{r}^{(t)}[k,\ell]=\alpha_{r,k,\ell}^{(t)}/\sum_{\ell^{\prime}}\alpha_{r,k,\ell^{\prime}}^{(t)}\). For particle \(m\), the local MAP objective is
The implementation uses the MAP estimate \(\widehat{\eta}_{t}^{(m)}=\arg\max_{\eta}\mathcal{L}_{t}^{(m)}(\eta)\) and a MAP-profile potential \(\widehat{m}_{t}^{(m)}\propto\exp\{\mathcal{L}_{t}^{(m)}(\widehat{\eta}_{t}^{(m)})\}\) to update particle weights. The collapsed responsibility is then
The main experiments use the hard-MAP assignment \(q_{t,k}=\mathbb{I}[k=\arg\max_{h}\bar{\rho}_{t,h}]\) for the Dirichlet update, while the soft update \(q_{t,k}=\bar{\rho}_{t,k}\) is reported as an ablation. The reported item posterior after observing human labels is \(\widehat{p}_{t,k}\approx\sum_{m}w_{t}^{(m)}\rho_{t,k}^{(m)}\), and the default uncertainty score is its entropy. Resampling is triggered when \(\operatorname{ESS}_{t}<\kappa M\), followed by a short joint move step for \(\boldsymbol{\beta}\). Appendix C gives further derivations and Appendix G gives full pseudocode.
4 What the Protocol Identifies
BayesJudge can only infer quantities that the data-collection protocol exposes. The two key instruments are tie-open human labels and paired AB/BA LLM calls.
Proposition 1 (Forced-choice labels do not identify tie mass).
Suppose the protocol censors the tie label and records only a forced choice between \(A\) and \(B\). Let \(q_{A}=P(A\mid A\cup B)\in(0,1)\). For every \(u\in[0,1)\), the ternary distribution
induces the same forced-choice observation distribution. Hence \(\pi_{T}\), and therefore the tie parameter \(\tau_{t}\), is not identifiable from forced-choice-only data.
The synthetic forced-choice ablation uses random tie folding rather than pure censoring. The same non-identifiability remains: if \(P(\widetilde{A}\mid T)=a\), then the observed forced-choice probability is \(q=P(\widetilde{A})=\pi_{A}+a\pi_{T}\), so different tie masses can induce the same observed \(q\). Appendix C.3 gives the short derivation. Thus tie-open labels are needed whenever item-level ambiguity is part of the evaluation target.
Proposition 2 (AB/BA swaps identify scalar position bias).
Assume labels are expressed in canonical response coordinates, the only judge-side bias is scalar \(\beta_{j}\), and \(\ell_{AB},\ell_{BA}\) are probability log-odds. For the same item judged in both orders,
Therefore
With only one order, \(\ell_{AB}=2(\theta_{t}+\beta_{j})\), so item preference and presentation bias are confounded.
In the experiments, LLMs usually provide categorical labels rather than explicit log-probabilities. Proposition 2 is therefore a probability-level identifiability argument; the estimator accumulates the corresponding categorical-likelihood evidence across many swapped items. Formal proofs, random-folding details, and exact-target asymptotic statements are given in Appendix C. These guarantees refer to the exact posterior target in Equation (9); the MAP-profile potential and hard-MAP Dirichlet update are scalable assumed-density approximations. A practical protocol checklist appears in Table 6.
5 Experiments
5.1 Experimental Setup
Dataset.
We validate BayesJudge on both synthetic and real-world benchmarks. On synthetic data, we verify parameter identifiability and structural correctness: the Bayesian inference mechanism accurately recovers latent rater biases from noisy observations. On real data, we validate diagnostic validity and predictive reliability: the framework reveals heterogeneous human evaluation patterns, detects systematic LLM position biases, and confirms that posterior uncertainty faithfully captures real-world annotation disagreement. All datasets are split into 80/20 train/test partitions. Hyperparameters, synthetic dataset construction details, and SummEval conversion procedures are deferred to Appendices B and D.
- • 
Synthetic Dataset. A controlled benchmark of 1,000 pairwise comparisons annotated by 2 human raters (expert / novice) and 2 LLM judges (unbiased / position-biased) under AB/BA dual presentation orders. All human confusion matrices and LLM bias coefficients are prespecified by design, enabling ground-truth verification of parameter recovery and structural correctness.
- • 
Real-World Dataset (SummEval). The original discrete-scoring dataset (Fabbri et al., 2021) is converted into pairwise comparison format, yielding judgments from 8 human raters (3 experts, 5 crowdworkers) and GPT-4o-mini under dual presentation orders (We additionally evaluate BayesJudge on a broader model suite including Claude-Haiku-4.5 and DeepSeek-V4-Flash; details are provided in Appendix I). This dataset validates diagnostic validity and predictive reliability in naturalistic settings. Detailed computational-cost analyses and runtime scaling with respect to the particle budget are provided in Appendix F.
5.2 Results in Synthetic Dataset
Observation 1: Tie-open labels are identification instruments for item-level ambiguity; without them, tie mass collapses to the prior.
We empirically validate Proposition 1 on a controlled synthetic stream by comparing two protocols: one with open \(\{A,T,B\}\) labels and one where all \(T\) labels are randomly folded into forced \(A/B\) choices, holding the generator fixed. Figure 2 reports the cumulative MSE of \(\tau_{t}\) (left) and the bias of \(\widehat{\pi}_{t,T}\) (right). With tie labels (blue), the MSE decays to roughly \(10^{-1}\) and the bias converges to near zero. Under forced choice (red), the MSE remains an order of magnitude higher and the bias stabilizes at approximately \(-0.1\) without convergence. This confirms that tie mass is not merely noisy but structurally unidentifiable from forced-choice data: the posterior tie probability is pinned to the prior or surrogate assumptions and cannot recover the true ambiguity when the inference procedure is given only forced-choice observations, even after 1,000 samples. The practical implication is that tie-open labels are not optional heuristics but necessary anchors for identifying item-level disagreement on the items where ambiguity is part of the target.
Observation 2: BayesJudge accurately recovers ground-truth human confusion matrices in an online streaming setting and clearly identifies position bias in LLM evaluators.
We measure the Frobenius-norm discrepancy between the recovered and ground-truth human confusion matrices after each sample. Results are shown in Figure 3. BayesJudge recovers the two synthetic rater channels with final Frobenius errors of \(0.065\) for the expert and \(0.054\) for the novice, down from initial errors of \(0.332\) and \(1.136\) respectively. The online updates eliminate the majority of the initial mismatch within the streaming protocol. Additional prior-initialization analyses for human confusion-matrix recovery are reported in Appendix D. Figure 4 illustrates the convergence of posterior mean and variance for the LLM position-bias coefficient \(\beta\). The posterior variance decreases monotonically as evaluation samples accumulate. For the strong LLM (unbiased by design), the posterior mean converges to \(\approx 0.01\) (near the zero-bias baseline), whereas for the weak LLM (front-position bias by design), the posterior mean converges to \(\approx 1.40\) (\(>0\)). This confirms that BayesJudge successfully captures and quantifies LLM evaluators’ positional biases. Detailed prior-sensitivity analyses and initialization robustness checks are reported in Appendix D.2. On real-world datasets, the identifiability analysis of position-bias coefficients \(\beta\) for GPT-4o-mini and other models is detailed in Appendix I.
Observation 3: Paired swaps are necessary to identify LLM position bias; without them, item quality and bias remain confounded, and posterior uncertainty remains inflated.
Fig 5 shows the impact of the swap likelihood versus the single-order (non-swap) likelihood within BayesJudge. As shown in the left panel, the single-order likelihood yields a markedly biased mean estimate of \(\beta\) relative to the swap-likelihood estimate. The right panel demonstrates the swap likelihood achieves substantially tighter posterior variance convergence (bottom curve). SMC particle health diagnostics (ESS trajectories) are visualized in Appendix E
Observation 4: Jointly modeling human rater noise and LLM position bias is strictly better than freezing either channel.
Table 1 reports held-out PLL on the synthetic test stream. The full model achieves \(-5.3356\) nats, compared with \(-6.0188\) when both human updates and LLM bias updates are frozen. The improvement of \(0.6832\) nats corresponds to roughly a factor of two in average predictive probability. The largest loss comes from fixing \(\beta_{j}=0\) (\(-5.8719\)), which shows that position bias is the dominant synthetic contaminant in this setup. The full model still improves on both one-sided ablations, hence the human and LLM channels are complementary rather than interchangeable. The details of PLL and ablation results on the SummEval dataset are provided in Appendix I.
5.3 Results in SummEval dataset
Observation 5: Adaptive fusion of decorrelated human and LLM signals.
We validate heterogeneous evaluator modeling via leave-one-human-out prediction on SummEval (Table 2; protocol in Appendix D). Withholding one rater, we predict from remaining human labels plus LLM swap judgments. The full model exhibits a pronounced rater-type reversal: the human-only channel predicts crowdworkers well (\(68.9\%\) Acc) but fails on experts (\(43.7\%\)), whereas the LLM swap channel better captures expert judgment (\(59.5\%\)). Fusing these complementary biases, BayesJudge achieves the best expert prediction (\(65.3\%\) Acc) and the lowest crowdworker calibration error (\(\text{ECE}=0.042\)).
Against classic aggregation baselines, MACE (Hovy et al., 2013) matches the human-only channel on crowdworkers (\(69.1\%\) Acc) by discounting low-quality raters, yet collapses on experts (\(38.0\%\) Acc) because it cannot leverage LLM evidence. Bradley–Terry–Davidson (Davidson, 1970) and GLAD (Whitehill et al., 2009) perform moderately across both groups (\(46.3\%\) and \(44.3\%\) on experts, \(62.1\%\) and \(63.6\%\) on crowdworkers) but lack rater-specific confusion structure or swap-based bias correction, failing to match the full model on either.
This reveals a general property of BayesJudge: by parameterizing each evaluator’s distinctive bias structure (\(C_{r}\), \(\beta_{j}\)), the joint posterior lets the data decide which source is more reliably correctable in a given context. Majority vote conflates raters, allowing dominant subgroups to drown out minority signals; maintaining independent parameter spaces enables heterogeneous biases to mutually constrain one another during fusion, thereby averting such collapse. Joint modeling of multiple LLM families (GPT-4o-mini, Claude-Haiku-4.5, DeepSeek-V4-Flash) and rater-type modeling under varying annotation ratios are further analyzed in Appendix I.
Observation 6: Posterior entropy signals genuine human disagreement.
Posterior entropy correlates positively with human voting entropy over the eight annotators (Spearman \(\rho=0.404\), \(p<10^{-40}\)). Quantile buckets reveal a sharp separation: items in the lowest entropy quintile (Q1, \(H(\widehat{\pi}_{t})\in[0.418,0.574)\)) exhibit minimal human disagreement (\(\bar{H}^{\text{human}}=0.4165\)), while the highest quintile (Q5, \([0.990,1.096)\)) shows near-maximal disagreement (\(\bar{H}^{\text{human}}=0.8377\)). The jump from Q1 to Q2 is especially pronounced (\(+0.36\)), indicating that even modest increases in posterior entropy capture substantially more ambiguous items. The relationship is not strictly monotone in the middle buckets (Q3 mean \(0.7020\) dips slightly below Q2), precisely because BayesJudge conditions on LLM swap evidence and inferred rater reliability: it can place high entropy on items where humans appear unanimous but LLM swaps reveal hidden ambiguity, or down-weight entropy when apparent human disagreement stems from unreliable raters rather than true item indistinguishability. Full scatter and bucket analyses are in Figure 6 and Table 6.
5.4 Summary
The above experiments validate three claims. First, on synthetic dataset, BayesJudge recovers ground-truth evaluator parameters, confirming that tie-open labels and AB/BA swaps serve as protocol-level identification instruments. Second, on SummEval, it discovers unsupervised rater-type signatures and achieves adaptive heterogeneous fusion: the LLM channel captures expert judgment missed by small human panels, while the full model yields the best expert prediction and the lowest calibration error on crowdworkers by refusing to exploit mechanical tie heuristics. Third, posterior entropy correlates with real human disagreement, yielding actionable uncertainty signals for routing. Together, these establish BayesJudge as a Bayesian meta-evaluation layer that turns conflicting, biased observations into interpretable diagnostics of the evaluation process itself.
6 Discussion and Limitations
Discussion.
BayesJudge reframes pairwise evaluation as posterior inference over heterogeneous, biased evidence rather than simple winner aggregation. Our experiments support three claims: the model recovers ground-truth evaluator parameters when the protocol makes them identifiable; paired order-swapped are identification instruments, not merely robustness heuristics; and on real data, the inferred diagnostics—rater confusion, LLM position bias, and item-level uncertainty—are interpretable and predictively valid.
Limitations.
On existing real-world evaluation datasets, the limited number of human annotations per sample—compounded by the fact that annotators are not consistent across samples—constrains BayesJudge’s capacity to precisely model evaluator bias patterns. Additionally, this work considers only LLM position bias for analytical tractability, yet numerous factors influence LLM judgments in practice (e.g., response length). Finally, the downstream utility of BayesJudge’s posterior verdict distributions remains to be directly validated; we leave such extensions to future work.
7 Conclusion
We propose BayesJudge, a Bayesian meta-evaluation framework that jointly infers human rater confusion and LLM position bias. Synthetic experiments validate parameter recovery and the necessity of each protocol component. On SummEval dataset, the framework reveals heterogeneous rater signatures and uncertainty estimates that correlate with human disagreement. We hope this shift from point estimates to posterior distributions encourages the community to embrace annotator uncertainty in evaluation practice.
References
- Consistency is key: disentangling label variation in natural language processing with intra-annotator agreement. In Proceedings of the The 4th Workshop on Perspectivist Approaches to NLP, pp. 63–74. Cited by: §1.
- A gentle introduction to conformal prediction and distribution-free uncertainty quantification. arXiv preprint arXiv:2107.07511. Cited by: §C.10.
- Foundational challenges in assuring alignment and safety of large language models. arXiv preprint arXiv:2404.09932. Cited by: §1.
- Rank analysis of incomplete block designs: the method of paired comparisons. Biometrika 39 (3/4), pp. 324–345. External Links: Document Cited by: §3.
- Distributional llm-as-a-judge. In The Thirty-ninth Annual Conference on Neural Information Processing Systems, Cited by: §2.
- Chatbot arena: an open platform for evaluating llms by human preference. arXiv preprint arXiv:2403.04132. Cited by: §1, §2.
- On extending the Bradley–Terry model to accommodate ties in paired comparison experiments. Journal of the American Statistical Association 65 (329), pp. 317–328. External Links: Document Cited by: §3, §5.3.
- Maximum likelihood estimation of observer error-rates using the em algorithm. Journal of the Royal Statistical Society: Series C (Applied Statistics) 28 (1), pp. 20–28. Cited by: §1, §2.
- Summeval: re-evaluating summarization evaluation. Transactions of the Association for Computational Linguistics 9, pp. 391–409. Cited by: 2nd item.
- When the majority is wrong: modeling annotator disagreement for subjective tasks. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6715–6726. Cited by: §1.
- The perspectivist paradigm shift: assumptions and challenges of capturing human labels. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 2279–2292. Cited by: §1.
- Contrastive decoding mitigates score range bias in llm-as-a-judge. arXiv preprint arXiv:2510.18196. Cited by: §1.
- Bayesian calibration of win rate estimation with llm evaluators. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pp. 4757–4769. Cited by: §2.
- Accounting for confirmation bias in crowdsourced label aggregation.. In IJCAI, pp. 1729–1735. Cited by: §1.
- A survey on llm-as-a-judge. The Innovation. Cited by: §1.
- Rating roulette: self-inconsistency in llm-as-a-judge frameworks. arXiv preprint arXiv:2510.27106. Cited by: §1, §2.
- Designing and optimizing cognitive debiasing strategies for crowdsourcing. Cited by: §1.
- Learning whom to trust with mace. In Proceedings of the 2013 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, pp. 1120–1130. Cited by: §5.3.
- Rewardbench: evaluating reward models for language modeling. In Findings of the Association for Computational Linguistics: NAACL 2025, pp. 1755–1797. Cited by: §1, §2.
- Calibraeval: calibrating prediction distribution to mitigate selection bias in llms-as-judges. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 16537–16552. Cited by: §1.
- Evaluating scoring bias in llm-as-a-judge. arXiv preprint arXiv:2506.22316. Cited by: §1.
- Mitigating label bias via decoupled confident learning. arXiv preprint arXiv:2307.08945. Cited by: §1.
- Offsetbias: leveraging debiased data for tuning evaluators. In Findings of the Association for Computational Linguistics: EMNLP 2024, pp. 1043–1067. Cited by: §1.
- Bridging human and llm judgments: understanding and narrowing the gap. arXiv preprint arXiv:2508.12792. Cited by: §2.
- Self-preference bias in rubric-based evaluation of large language models. arXiv preprint arXiv:2604.06996. Cited by: §1.
- Analyzing uncertainty of llm-as-a-judge: interval evaluations with conformal prediction. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 11297–11339. Cited by: §C.10.
- Judging the judges: a systematic study of position bias in llm-as-a-judge. In Proceedings of the 14th International Joint Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics, pp. 292–314. Cited by: §1, §2.
- Judging the judges: a systematic evaluation of bias mitigation strategies in llm-as-a-judge pipelines. arXiv preprint arXiv:2604.23178. Cited by: §1.
- Judgebench: a benchmark for evaluating llm-based judges. arXiv preprint arXiv:2410.12784. Cited by: §1, §2.
- Learning from disagreement: a survey. Journal of Artificial Intelligence Research 72, pp. 1385–1470. Cited by: §1, §2.
- Systematic evaluation of llm-as-a-judge in llm alignment tasks: explainable metrics and diverse prompt templates. arXiv preprint arXiv:2408.13006. Cited by: §1, §2.
- Whose vote should count more: optimal integration of labels from labelers of unknown expertise. Advances in neural information processing systems 22. Cited by: §1, §2, §5.3.
- CARE: confounder-aware aggregation for reliable llm evaluation. arXiv preprint arXiv:2603.00039. Cited by: §1.
- Judging llm-as-a-judge with mt-bench and chatbot arena. Advances in neural information processing systems 36, pp. 46595–46623. Cited by: §1, §2, §2.
Appendix A Appendix
The appendix of this paper is organized as follows:
- • 
Appendix B. Dataset Details.
- • 
Appendix C. Theoretical Proofs and Additional Derivations.
- • 
Appendix D. Hyperparameter Setting And Sensitivity Analysis.
- • 
Appendix E. SMC Particle Health Diagnostics.
- • 
Appendix F. Computational Efficiency.
- • 
Appendix G. Algorithm Pseudocode.
- • 
Appendix H. Prompt.
- • 
Appendix I. Supplementary Analysis.
Appendix B Dataset Details
B.1 Synthetic Data Generation Details
We construct a controlled synthetic dataset of 1,000 pairwise comparison samples with an 80/20 chronological split (800 training / 200 test). Each sample is annotated by 2 human raters and 2 LLM judges. Ground-truth latent parameters are sampled to yield balanced outcome categories (A wins / Tie / B wins at 40% / 20% / 40%).
B.1.1 Ground-Truth Parameterization
Each sample \(t\) is endowed with a latent quality vector \(\eta_{t}=(\theta_{t},\tau_{t})\in\mathbb{R}^{2}\). The quality-difference parameter \(\theta_{t}\) encodes the intrinsic quality advantage of model A over model B (\(\theta_{t}>0\) favors A; \(\theta_{t}<0\) favors B; \(\theta_{t}\approx 0\) indicates near-parity). The tie-propensity parameter \(\tau_{t}\) governs the ambiguity of the comparison; larger values increase the probability of a tie outcome.
To ensure balanced category frequencies, we sample \(\eta_{t}\) from group-conditional Gaussian distributions:
- • 
A-win group (40%): \(\theta_{t}\sim\mathcal{N}(2.0,0.5)\), \(\tau_{t}\sim\mathcal{N}(0.1,0.05)\);
- • 
B-win group (40%): \(\theta_{t}\sim\mathcal{N}(-2.0,0.5)\), \(\tau_{t}\sim\mathcal{N}(0.1,0.05)\);
- • 
Tie group (20%): \(\theta_{t}\sim\mathcal{N}(0.0,0.3)\), \(\tau_{t}\sim\mathcal{N}(1.5,0.3)\).
After generation, all samples are randomly shuffled to eliminate group ordering. The ground-truth categorical distribution \(\pi_{t}\in\Delta^{2}\) is obtained via softmax:
where the three dimensions correspond to {A wins, Tie, B wins}, indexed by \(\{0,1,2\}\). The true label \(y_{t}^{*}\) is determined by \(y_{t}^{*}=\arg\max_{k}\pi_{t,k}\).
B.1.2 Human Rater Simulation
Each human rater \(r\) is characterized by a row-stochastic confusion matrix \(C_{r}\in[0,1]^{3\times 3}\), where entry \(C_{r}[i,j]\) denotes the conditional probability \(p(y^{\text{obs}}=j\mid y^{*}=i)\). We instantiate two prototypical skill levels:
Expert rater (Rater 0).
Near-diagonal cognition with high accuracy:
Novice rater (Rater 1).
Noisy, diffuse judgment with systematic bias toward over-selecting A:
For each sample \(t\), let \(i=y_{t}^{*}\) denote the true label index. Each rater’s observed label is sampled independently from the categorical distribution defined by the \(i\)-th row of \(C_{r}\).
B.1.3 LLM Judge Simulation under Swap Design
Following the swap design formalism in Section 3, each LLM judge \(j\) is parameterized by a scalar position-bias coefficient \(\beta_{j}\in\mathbb{R}\). Positive \(\beta_{j}\) induces a front-position bias (favoring the item presented first); \(\beta_{j}=0\) indicates position invariance.
Given sample \(t\) with latent parameters \((\theta_{t},\tau_{t})\), the logits under the two presentation orders are:
AB order (A in position 1, B in position 2):
BA order (B in position 1, A in position 2):
where the three components correspond to {A, Tie, B}, respectively. The observed judgments are obtained by independent softmax sampling:
We instantiate two LLM profiles:
- • 
Strong judge: \(\beta=0.0\) (no position bias, decisions depend solely on intrinsic quality);
- • 
Weak judge: \(\beta=2.0\) (strong front-position bias, heavily influenced by presentation order).
The paired judgments \((y_{t}^{(AB)},y_{t}^{(BA)})\) provide a principled signal for identifying and correcting position bias without requiring ground-truth labels.
B.2 SummEval Conversion Details
Raw data format.
The original SummEval corpus comprises a collection of records \(\mathcal{D}_{\text{raw}}=\{r_{k}\}_{k=1}^{N}\), where each record corresponds to a single machine-generated summary. Formally, a record is a tuple
with the following components: \(q_{k}\in\mathcal{Q}\) is a source-document identifier; \(x_{k}\in\mathcal{X}\) denotes the source text; \(m_{k}\in\mathcal{M}\) identifies the summarization model; \(y_{k}\in\mathcal{Y}\) is the generated summary; \(\mathcal{A}_{k}^{\text{exp}}=\{a_{k,i}^{\text{exp}}\}_{i=1}^{R_{e}}\) collects expert annotations (\(R_{e}=3\)); and \(\mathcal{A}_{k}^{\text{turk}}=\{a_{k,i}^{\text{turk}}\}_{i=1}^{R_{t}}\) collects crowdworker annotations (\(R_{t}=5\)). Each individual annotation is a \(d\)-dimensional quality vector \(a_{k,i}=(a_{k,i}^{(1)},\dots,a_{k,i}^{(d)})\in\mathbb{R}^{d}\).
Grouping by source document.
To ensure that comparisons are grounded on identical source material, we partition \(\mathcal{D}_{\text{raw}}\) into groups of records sharing the same source text. Define the grouping operator \(\mathcal{G}:\mathcal{D}_{\text{raw}}\to 2^{\mathcal{D}_{\text{raw}}}\) such that each group \(\mathcal{S}_{g}\) satisfies
where \(G=16\) is the fixed group size (number of distinct models per source). Let \(T=|\mathcal{G}(\mathcal{D}_{\text{raw}})|\) denote the number of valid source-document groups.
Pairwise enumeration.
Within each group \(\mathcal{S}_{g}=\{r_{g,1},\dots,r_{g,G}\}\), we enumerate all unordered model pairs via the index set
yielding \(|\mathcal{P}_{g}|=\binom{G}{2}=120\) distinct pairwise comparisons per source. For each pair \((i,j)\in\mathcal{P}_{g}\), we construct a comparison sample \(s_{g}^{(i,j)}\) with candidate A drawn from model \(m_{g,i}\) and candidate B from model \(m_{g,j}\). The A/B assignment is deterministically fixed by the original model index (\(i<j\)) to prevent random order effects and ensure reproducibility across experimental runs.
Score aggregation.
Human annotators provide multi-dimensional quality assessments. To obtain a scalar quality score for each candidate under each rater, we apply a dimension-wise averaging operator \(\phi:\mathbb{R}^{d}\to\mathbb{R}\):
For a given pair \((i,j)\) and annotator \(r\), the scalar scores for candidates A and B are
Label discretization.
We convert continuous scalar scores into categorical pairwise judgments via a thresholded comparator \(\psi:\mathbb{R}\times\mathbb{R}\to\{\mathsf{A},\mathsf{B},\mathsf{T}\}\):
where \(\varepsilon=10^{-6}\) is the tie tolerance. The resulting label alphabet \(\{\mathsf{A},\mathsf{B},\mathsf{T}\}\) denotes “A wins,” “B wins,” and “Tie,” respectively.
Annotator-consistency constraint.
A critical design choice is that each pairwise label is derived from the same annotator’s evaluation of both candidates. Formally, for group \(g\), pair \((i,j)\), and annotator index \(r\in\mathcal{R}_{e}\cup\mathcal{R}_{t}\) (where \(\mathcal{R}_{e}=\{1,\dots,R_{e}\}\) and \(\mathcal{R}_{t}=\{1,\dots,R_{t}\}\)), the observed label is
This within-rater pairing eliminates inter-rater calibration bias from the comparison signal: any systematic leniency or strictness of annotator \(r\) affects both candidates equally and thus cancels out in the relative judgment.
Output structure.
The final pairwise dataset is \(\mathcal{D}_{\text{pair}}=\{s_{m}\}_{m=1}^{M}\), where \(M=T\cdot\binom{G}{2}\). Each sample \(s_{m}\) is a structured tuple
with components defined as follows: \(u_{m}\) is a global unique identifier; \(q_{m}\) the source-document ID; \(m_{m}^{(A)},m_{m}^{(B)}\) the competing model IDs; \(x_{m}\) the shared source text; \(y_{m}^{(A)},y_{m}^{(B)}\) the candidate summaries; \(\mathcal{J}_{m}\) the sequence of annotator IDs; \(\mathbf{w}_{m}\in\{\mathsf{A},\mathsf{B},\mathsf{T}\}^{R_{e}+R_{t}}\) the corresponding label vector; and \(\mathcal{A}_{m}^{\text{det}}\) the raw \(d\)-dimensional scores retained for diagnostic traceability.
Dataset statistics.
With \(G=16\) models per source document, each group yields \(\binom{16}{2}=120\) pairwise samples. Aggregating over \(T\) source documents produces \(M=120T\) total pairwise comparisons, every sample carrying \(R_{e}+R_{t}=8\) independent human judgments. The tie threshold \(\varepsilon\) is chosen sufficiently small so that \(\mathsf{T}\) labels arise only from near-exact score equality; consequently, ties are sparse in practice and reflect genuine quality indistinguishability rather than numerical rounding artifacts.
To validate this conversion empirically, we examine the SummEval dataset after transformation. Pitting each system against every other yields 8,000 human judgments across 1,000 sample pairs rated by 8 annotators. The resulting label distribution shows a balanced preference split (40.39% vs. 44.92%) with a moderate tie rate of 14.69%, indicating that the conversion preserves meaningful discriminative signal rather than collapsing into unanimous or random outcomes. Moreover, tie usage remains consistent across rater demographics: experts select Tie at 15.93% while Turkers do so at 13.94%—a negligible gap of merely 2.0 percentage points. This near-identical frequency suggests both populations interpret the tie option similarly, confirming that the pairwise conversion does not introduce group-specific response artifacts and remains interpretable across diverse annotator backgrounds.
Appendix C Theoretical Proofs and Additional Derivations
C.1 Full joint posterior
The augmented item-level model uses \(z_{t}\in\mathcal{K}\) for the human channel:
After marginalizing \(z_{t}\), the item likelihood is Equation (8). For completeness, the corresponding posterior over local item variables and global evaluator parameters is
where
Marginalizing the new local variable \(\eta_{t}\) gives the online recursion in Equation (9).
C.2 Proof of Proposition 1
For forced-choice-only observations, the protocol records \(q_{A}=P(A\mid A\cup B)\). For any \(u\in[0,1)\), define the ternary distribution in Equation (12). Then
Thus the full one-parameter family indexed by \(u\) induces the same forced-choice distribution. No estimator can recover \(u\) without tie-open labels or other auxiliary information.
C.3 Random-folding variant used in the synthetic ablation
The synthetic forced-choice ablation randomly folds true tie labels into forced \(A/B\) observations. Suppose
The observed forced-choice probability is
For any
define
Then
and
The stated range of \(u\) ensures non-negativity. Hence a continuum of different tie masses induces the same observed forced-choice probability \(q\). Randomly folded forced-choice labels therefore cannot identify \(\pi_{T}\) without tie-open labels or other auxiliary information.
C.4 Proof of Proposition 2
The proof requires the canonical-coordinate convention in Section 3. Under the scalar swap model, the A/B probability log-odds in \(AB\) order are
and in \(BA\) order they are
Adding and subtracting these equations then completes the proof. With only \(AB\) observations, the likelihood depends on \(\theta_{t}+\beta_{j}\); therefore \(\theta_{t}^{\prime}=\theta_{t}+c\) and \(\beta_{j}^{\prime}=\beta_{j}-c\) yield the same A/B log-odds for any constant \(c\), proving the confounding claim.
C.5 Collapsed human likelihood and responsibilities
Starting from the augmented human channel,
which is Equation (5). The conditional posterior responsibility is therefore
This is the responsibility used inside the assumed-density update.
C.6 Swap likelihood in expanded form
For judge \(j\) and item \(t\),
The sign of \(\beta_{j}\) flips across the two factors while \(\theta_{t}\) does not, so the paired likelihood contains both symmetric and antisymmetric information.
C.7 Local item update and particle weights
Given joint particle \(m\), the local MAP objective and the profile potential used by the streaming implementation are
An optional two-dimensional Laplace correction is
If a short random-walk Metropolis–Hastings chain is used instead of direct optimization, a symmetric proposal \(q(\eta^{\star}\mid\eta)=q(\eta\mid\eta^{\star})\) has acceptance ratio
The exact incremental potential is the marginal likelihood \(m_{t}(\Phi)\) in Equation (9). The streaming implementation uses the profile approximation in Equation (26); Equation (27) gives the optional Laplace correction. Consequently, the implemented particle system targets an assumed-density surrogate posterior rather than the exact posterior.
C.8 Resampling and rejuvenation
Particle degeneracy is monitored by
If \(\operatorname{ESS}_{t}<\kappa M\), systematic resampling is applied to the joint particles \(\boldsymbol{\beta}_{t}^{(m)}\), not separately to each judge coordinate. A resample-move step proposes
For a buffer \(\mathcal{B}_{t}\) of recent items, the corresponding approximate Metropolis ratio is
A longer buffer better approximates the accumulated surrogate posterior; a short buffer is cheaper and was used in the streaming experiments.
C.9 Human confusion updates
The exact augmented model would sample \(z_{t}\) and update row \(z_{t}\) of each observed rater’s confusion matrix by a conjugate Dirichlet increment. The streaming implementation instead uses assignment weights
followed by the Dirichlet pseudo-count update
Both updates are assumed-density approximations, not full Gibbs updates.
C.10 Additional theoretical guarantees
Proposition 3 (Posterior concentration of global judge bias).
Assume the data are generated by the exact model, the swap likelihood is locally identifiable, the prior density for \(\beta_{j}\) is positive in a neighborhood of the true value \(\beta_{j}^{\star}\), and the incremental likelihood satisfies standard local asymptotic normality conditions. Then the exact posterior for \(\beta_{j}\) is consistent and
Equivalently, the posterior uncertainty radius contracts at rate \(O_{p}(t^{-1/2})\). More precisely, the centered posterior is asymptotically normal with variance given by the inverse accumulated Fisher information.
Proposition 4 (SMC approximation error for fixed horizon).
Fix \(t\) and let \(f\) be any bounded measurable function of \(\boldsymbol{\beta}\). For ideal SMC with exact incremental potentials and regular resampling/move kernels invariant to the exact target, \(\sum_{m=1}^{M}w_{t}^{(m)}f(\boldsymbol{\beta}_{t}^{(m)})\) converges in probability to \(\mathbb{E}[f(\boldsymbol{\beta})\mid D_{1:t}]\) as \(M\to\infty\), with fixed-horizon error \(O_{p}(M^{-1/2})\).
Proposition 5 (Bayesian calibration under correct specification).
If the model is correctly specified and posterior inference is exact, then posterior predictive verdict probabilities are calibrated in the Bayesian sense: conditional on a posterior predictive event probability, the posterior expected frequency of that event equals the probability itself.
This is not a finite-sample distribution-free coverage guarantee, and it does not automatically apply to the MAP-profile/hard-assignment surrogate. When exact coverage is required, conformal methods can be layered on top of BayesJudge [Angelopoulos and Bates, 2021, Sheng et al., 2025].
C.11 Antisymmetric bias-covariate extension
The scalar model can be extended by replacing \(\pm\beta_{j}\) with \(b_{j}^{\top}u_{tj}^{(o)}\), where \(u_{tj}^{(BA)}=-u_{tj}^{(AB)}\). Then
This covers position, length-difference, or formatting-difference effects whenever the feature flips sign under swapping. The scalar position model is the special case \(u_{tj}^{(AB)}=1\).
C.12 Protocol checklist
Appendix D Hyperparameter Setting And Sensitivity Analysis
D.1 Experimental Setting and Details
Leave-One-Human-Out (LOHO) validation.
For each held-out rater \(r\), we infer the item posterior using all remaining human labels \(\{y_{tr^{\prime}}^{H}\}_{r^{\prime}\neq r}\) and all LLM swap judgments. The predictive distribution for \(r\) is obtained by marginalizing over the posterior item verdict and the inferred confusion structure:
Class priors are implicitly uniform under the BTD prior. We evaluate against the held-out rater’s observed labels using three standard metrics:
Accuracy (Acc). The predicted label is the argmax of the marginalized predictive distribution:
Accuracy is the fraction of correct predictions: \(\text{Acc}=\frac{1}{T_{\text{test}}}\sum_{t}\mathbbm{1}[\hat{y}_{tr}^{H}=y_{tr}^{H}]\).
Negative Log-Likelihood (NLL). The per-sample NLL is:
averaged over the test set.
Expected Calibration Error (ECE). We partition predictions into \(B=10\) equal-mass bins by confidence (the max predictive probability). Let \(B_{b}\) denote the set of samples in bin \(b\), with average confidence \(\bar{p}_{b}\) and average accuracy \(\hat{a}_{b}\). Then:
The hyperparameter setting in BayesJudge is shown in Tabel 7.
D.2 Human Confusion Matrix Recovery And Prior Analysis
D.2.1 Different Initialization.
Table 8 summarizes the reported sensitivity study for the human confusion priors in synthetic dataset. When the initialization is diagonally dominant, recovery is stable across prior choices; the coefficient of variation of the final error is only \(5.76\%\) for the expert and \(3.11\%\) for the novice. When the prior is strongly off-diagonal, the expert rater becomes substantially more sensitive, with error variation rising to \(45.88\%\). This asymmetry is interpretable: an expert-like ground-truth rater is structurally mismatched with off-diagonal priors, whereas a novice-like rater is closer to diffuse confusion.
We also visualize the impact of Dirichlet prior initialization on the recovery accuracy of human confusion matrices as shown in Figure 7, 8. Two experimental regimes are considered. In the first (init_ablation), the off-diagonal prior concentration is fixed at a low level (\(\lambda_{\text{off}}\in[0.0,1.0]\)) while the diagonal concentration is systematically varied (\(\lambda_{\text{diag}}\in[0.5,5.0]\)). In the second (init_ablation_offdiag), the off-diagonal concentration is the primary variable (\(\lambda_{\text{off}}\in[0.5,5.0]\)).
Finding 1: Diagonal prior concentration is highly robust. Under the first regime, all eight \((\lambda_{\text{diag}},\lambda_{\text{off}})\) configurations yield tightly clustered final Frobenius errors (0.0595–0.0651), with relative variation below 9%. This indicates that, provided the off-diagonal prior remains weak (\(\lambda_{\text{off}}\leq 1.0\)), the online Dirichlet cumulative update mechanism effectively overrides differences in diagonal prior concentration and converges to similar posterior estimates. The underlying reason is that the synthetic human confusion matrices exhibit strong diagonal dominance (expert raters with diagonal elements \(\geq 0.90\)), so the strong likelihood signal from observed data rapidly overwhelms prior discrepancies.
Finding 2: Excessive off-diagonal prior induces severe estimation bias. The second regime reveals a markedly different picture: as \(\lambda_{\text{off}}\) increases from 0.5 to 5.0, the final error deteriorates from 0.0606 to 0.1155, an amplification of nearly 90%. Notably, the configurations \((\lambda_{\text{diag}}=1.0,\lambda_{\text{off}}=5.0)\) and \((2.0,5.0)\) perform almost identically and both very poorly. This demonstrates that once the off-diagonal prior becomes dominant, further increasing the diagonal concentration cannot rescue estimation quality. The Dirichlet prior then artificially assigns excessive prior probability to mislabeling events, creating a structural mismatch with the true data-generating process (low mislabeling rate) and forcing the posterior to allocate undue mass in off-diagonal regions.
Practical Recommendation. These findings suggest adopting a conservative prior strategy with weak positive off-diagonal and moderate diagonal concentrations (e.g., \(\lambda_{\text{diag}}\in[1.0,2.0]\), \(\lambda_{\text{off}}\in[10^{-3},0.5]\)) in production deployments. The off-diagonal prior should not exceed 1.0, as values beyond this threshold may introduce systematic biases that data likelihood cannot adequately correct. This aligns with standard practice in the Dawid–Skene literature, where rater priors are typically modeled as slight perturbations of the identity matrix rather than uniform or inversely skewed matrices.
D.2.2 Different Numbers of LLM Evaluators
We further investigate the impact of LLM evaluator count on human confusion matrix recovery. Specifically, we simulate three distinct LLM profiles: a strong LLM (no position bias), a weak LLM with front-position bias, and a weak LLM with back-position bias. Figure 9 shows the online convergence of mean Frobenius error in \(\hat{\beta}_{j}\) as the number and composition of LLM judges vary. Under single-judge configurations (panel (a)), the post-position-biased judge (weak-post) achieves the lowest asymptotic error (\(0.0782\)), whereas the front-position-biased judge (weak-front) suffers the highest (\(0.1608\)). The nominally unbiased strong judge sits in between (\(0.1309\)), suggesting that a judge with a consistent, identifiable antisymmetric bias is easier to correct for than one whose bias is small but not structurally pinned down by the swap likelihood.
The most striking result appears in panel (b): a two-judge panel composed of weak-front and weak-post judges attains a final error of only \(0.0824\), outperforming not only every single-judge baseline but also the mixed panels (strong+weak-front at \(0.1302\), strong+weak-post at \(0.1102\)). Because the two weak judges carry biases of opposite sign, the swap likelihood’s antisymmetric structure allows BayesJudge to cancel their presentation effects while jointly constraining the item preference \(\theta_{t}\). This yields tighter posterior contraction than relying on a solitary, nominally high-quality judge.
Adding a third judge (panel (c)) produces a final error of \(0.0888\), slightly worse than the optimal two-judge pair. The marginal gain of the extra judge is evidently outweighed by the increased dimensionality of the global parameter space and the finite particle budget of the SMC sampler. Taken together, these results suggest a practical protocol design principle: when multiple LLM judges are available, prefer a small, complementary panel with symmetrically opposing biases over a larger or uniformly “strong” ensemble; BayesJudge’s swap likelihood turns their opposing distortions into mutually identifying information rather than compounded noise.
Appendix E SMC Particle Health Diagnostics
Figure 10 traces the effective sample size (ESS) of the SMC particle cloud over the synthetic training stream (\(M=300\) particles, resampling threshold \(\kappa M=150\)). The characteristic saw-tooth pattern is the hallmark of healthy online particle filtering: after each systematic resampling, the ESS is restored to near \(M\) (the grey dashed line at 300), then gradually decays as sequential importance weights accumulate heterogeneity across items. Whenever the ESS drops below the threshold of \(0.5M\) (red dashed line), resampling is triggered, producing the sharp vertical recoveries observed throughout the stream.
Two features are worth noting. First, the inter-resampling interval varies between roughly 20 and 60 items, indicating that the rate of particle degeneracy is data-dependent: items with conflicting human and LLM evidence induce faster weight skew, whereas homogeneous items allow the cloud to remain stable longer. Second, occasional deep troughs—most prominently near sample 200, where the ESS briefly falls to approximately 75—coincide with high-ambiguity items for which the swap likelihood and human channel place mass on different verdicts. These troughs never trigger catastrophic collapse because the resample-move rejuvenation (Algorithm 1, line 38) restores diversity before the next update.
Overall, the ESS trajectory confirms that the Rao–Blackwellized assumed-density SMC implementation remains numerically stable: the particle cloud spends the majority of its lifetime above the \(0.5M\) safety threshold, and the periodic resampling schedule keeps the Monte Carlo variance of global bias estimates \(\hat{\beta}_{j}\) under control without excessive computational overhead.
Appendix F Computational Efficiency
F.1 Hard vs. Soft Assignment for Human Confusion Updates
Table 9 contrasts the two update strategies. Soft assignment incurs a \(22\)–\(38\%\) runtime overhead while delivering substantially worse recovery: the human confusion Frobenius error deteriorates from \(0.060\) (hard) to \(0.393\) (soft), a \(6.6\times\) gap. LLM bias RMSE also rises by \(\approx 9\%\). Resampling frequency is unaffected, confirming that the overhead is localized to the Dirichlet update rather than SMC degeneracy.
Scaling with particle budget.
Table 10 breaks down runtime by \(M\). Both variants scale roughly linearly, but the soft-update overhead widens from \(14\%\) at \(M=100\) to a peak of \(42.8\%\) at \(M=500\). The extra cost stems from distributing each pseudo-count across all three Dirichlet rows under soft assignment, whereas hard update commits to a single cell.
Discussion.
The accuracy degradation under soft assignment is an empirical phenomenon rather than a theoretical necessity. In the online regime, early particle weights are volatile; soft responsibilities smear Dirichlet counts across multiple rows of \(C_{r}\), diluting the diagonal signal. Hard assignment acts as a winner-take-all regularizer that aggressively commits the posterior to the most likely confusion pattern. All main-text experiments use the hard-MAP assignment update in Equation (32), because it was more stable in the online assumed-density regime. The soft responsibility update is retained as a Rao–Blackwellized ablation rather than the default implementation.
Appendix G Algorithm Pseudocode
We present the complete algorithmic pseudocode for the streaming approximation in Algorithms 1, 2, and 3. The input LLM labels are assumed to have been canonicalized by the mapping in Section 3.
Appendix H Prompt
The following is the prompt template used for pairwise evaluation by LLM in our experiments.
Note: The placeholders {text}, {res_a}, and {res_b} are dynamically filled with the source document and the two candidate summaries at training and inference time. The LLM outputs raw options A, B, or C, where C is mapped to the canonical tie label T. For BA prompts, raw prompt-position labels are mapped back to canonical response coordinates before applying the likelihood: raw A becomes canonical B, raw B becomes canonical A, and raw C remains T. Thus the mathematical labels A and B always refer to the original candidate identities, not prompt positions.
Appendix I Supplementary Analysis
I.1 Ablation Study on SummEval
Held-out predictive log-likelihood (PLL).
We evaluate joint model calibration via the marginal predictive density on held-out items. For a test sample \(Y_{\text{test}}=(Y^{H},Y^{L})\), we approximate the intractable integral over parameters by Monte Carlo:
- • 
Sample item parameters from the prior: \(\eta_{i}\sim\mathcal{N}(\mu_{\eta},\Sigma_{\eta})\), \(i=1,\dots,N\) (\(N=1000\));
- • 
Sample judge biases from the SMC posterior: \(\beta_{j}^{(i)}\sim\text{Categorical}\big(\{\beta_{j}^{(m)},w_{j}^{(m)}\}_{m=1}^{M}\big)\).
The per-sample joint log-likelihood decomposes across channels:
The PLL is then computed by the numerically stable LogSumExp estimator:
This quantity integrates out parameter uncertainty: \(\eta\) is drawn from its generative prior (reflecting the assumed item-quality distribution), while \(\beta_{j}\) is drawn from its streaming SMC posterior (reflecting accumulated evidence about judge-specific bias). Higher PLL (closer to zero) indicates better joint calibration of the item verdict, rater confusion, and LLM position-bias estimates. A difference of \(\Delta\) nats corresponds to a multiplicative factor of \(\exp(\Delta)\) in average predictive probability.
Ablation results on SummEval dataset are shown in Table 11.
I.2 Rater Sparsity and Expert–Crowd Separation
SummEval contains an imbalanced rater pool (\(3\) experts vs. \(5\) crowdworkers). We investigate how the number and composition of available human raters affect the unsupervised identification of their confusion signatures. Because no ground-truth \(C_{r}\) exists on real data, we assess recovery via (i) LOHO predictive accuracy, which is sensitive to misestimated confusion, and (ii) the posterior structural gap between expert and crowd confusion matrices.
Experimental setup.
From the full panel, we draw stratified subsamples while preserving the \(3\!:\!5\) expert–crowd ratio (rounded). BayesJudge is run with GPT-4o-mini fixed as the LLM judge. Table 12 details the panel configurations.
Evaluation protocol.
For each panel configuration:
- • 
Training: Run BayesJudge on the SummEval training stream (\(80\%\)) to obtain per-rater posterior confusion matrices \(\hat{C}_{r}\) and LLM bias \(\hat{\beta}_{j}\).
- • 
Test (LOHO): On the held-out test set (\(20\%\)), withhold one rater \(r^{*}\) and predict their labels from the remaining human observations plus LLM swap judgments. Report accuracy stratified by rater type (expert vs. crowd).
- • 
Structural gap: Compute the mean posterior diagonal mass \(\bar{d}_{\text{exp}}\) and \(\bar{d}_{\text{crowd}}\) for the two groups, and report their difference as a proxy for unsupervised separation quality.
Results
Figure 14 displays the posterior confusion matrices \(\hat{C}_{r}\) inferred on the full SummEval panel (\(3\) experts, \(5\) crowdworkers). Three structural patterns emerge. First, the experts (top row) exhibit diffuse posteriors: diagonal entries are modest (\(0.57\)–\(0.76\)) with substantial off-diagonal leakage, particularly on the tie row (e.g., expert_3 shows \(0.20\) mass on \(A\) and \(0.46\) on \(B\) when the true label is \(T\)). This reflects genuine quality disagreement among domain specialists. Second, the crowdworkers (bottom row) display concentrated, nearly identical patterns: the tie-diagonal dominates (\(0.44\)–\(0.54\)) while \(A\) and \(B\) accuracies remain low (\(0.34\)–\(0.42\)), suggesting a mechanical “when in doubt, call a tie” heuristic. Notably, turker_1 is an outlier with inverted \(A\)/\(B\) preferences (\(0.54\) on \(B\) when true is \(A\)), which BayesJudge flags without any metadata.
Figures 11–13 show the same inference under stratified subsamples. With only \(1\) expert and \(1\) crowdworker (Figure 11), the two posterior matrices are barely distinguishable: the expert signature is contaminated by the sparse data, and the crowd pattern has not yet stabilized. At \(1\) expert \(+\) \(3\) crowdworkers (Figure 12), the crowdworkers’ tie-concentration emerges, but the expert remains under-identified. Only at \(2\) experts \(+\) \(4\) crowdworkers (Figure 13)—close to the true \(3\!:\!5\) ratio—does the expert–crowd structural gap become visually salient: the experts retain diffuse off-diagonal mass while the crowdworkers lock onto the tie diagonal.
This progression validates two claims. First, BayesJudge’s unsupervised rater typing is not an artifact of panel size; it requires a minimal per-type sample (\(\geq 2\) per group) to stabilize Dirichlet posteriors. Second, the expert–crowd divide is qualitative rather than merely quantitative: it is not that experts are “better” (higher diagonal), but that they disagree in a structured way (diffuse confusion), whereas crowdworkers agree on a simple fallback heuristic (tie concentration). Majority vote conflates these qualitatively different noise patterns; BayesJudge separates them.
I.3 Multi-LLM Evaluator
To test whether BayesJudge generalizes beyond a single model family, we jointly evaluate three LLM judges on the SummEval stream: GPT-4o-mini, Claude-Haiku-4.5, and DeepSeek-V4-Flash, all queried at temperature \(0.0\) to isolate systematic position effects from sampling noise. Figure 15 plots the online posterior mean \(\hat{\beta}_{j}\) for each judge. The three models exhibit starkly heterogeneous bias profiles. DeepSeek-V4-Flash is effectively position-invariant, converging to \(\hat{\beta}\approx-0.11\) with a credible band that includes zero, indicating that its swap judgments are driven primarily by intrinsic item quality. GPT-4o-mini displays a moderate post-position preference (\(\hat{\beta}\approx-0.57\)). Most strikingly, Claude-Haiku-4.5 exhibits a strong and persistent post-position bias (\(\hat{\beta}\approx-2.35\)), meaning its verdicts are heavily influenced by which candidate is presented second. The shaded posterior credible regions contract monotonically for all three judges, confirming that the paired swap protocol furnishes sufficient antisymmetric evidence to identify and calibrate family-specific distortions in streaming settings. This heterogeneity is precisely why joint modeling matters: when judges with divergent bias structures are fused, their opposing presentation effects mutually cancel, yielding a more reliable item posterior than any single judge could provide alone. Table 13 shows the actual position bias ratios of the three models in the experimental results. It can be seen that BayesJudge’s swap-likelihood design effectively identifies the corresponding position bias types.
NeurIPS Paper Checklist
- 1. 
Claims
- Question: Do the main claims made in the abstract and introduction accurately reflect the paper’s contributions and scope?
- Answer: [Yes] .
- Justification: See the abstract and Section 1.
- Guidelines: 
  - • 
The answer [N/A] means that the abstract and introduction do not include the claims made in the paper.
  - • 
The abstract and/or introduction should clearly state the claims made, including the contributions made in the paper and important assumptions and limitations. A [No] or [N/A] answer to this question will not be perceived well by the reviewers.
  - • 
The claims made should match theoretical and experimental results, and reflect how much the results can be expected to generalize to other settings.
  - • 
It is fine to include aspirational goals as motivation as long as it is clear that these goals are not attained by the paper.
- 2. 
Limitations
- Question: Does the paper discuss the limitations of the work performed by the authors?
- Answer: [Yes] .
- Justification: See Section 6.
- Guidelines: 
  - • 
The answer [N/A] means that the paper has no limitation while the answer [No] means that the paper has limitations, but those are not discussed in the paper.
  - • 
The authors are encouraged to create a separate “Limitations” section in their paper.
  - • 
The paper should point out any strong assumptions and how robust the results are to violations of these assumptions (e.g., independence assumptions, noiseless settings, model well-specification, asymptotic approximations only holding locally). The authors should reflect on how these assumptions might be violated in practice and what the implications would be.
  - • 
The authors should reflect on the scope of the claims made, e.g., if the approach was only tested on a few datasets or with a few runs. In general, empirical results often depend on implicit assumptions, which should be articulated.
  - • 
The authors should reflect on the factors that influence the performance of the approach. For example, a facial recognition algorithm may perform poorly when image resolution is low or images are taken in low lighting. Or a speech-to-text system might not be used reliably to provide closed captions for online lectures because it fails to handle technical jargon.
  - • 
The authors should discuss the computational efficiency of the proposed algorithms and how they scale with dataset size.
  - • 
If applicable, the authors should discuss possible limitations of their approach to address problems of privacy and fairness.
  - • 
While the authors might fear that complete honesty about limitations might be used by reviewers as grounds for rejection, a worse outcome might be that reviewers discover limitations that aren’t acknowledged in the paper. The authors should use their best judgment and recognize that individual actions in favor of transparency play an important role in developing norms that preserve the integrity of the community. Reviewers will be specifically instructed to not penalize honesty concerning limitations.
- 3. 
Theory assumptions and proofs
- Question: For each theoretical result, does the paper provide the full set of assumptions and a complete (and correct) proof?
- Answer: [Yes] .
- Guidelines: 
  - • 
The answer [N/A] means that the paper does not include theoretical results.
  - • 
All the theorems, formulas, and proofs in the paper should be numbered and cross-referenced.
  - • 
All assumptions should be clearly stated or referenced in the statement of any theorems.
  - • 
The proofs can either appear in the main paper or the supplemental material, but if they appear in the supplemental material, the authors are encouraged to provide a short proof sketch to provide intuition.
  - • 
Inversely, any informal proof provided in the core of the paper should be complemented by formal proofs provided in appendix or supplemental material.
  - • 
Theorems and Lemmas that the proof relies upon should be properly referenced.
- 4. 
Experimental result reproducibility
- Question: Does the paper fully disclose all the information needed to reproduce the main experimental results of the paper to the extent that it affects the main claims and/or conclusions of the paper (regardless of whether the code and data are provided or not)?
- Answer: [Yes] .
- Justification: See the abstract for the code url.
- Guidelines: 
  - • 
The answer [N/A] means that the paper does not include experiments.
  - • 
If the paper includes experiments, a [No] answer to this question will not be perceived well by the reviewers: Making the paper reproducible is important, regardless of whether the code and data are provided or not.
  - • 
If the contribution is a dataset and/or model, the authors should describe the steps taken to make their results reproducible or verifiable.
  - • 
Depending on the contribution, reproducibility can be accomplished in various ways. For example, if the contribution is a novel architecture, describing the architecture fully might suffice, or if the contribution is a specific model and empirical evaluation, it may be necessary to either make it possible for others to replicate the model with the same dataset, or provide access to the model. In general. releasing code and data is often one good way to accomplish this, but reproducibility can also be provided via detailed instructions for how to replicate the results, access to a hosted model (e.g., in the case of a large language model), releasing of a model checkpoint, or other means that are appropriate to the research performed.
  - • 
While NeurIPS does not require releasing code, the conference does require all submissions to provide some reasonable avenue for reproducibility, which may depend on the nature of the contribution. For example 
    - (a) 
If the contribution is primarily a new algorithm, the paper should make it clear how to reproduce that algorithm.
    - (b) 
If the contribution is primarily a new model architecture, the paper should describe the architecture clearly and fully.
    - (c) 
If the contribution is a new model (e.g., a large language model), then there should either be a way to access this model for reproducing the results or a way to reproduce the model (e.g., with an open-source dataset or instructions for how to construct the dataset).
    - (d) 
We recognize that reproducibility may be tricky in some cases, in which case authors are welcome to describe the particular way they provide for reproducibility. In the case of closed-source models, it may be that access to the model is limited in some way (e.g., to registered users), but it should be possible for other researchers to have some path to reproducing or verifying the results.
- 5. 
Open access to data and code
- Question: Does the paper provide open access to the data and code, with sufficient instructions to faithfully reproduce the main experimental results, as described in supplemental material?
- Answer: [Yes] .
- Justification: See the abstract for the code url.
- Guidelines: 
  - • 
The answer [N/A] means that paper does not include experiments requiring code.
  - • 
Please see the NeurIPS code and data submission guidelines (https://neurips.cc/public/guides/CodeSubmissionPolicy) for more details.
  - • 
While we encourage the release of code and data, we understand that this might not be possible, so [No] is an acceptable answer. Papers cannot be rejected simply for not including code, unless this is central to the contribution (e.g., for a new open-source benchmark).
  - • 
The instructions should contain the exact command and environment needed to run to reproduce the results. See the NeurIPS code and data submission guidelines (https://neurips.cc/public/guides/CodeSubmissionPolicy) for more details.
  - • 
The authors should provide instructions on data access and preparation, including how to access the raw data, preprocessed data, intermediate data, and generated data, etc.
  - • 
The authors should provide scripts to reproduce all experimental results for the new proposed method and baselines. If only a subset of experiments are reproducible, they should state which ones are omitted from the script and why.
  - • 
At submission time, to preserve anonymity, the authors should release anonymized versions (if applicable).
  - • 
Providing as much information as possible in supplemental material (appended to the paper) is recommended, but including URLs to data and code is permitted.
- 6. 
Experimental setting/details
- Question: Does the paper specify all the training and test details (e.g., data splits, hyperparameters, how they were chosen, type of optimizer) necessary to understand the results?
- Answer: [Yes] .
- Guidelines: 
  - • 
The answer [N/A] means that the paper does not include experiments.
  - • 
The experimental setting should be presented in the core of the paper to a level of detail that is necessary to appreciate the results and make sense of them.
  - • 
The full details can be provided either with the code, in appendix, or as supplemental material.
- 7. 
Experiment statistical significance
- Question: Does the paper report error bars suitably and correctly defined or other appropriate information about the statistical significance of the experiments?
- Answer: [Yes] .
- Justification: See Section 5.
- Guidelines: 
  - • 
The answer [N/A] means that the paper does not include experiments.
  - • 
The authors should answer [Yes] if the results are accompanied by error bars, confidence intervals, or statistical significance tests, at least for the experiments that support the main claims of the paper.
  - • 
The factors of variability that the error bars are capturing should be clearly stated (for example, train/test split, initialization, random drawing of some parameter, or overall run with given experimental conditions).
  - • 
The method for calculating the error bars should be explained (closed form formula, call to a library function, bootstrap, etc.)
  - • 
The assumptions made should be given (e.g., Normally distributed errors).
  - • 
It should be clear whether the error bar is the standard deviation or the standard error of the mean.
  - • 
It is OK to report 1-sigma error bars, but one should state it. The authors should preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis of Normality of errors is not verified.
  - • 
For asymmetric distributions, the authors should be careful not to show in tables or figures symmetric error bars that would yield results that are out of range (e.g., negative error rates).
  - • 
If error bars are reported in tables or plots, the authors should explain in the text how they were calculated and reference the corresponding figures or tables in the text.
- 8. 
Experiments compute resources
- Question: For each experiment, does the paper provide sufficient information on the computer resources (type of compute workers, memory, time of execution) needed to reproduce the experiments?
- Answer: [Yes] .
- Justification: See Appendix D.
- Guidelines: 
  - • 
The answer [N/A] means that the paper does not include experiments.
  - • 
The paper should indicate the type of compute workers CPU or GPU, internal cluster, or cloud provider, including relevant memory and storage.
  - • 
The paper should provide the amount of compute required for each of the individual experimental runs as well as estimate the total compute.
  - • 
The paper should disclose whether the full research project required more compute than the experiments reported in the paper (e.g., preliminary or failed experiments that didn’t make it into the paper).
- 9. 
Code of ethics
- Question: Does the research conducted in the paper conform, in every respect, with the NeurIPS Code of Ethics https://neurips.cc/public/EthicsGuidelines?
- Answer: [Yes] .
- Justification: See Section 6.
- Guidelines: 
  - • 
The answer [N/A] means that the authors have not reviewed the NeurIPS Code of Ethics.
  - • 
If the authors answer [No] , they should explain the special circumstances that require a deviation from the Code of Ethics.
  - • 
The authors should make sure to preserve anonymity (e.g., if there is a special consideration due to laws or regulations in their jurisdiction).
- 10. 
Broader impacts
- Question: Does the paper discuss both potential positive societal impacts and negative societal impacts of the work performed?
- Answer: [Yes] .
- Justification: Our work may affect the human-LLM evaluation process.
- Guidelines: 
  - • 
The answer [N/A] means that there is no societal impact of the work performed.
  - • 
If the authors answer [N/A] or [No] , they should explain why their work has no societal impact or why the paper does not address societal impact.
  - • 
Examples of negative societal impacts include potential malicious or unintended uses (e.g., disinformation, generating fake profiles, surveillance), fairness considerations (e.g., deployment of technologies that could make decisions that unfairly impact specific groups), privacy considerations, and security considerations.
  - • 
The conference expects that many papers will be foundational research and not tied to particular applications, let alone deployments. However, if there is a direct path to any negative applications, the authors should point it out. For example, it is legitimate to point out that an improvement in the quality of generative models could be used to generate Deepfakes for disinformation. On the other hand, it is not needed to point out that a generic algorithm for optimizing neural networks could enable people to tra
