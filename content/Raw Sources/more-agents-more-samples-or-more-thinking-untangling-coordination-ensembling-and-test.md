---
title: "More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs"
type: "raw-source"
url: "https://arxiv.org/html/2611.17610v1"
author: "Pace"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-11-29T00:01:48Z"
created: "2026-11-29T00:01:48Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** Pace  
> **Title:** More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2611.17610v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test|Source note]]
Themes: [[Evals and agent quality]], [[Agent design patterns]]
Why it was archived: How do teams measure whether multi-agent coordination adds anything beyond sampling and compute, i.e. how task decomposability and baseline strength decide when multi-agent complexity pays?

## Archived text

More Agents, More Samples, or More Thinking?

Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs

Abstract

Evaluations of multi-agent language models often compare communicating architectures against a single greedy pass. This practice confounds coordination with sample multiplicity and inference compute. We synthesize nine primary empirical evaluations comprising 516 unique multi-agent configurations organized along a resource vector \(\mathbf{R}\) with six dimensions and a baseline ladder with four categories. Against baselines with a single pass (Category A), multi-agent accuracy differences are negative overall and near zero when omitting the largest contributing study. When evaluated against baselines matched on sample count (Category B) or resource budget (Category C), multi-agent systems average \(-0.042\) in accuracy, and multilevel random effects modeling on the log odds scale remains negative across sensitivity checks. Multi-agent accuracy equals or falls below the baseline in 74% of these comparable contrasts, and study means are nonpositive in almost all evaluated studies. Across studies reporting both baselines, moving from a greedy pass to a sampled baseline shifts accuracy differences by \(-0.038\) on average. Because communication adds no information when agents share identical evidence, positive returns require partitioned evidence, external verification, or error diversity across models. We provide a reviewer checklist and accounting utilities.

Keywords: Quantitative Evidence Synthesis, Multi-Agent Systems, Test-Time Compute, Self-Consistency, Ensembling, Resource Accounting, Evaluation Methodology.

1 Introduction

Multi-agent architectures are applied to language models for reasoning and code generation [1, 2]. Frameworks allow multiple model instances to debate or decompose problems through communication [3, 4, 5].

Evaluating multi-agent systems without compute parity obscures whether gains stem from coordination or inference budget. When a topology of \(N\) agents communicates across \(T\) rounds, it consumes roughly \(N\cdot T\) times the test tokens and inference cost of a greedy baseline, which confounds communication with compute scaling. Because repeated sampling, majority voting, and longer reasoning traces improve accuracy without communication between models [6, 7, 8], isolating the effect of coordination requires holding inference compute constant.

Studies that control or audit inference budgets reach different conclusions depending on which resource is held constant and what task structure is evaluated. Holding thinking tokens constant on multihop question answering allows a single agent to match or exceed multi-agent debate across nonvacuous token budgets [9]. In tool use environments, Kim et al. [10] observe that multi-agent gains depend on task decomposability and saturate once baseline single-agent accuracy reaches \(45\%\). Comparing multi-agent graphs against greedy chain-of-thought shows differences of \(\bar{\Delta}=-0.007\) at a median cost of \(8.1\times\) (\(27.1\times\) mean) [11]. Against the row for self-consistency with five samples of the same paper the mean difference is \(-0.041\) (Section 5). Conversely, at comparable compute read off Pareto fronts on MMLU-Pro, multi-agent debate and mixture-of-agents outperform self-consistency by \(+1.3\) and \(+2.7\) percentage points [12], which yields positive accuracy differences on that multiple choice benchmark at those compute levels. In comparisons matched on agent count, majority voting over five samples without communication matches or outperforms debate [13].

Figure 1 organizes single-agent baselines into a hierarchy of four categories, distinguishing unconstrained comparisons from budget-matched evaluations. We extract 516 unique multi-agent configurations (from 531 raw extracted table rows) across 9 studies and organize them through the resource vector \(\mathbf{R}\) across six dimensions (Equation 11). We make five contributions:

- 1. 

A resource accounting framework with six dimensions. We formalize the Parity-Aware Compute Evaluation (PACE) protocol through resource vector \(\mathbf{R}\) (Equation 11), recording thinking tokens, total tokens, monetary cost, execution latency, sample count, and tool scaffolding (Section 4).

- 2. 

Formal results on information, bias and conformity. We show that communication adds no information when evidence is redundant (Proposition 3.1), quantify the bias of baselines with a single pass, the variance inflation of correlated votes and the quadratic growth of echoed context (Proposition 3.2), and give a threshold on baseline accuracy above which a model with two transition rates of conformity predicts that communication lowers per-agent accuracy (Proposition 3.3). These are stylized models with stated assumptions.

- 3. 

Empirical synthesis and multilevel modeling. Across 9 studies the contrast mean is \(-0.032\) against baselines with a single pass and \(-0.042\) against baselines matched on sample count or budget (Table 2). The multi-agent system’s accuracy equals or falls below its baseline’s in 74% of the 474 comparable contrasts (76% of the 360 against sampled baselines). The study mean is nonpositive in 8 of 9 studies with sampled or equal compute baselines, and in the 5 studies reporting both baselines the sampling gap is negative in every study (\(-0.038\) weighted equally by study). In an exploratory REML model with three levels across combined Category B/C (8 studies, 474 contrasts), pooled log odds remain negative (\(\hat{\beta}=-0.195\), CR2 95% CI [\(-0.320\), \(-0.070\)]; \(-0.145\) without Zhang et al.), while in unconstrained agent count comparisons majority voting without communication matches or outperforms debate (Section 5).

- 4. 

Audit across two baselines and threshold analysis. We tabulate Jwalapuram et al. against greedy chain-of-thought (\(\bar{\Delta}=-0.007\)) and against the row for self-consistency with five samples of their Table 4 (\(\bar{\Delta}=-0.041\)). The extracted evidence suggests that reported capability thresholds depend on task structure rather than reflecting a universal ceiling (Section 5, Section 5.6).

- 5. 

A reviewer checklist with six items and evaluation utilities. We provide a reviewer checklist for benchmark reporting alongside open evaluation utilities for test-time resource accounting (Section 6).

We treat inferential pooling as exploratory. Five initial studies were identified during preliminary exploration to span different resource dimensions, followed by screening seven candidate papers against written criteria (four included, three excluded). Because contrasts within studies share baselines and matching condition coincides with individual studies, cluster-robust intervals reflect limited study clusters. We prioritize descriptive synthesis across configuration, benchmark, and study levels, alongside sensitivity checks over item correlation \(\varphi\), omitting one study at a time, and block-diagonal correlated sampling covariance (Section 5).

2 Related Work

Prior multi-agent frameworks report gains over single models on reasoning, coding, and benchmark deduction [14, 3, 4, 5], with scaling in agent count popularized by Li et al. [15], who observed that independent sampling and majority voting alone (“Agent Forest”) scale performance with the number of agents; our synthesis tests whether inter-agent communication provides gains beyond this sample multiplicity. In most of these evaluations, however, the single-agent baseline is a single greedy pass, which confounds architectural communication with the accuracy gains known to come from repeated sampling and extended test-time reasoning [6, 7, 8]. Isolating the effect of coordination requires holding inference compute constant and measuring the sampling gap against compute-matched baselines.

Controlled audits challenge unconditional multi-agent superiority. When budgets are matched on thinking tokens, a single agent matches or outperforms debate across reasoning benchmarks [9]. Evaluating 260 configurations that use tools across six benchmarks in Nature Machine Intelligence, Kim et al. [10] report that multi-agent gains diminish as baseline model competence rises, turning negative beyond a \(\sim 45\%\) threshold. Ferreira et al. [16] evaluate 23 models across eleven vendor families with 5,500 runs with generation-budget matching, finding that debate often ties or trails majority voting once generation budgets are matched. Bertalanič and Fortuna [17] observe that multi-agent consensus consumes 2.1–3.4\(\times\) more tokens than self-correction without improving accuracy, while nominal agent scaling exhibits coordination degradation analogous to the Ringelmann effect [18]. In shared-context token budgeting, Nguyen et al. [19] observe that self-consistency matches or outperforms deployed debate in 93% of window-matched settings, and Ann et al. [20] identify an interaction tax under matched budgets on verifier-scored tasks.

Matching definitions diverge across papers: some audits equate internal scratchpad tokens while ignoring prompt inflation; others match iteration counts or monitor monetary API spend [11, 12]. At comparable compute read off Pareto fronts on MMLU-Pro, Wunderlich et al. [12] observe that debate and mixture-of-agents outperform self-consistency by \(+1.3\) and \(+2.7\) percentage points, reporting positive accuracy differences on dense multiple choice items under matched compute. A system matched on token count can remain unmatched on execution latency or financial cost. Recent benchmarking efforts such as the Holistic Agent Leaderboard [21] emphasize standardized multidimensional evaluation. The resource vector \(\mathbf{R}\) with six dimensions formalizes these reporting distinctions (Section 4).

Kapoor et al. [22] argue that agent evaluations must be cost-controlled and report, on a code-generation benchmark, that simple baselines can match complex agent architectures at lower cost. Wang et al. [23] likewise compare multi-agent debate with self-consistency under token budgets. The resource vector \(\mathbf{R}\) with six dimensions formalizes these cost-aware principles into a standardized accounting framework that we apply across primary studies.

Closest prior empirical work compares debate-style systems with single-agent and self-consistency baselines on sets of benchmarks. Smit et al. [24], Zhang et al. [25], and Yang et al. [26] differ in what they hold fixed. Yang et al. give self-consistency, refinement, and debate the same maximum of 16 samples. Smit et al. report the best and the median score over hyperparameter configurations, whereas the tables of Zhang et al. do not report matched tokens or cost. In our extraction of their tables, debate-based systems are ahead of the sampled baseline in a minority of contrasts (19% for Zhang et al., 17% for Yang et al., 21% for Smit et al.; Section 5). To our knowledge none of these papers places its results beside studies with other matching conditions (thinking tokens, iterations, cost, agent count) in one resource-accounting framework, or compares the same multi-agent systems against greedy and sampled baselines across studies. That placement is what we add.

Statistical comparisons of classifiers [27] and error bar practices for LLM evaluations [28] address variance within a benchmark, but not synthesis across papers. Dependent effect sizes within a study are handled by multilevel models [29, 30] with robust variance estimation [31, 32]. Raw accuracy differences are bounded and ceiling compressed [33], which motivates our log odds scale.

Task decomposability governs multi-agent returns. On MASBENCH, orchestrator architectures achieve gains on parallel tasks, but fail on ordered sequential deduction where a single chain of thought scores higher [34]. Routing topology also affects token efficiency under partial observability [35]. Zhu et al. [36] report that while unguided homogeneous debate often underperforms simple majority voting, confidence-weighted aggregation and diverse initializations outperform both vanilla debate and majority voting across six reasoning QA benchmarks. Framing debate as a collaborative nonzero-sum game with supportive critique oriented toward a downstream judge improves error detection and oversight accuracy at matched token budgets [37]. While recent surveys review agent benchmarks [38], prior work does not synthesize effect sizes across distinct matching conditions and baseline sampling strategies. We analyze paired contrasts extracted from primary empirical tables across the literature.

Single-agent baselines and aggregation.

Wang et al. [39] find that a single agent with strong prompts almost matches the best discussion approach on a wide range of reasoning tasks, and that multi-agent discussion is better only when the prompt contains no demonstration. This is an early baseline-strength result for discussion. Yang et al. [40] note that most multi-agent frameworks aggregate by majority vote, which is brittle when agents share correlated biases, and propose an evidence-structured adjudicator. Correlated answers are the case that Proposition 3.2(2) describes through the effective number of independent answers.

Reproducibility standards and noise floors.

Pattnayak and Bhatia [41] audit 55 LLM pipeline papers published from 2022 to 2025 for evaluation artifacts and report that randomness controls are missing in 75% and intermediate execution traces in 61% of them. Their coding concerns artifact availability, whereas the audit here concerns baseline strength. Masters et al. [42] propose rollout cards, which preserve the rollout record behind a reported score together with the reporting rules and drops manifests used to compute it, and document reporting-rule differences in cost and token accounting. The PACE resource vector can be written as a compute block in a card’s annotation namespace and reporting-rule registry (pace report --export-rollout-card, with an example in Appendix D). Kaliyev and Maryanskyy [43] propose a paired noise-floor protocol for coordination gains. On one model and one benchmark they find paired gaps between configuration-equivalent protocols that range from \(-3\) to \(+18\) percentage points across two seeds of 100 trials. A noise floor of this kind and a baseline-strength audit address different threats: the first asks how large a difference must be to exceed run-to-run variation, and the second asks whether the baseline received comparable compute.

3 Conceptual Framework: Budget Allocation and Baseline Categories

This section formulates a budget accounting model, defines the constrained single-agent frontier, and formalizes empirical baseline categories evaluated across the literature.

3.1 Context Crowding and the Data Processing Bound

Tran and Kiela [9] invoke an information-theoretic bound rooted in the Data Processing Inequality: given a fixed budget of thinking tokens and uncorrupted context retention, passing intermediate reasoning traces through an inter-agent communication channel cannot increase mutual information with the target solution relative to allocating all tokens directly to internal single-agent thinking. In empirical evaluation, this bound operates under two specific conditions: (i) the total reasoning-token budget is held constant, and (ii) the single agent’s reasoning capacity does not degrade over longer contexts. When single-agent reasoning suffers context fragmentation, or when tasks require partitioned contexts, parallel external tools, or sandboxed execution, multi-agent topologies can circumvent this constraint. Rather than relying on asymptotic information bounds, we model the operational trade-off directly through scaffolding overhead and context crowding.

3.2 Token Dilution and Scaffolding Overhead

Context echoing reduces the token budget available for reasoning. When \(K\) agents communicate across \(T\) rounds under a global ceiling of \(B\) tokens, conversational scaffolding consumes a growing share of the available budget (Equation 1). System prompts, role headers, and message histories accumulate across rounds as dialogue histories are echoed:

A single agent has \(K=T=1\) and a single scaffold cost \(C_{0}\), yielding \(B^{\text{SAS}}_{\text{eff}}=\max(0,B-C_{0})\). As \(K\) and \(T\) increase, effective reasoning tokens per agent call diminish. When question answering is matched on thinking tokens, single agents use this larger per-call budget to match or exceed multi-agent debate across nonvacuous token budgets [9]. At small token allocations (e.g., 100 tokens), both single-agent and multi-agent systems produce truncated reasoning chains, rendering early accuracy differences uninformative.

3.3 Additive Decomposition: The Constrained Frontier and Baseline Strengthening

Because a resource vector with six dimensions \(\mathbf{R}=(R_{\text{reason}},R_{\text{token}},R_{\text{cost}},R_{\text{lat}},R_{\text{sample}},R_{\text{sys}})\) lacks a natural total order, an unconstrained function over \(\mathbf{R}\) is ill-posed. We therefore define the single-agent frontier relative to a declared resource budget \(\mathcal{B}\subseteq\mathbb{R}_{+}^{6}\):

where \(\Pi_{\text{SA}}\) is the space of single-agent policies evaluated on task \(t\) with model \(m\). While the theoretical frontier \(f(\mathcal{B})\) is generally unobserved, empirical evaluations deploy specific baseline policies \(\pi_{\text{baseline}}\in\Pi_{\text{SA}}\) (such as \(k\)-sample self-consistency or extended thinking).

To avoid selection bias and winner’s curse from taking suprema over unequally tuned multi-agent architectures, we define the pairwise coordination delta between a communicating architecture \(\pi_{\text{comm}}\) and a noncommunicating baseline \(\pi_{\text{indep}}\) under declared budget constraint \(\mathcal{B}\):

subject to \((1-\epsilon)\mathcal{B}\preceq\mathbb{E}[\mathbf{R}(\pi_{\text{comm}})]\preceq\mathcal{B}\) and \((1-\epsilon)\mathcal{B}\preceq\mathbb{E}[\mathbf{R}(\pi_{\text{indep}})]\preceq\mathcal{B}\) for a declared tolerance \(\epsilon\in[0,0.10]\). Enforcing this lower tolerance bound ensures that both systems operate at equivalent compute, which prevents trivial comparisons where a communicating architecture uses only a fraction of \(\mathcal{B}\) against a baseline saturated at \(\mathcal{B}\).

When a multi-agent system \(A\) with budget \(\mathcal{B}_{A}\) is compared with a greedy single-agent baseline \(B_{0}\) under budget \(\mathcal{B}_{0}\prec\mathcal{B}_{A}\), the observed raw accuracy delta decomposes through an accounting identity:

This decomposition represents an accounting identity rather than causal identification. The left-hand side is the contrast against a baseline with a single pass (Category A). The first term on the right, \(p_{A}-f(\mathcal{B}_{A})\), represents performance relative to the budget-matched frontier. In practice, empirical evaluations substitute an observed sampled baseline \(p_{\text{sampled}}\) (Category B).

The sampling gap is defined as the Category B delta minus the Category A delta:

Because the multi-agent performance term \(p_{A}\) cancels algebraically, \(\Delta_{\text{gap}}\) contains no multi-agent information; it serves as a mathematical sanity check showing that apparent multi-agent gains diminish because the single-agent baseline is strengthened by repeated sampling (\(p_{\text{sampled}}>p_{B_{0}}\)). The primary headline result is therefore the accuracy difference against the sampled baseline itself, reported alongside inference cost (Table 2, Figure 7). When the baseline’s expenditure satisfies \((1-\epsilon)\mathcal{B}_{A}\preceq\mathbf{R}_{\text{baseline}}\preceq\mathcal{B}_{A}\), \(p_{A}-p_{\text{baseline}}\) upper-bounds the coordination effect whenever \(f(\mathcal{B}_{A})\geq p_{\text{baseline}}\). If \(f(\mathcal{B}_{A})\geq p_{A}\), the coordination effect is nonpositive. Figure 2 illustrates Eqs. (4)–(5) on the 14 model and benchmark pairs of Choi et al. [13]: single-agent greedy accuracy averages \(0.670\), five-sample majority voting reaches \(0.747\) (a \(+0.076\) sampling effect), and decentralized debate (\(T=2\), \(N=5\)) reaches \(0.715\), leaving a residual of \(-0.031\) relative to majority voting that serves as an upper bound on the coordination effect (versus an apparent \(+0.045\) gain over greedy decoding).

3.4 Information Partition and Contextual Redundancy

The decomposition above is silent on when communication could add information. Let \(Y\) be the target, \(X_{\mathrm{shared}}\) the context every agent receives, and \(X_{1},\dots,X_{M}\) the parts of the evidence that only agent \(1,\dots,M\) receives. A message is a randomized function of its sender’s evidence, \(X_{\mathrm{shared}}\) and earlier messages, and the final answer is a function of the \(T\)-round transcript \(\mathcal{H}^{(T)}\) and independent randomness.

Proposition 3.1 (No information gain under redundancy).

If \(\operatorname{I}(Y;X_{1},\dots,X_{M}\mid X_{\mathrm{shared}})=0\), then for every communication protocol the transcript satisfies \(\operatorname{I}(Y;\mathcal{H}^{(T)}\mid X_{\mathrm{shared}})=0\), so the Bayes-optimal accuracy of a readout of the transcript equals that of a readout of \(X_{\mathrm{shared}}\) alone.

Proof. The transcript \(\mathcal{H}^{(T)}\) is a function of \((X_{\mathrm{shared}},X_{1},\dots,X_{M})\) and randomness independent of \(Y\). Conditioning on \(X_{\mathrm{shared}}\), the data processing inequality gives \(\operatorname{I}(Y;\mathcal{H}^{(T)}\mid X_{\mathrm{shared}})\leq\operatorname{I}(Y;X_{1},\dots,X_{M}\mid X_{\mathrm{shared}})=0\). \(\square\)

The proposition concerns information, not computation. A bounded model improves with extra computation on \(X_{\mathrm{shared}}\) alone (more samples, longer chains, deliberation), and communication is one way to spend that computation, so the proposition implies no inequality between debate and self-consistency at equal tokens. That inequality is an empirical question, which we state as a testable form of the principle.

Two consequences are testable. First, with a single shared prompt, as in MMLU-Pro, Equation 6 can be tested by comparing debate with the self-consistency frontier at measured tokens, and a violation would show that communication uses tokens more efficiently than sampling. Second, when evidence is partitioned so that every single view favors a wrong answer and only the pooled evidence favors the right one, independent voting cannot recover it, and the premium of communication measures how well agents pool the partition. This is the hidden-profile design of Stasser and Titus [44], and a synthetic task built on it can be used to check whether an evaluation detects such a premium. The task generator is released with the code (pace hidden-profile; see Appendix D).

Two formal results.

The next two propositions apply textbook results to the confounds that the baseline ladder is meant to remove: Condorcet’s jury theorem [45], its extension to correlated votes [46], Kish’s design effect [47], and a two-state Markov chain. The contribution is the application of these results to multi-agent evaluation, not the results themselves. Both propositions are statements about stylized models with the assumptions listed in them; proofs are in Section A.2. Throughout, \(p_{1}\) is the accuracy of a single random draw at the sampling temperature. Greedy decoding is not a random draw at \(p_{1}\), so the accuracy of a Category A baseline can lie above or below \(p_{1}\), and Proposition 3.2(1) compares a vote with a single sampled draw.

Proposition 3.2 (Category A bias, correlated-vote variance inflation, and scaffolding dilution).

(1) Category A bias. Let an agent answer a binary item correctly with probability \(p_{1}\) on each independent draw, and let \(K\geq 3\) be odd. The plurality-vote accuracy \(p_{\mathrm{SC}}(K)=\Pr[\mathrm{Bin}(K,p_{1})>K/2]\) satisfies \(p_{\mathrm{SC}}(K)\geq 1-\exp\!\big(-2K(p_{1}-\tfrac{1}{2})^{2}\big)\) for \(p_{1}>\tfrac{1}{2}\), and

(2) Variance inflation. If \(K\) answers have common mean, variance \(\sigma^{2}\) and pairwise correlation \(\rho_{\mathrm{peer}}\in[0,1]\), then \(\operatorname{Var}(\bar{Z})=\frac{\sigma^{2}}{K}\big[1+(K-1)\rho_{\mathrm{peer}}\big]\), so the effective number of independent answers is \(K_{\mathrm{eff}}=K/\big(1+(K-1)\rho_{\mathrm{peer}}\big)\leq K\), with equality only if \(\rho_{\mathrm{peer}}=0\). (3) Scaffolding accumulation. In a protocol in which every call carries a fixed scaffold of \(c_{0}\) tokens and, in round \(t\), each of \(K\) agents reads all \(K\) messages (mean length \(\bar{\ell}\)) of each earlier round, the scaffold tokens over \(T\) rounds are

and under a total budget \(B\) the thinking allowance per call is \(b(K,T)=\big(B-C_{\mathrm{tot}}(K,T)\big)/(KT)=B/(KT)-c_{0}-\tfrac{1}{2}K(T-1)\bar{\ell}\), which decreases in \(K\) and \(T\). For any nondecreasing accuracy-versus-budget curve \(\mu\), per-call accuracy is at most \(\mu\big(B/(KT)-c_{0}\big)\).

Part (1) says that a greedy single pass is a biased baseline against any system that aggregates several draws, whenever single-draw accuracy exceeds one half on the item; the sign reverses on items the model usually gets wrong, so the bias in a benchmark average depends on the item mix. Part (2) holds for any aggregation of correlated answers. Part (3) is an accounting identity for the full-history protocol; protocols that pass only the last round’s messages grow linearly in \(T\) instead.

Proposition 3.3 (Conformity-to-truth threshold).

Consider \(K\) agents whose answers to an item are correct or incorrect, and suppose each round of communication acts on every agent through two constant transition probabilities, independent of how many peers are correct: an incorrect agent becomes correct with probability \(\tau_{i\to c}\) and a correct agent becomes incorrect with probability \(\tau_{c\to i}\), where \(\tau_{i\to c}+\tau_{c\to i}>0\). Let \(p_{t}\) be the expected per-agent accuracy before round \(t\). Then

and \(\Delta_{\mathrm{round}}(p_{1})&lt;0\) if and only if

Moreover \(p_{t}-p^{*}=(1-\tau_{i\to c}-\tau_{c\to i})^{t-1}(p_{1}-p^{*})\), so \(|p_{t}-p^{*}|\leq|p_{1}-p^{*}|\) for every \(t\) (the rate \(|1-\tau_{i\to c}-\tau_{c\to i}|\) is at most one). In particular, if \(p_{1}>p^{*}\) then \(p_{t}\leq p_{1}\) for every \(t\), and if \(p_{1}&lt;p^{*}\) then \(p_{t}\geq p_{1}\).

The model is simple: real transition rates depend on how many peers are right and on the item, and the theorem is a condition for the mean-field case, not a measurement. Both rates can be estimated from transcripts, as \(\hat{\tau}_{i\to c}=\#(\text{wrong}\to\text{right})/\#\text{wrong}\) in round one and \(\hat{\tau}_{c\to i}=\#(\text{right}\to\text{wrong})/\#\text{right}\), which makes the threshold testable on debate transcripts (pace dynamics computes these quantities from debate logs; see Appendix D).

Routes to a positive coordination return.

Within the model, communication raises accuracy exactly when \(\kappa>p_{1}/(1-p_{1})\). The model suggests three routes by which this can happen, and we do not claim that they are exhaustive. (I) Information partitioning. If agents hold different evidence, the transition rates are not constant: an agent that cannot answer from its own view can become correct only by receiving information. By Fano’s inequality, the error probability of an agent that knows only \((X_{\mathrm{shared}},X_{i})\) is at least \(\big(\operatorname{H}(Y\mid X_{\mathrm{shared}},X_{i})-1\big)/\log_{2}|\mathcal{Y}|\), which is positive when the conditional entropy exceeds one bit; pooled evidence can remove this bound, which is why \(\operatorname{I}(Y;X_{j}\mid X_{\mathrm{shared}},X_{i})>0\) is necessary for an information gain. (II) Asymmetric verification. A verifier \(V\) that accepts a proposed change with probability \(1-\epsilon_{\mathrm{FN}}\) if the new answer is correct and \(\epsilon_{\mathrm{FP}}\) if it is wrong replaces \((\tau_{i\to c},\tau_{c\to i})\) by \(\big(\tau_{i\to c}(1-\epsilon_{\mathrm{FN}}),\,\tau_{c\to i}\,\epsilon_{\mathrm{FP}}\big)\), so the gain is positive when \(\epsilon_{\mathrm{FP}}&lt;\kappa\,\frac{1-p_{1}}{p_{1}}(1-\epsilon_{\mathrm{FN}})\); as \(\epsilon_{\mathrm{FP}}\to 0\), \(p^{*}\to 1\). Verification of this kind is a tool or environment call and is counted in \(R_{\mathrm{sys}}\). (III) Cross-model error decorrelation. By Proposition 3.2(2), \(K_{\mathrm{eff}}\) decreases in \(\rho_{\mathrm{peer}}\), so a heterogeneous panel with \(\rho_{\mathrm{het}}&lt;\rho_{\mathrm{hom}}\) aggregates more independent evidence at the same \(K\); this acts on the aggregation side and does not by itself change \(\kappa\).

3.5 Four-Category Baseline Taxonomy

To prevent conflating sample multiplicity with compute control, we organize empirical comparisons into four baseline categories:

- 1. 

Category A (Greedy Single-Pass Baselines): Multi-agent architectures are compared against a single forward pass (\(N=1,T=1\)). This comparison provides baseline performance but confounds coordination with sample count and test-time token expenditure.

- 2. 

Category B (Sample-Matched Baselines): The number of generation trajectories is matched (\(k=N\)), such as in \(k\)-sample self-consistency with majority voting. Total tokens, latency, and monetary costs remain unconstrained. This category evaluates whether communication provides advantages beyond independent sample multiplicity.

- 3. 

Category C (Resource-Matched Baselines): A declared resource constraint is held equal between conditions, such as matched thinking tokens (\(R_{\text{reason}}^{\text{MAS}}=R_{\text{reason}}^{\text{SAS}}\)), matched sample or iteration ceilings (\(R_{\text{sample}}^{\text{MAS}}=R_{\text{sample}}^{\text{SAS}}\)), or matched monetary budgets (\(R_{\text{cost}}^{\text{MAS}}=R_{\text{cost}}^{\text{SAS}}\)).

- 4. 

Category D (Pareto Frontier Sweeps): Accuracy is evaluated against inference expenditure across a parametric sweep of configurations, tracing empirical accuracy–cost or accuracy–latency frontiers (e.g., Wunderlich et al. [12]).

Comparing multi-agent teams against greedy single-agent baselines mixes two phenomena: variance reduction from drawing multiple stochastic trajectories, and coordination through communication. Under token matching or iteration controls (Category C), the comparison holds compute constant, isolating coordination efficiency. Under matching on agent count (Category B), the comparison reflects unconstrained sample multiplicity, where majority voting over independent samples matches or exceeds debate without communication overhead [13, 15].

4 The Parity-Aware Compute Evaluation (PACE) Protocol and the Resource Vector \(\mathbf{R}\)

A comparison between a multi-agent system (MAS) and a single-agent system (SAS) requires disclosing the compute resources being equated. Rather than reducing compute to a single scalar, we formalize the resource vector with six dimensions:

where each component measures a distinct test-time compute constraint:

- 1. 

\(R_{\text{reason}}\) (Thinking Tokens): Tokens generated inside reasoning or scratchpad blocks across all calls.

- 2. 

\(R_{\text{token}}\) (Total Tokens): Cumulative input, output, prompt, and scaffold tokens across all calls and rounds.

- 3. 

\(R_{\text{cost}}\) (Monetary Cost): Total financial expenditure based on published API pricing or normalized FLOPs.

- 4. 

\(R_{\text{lat}}\) (Execution Latency): Serialized execution time, accounting for network synchronization and delays across interaction rounds.

- 5. 

\(R_{\text{sample}}\) (Sample / Instance Count): Total number of model forward passes drawn and aggregated.

- 6. 

\(R_{\text{sys}}\) (System Scaffolding & Tools): Invocations of external compilers, retrieval engines, bash tools, and system prompt overhead.

For any empirical comparison, each dimension of \(\mathbf{R}\) is assigned one of four verification states:

- • 

Strictly Controlled: Identical budget enforced between MAS and SAS (e.g., Tran & Kiela thinking tokens).

- • 

Approximately Matched: Controlled within bounded thresholds (e.g., Kim et al. maximum iterations; Wunderlich et al. compute budget sweeps).

- • 

Unmatched (Measured): Audited and reported, but allowed to diverge (e.g., Jwalapuram et al. dollar costs).

- • 

Unreported (Omitted): Omitted from the evaluation, creating an uncontrolled confound.

Figure 4 classifies each dimension of \(\mathbf{R}\) for the nine studies; these states reflect our coding of what each paper controls, not a quantity the papers report directly.

Reporting requirements.

For each comparison, researchers should report (i) the verification state of each dimension in \(\mathbf{R}\), (ii) the single-agent baseline’s strategy for matching compute (for example self-consistency with the same number of samples), (iii) the number of evaluation items, and (iv) binary outcomes for each item or paired statistics so that paired variance can be computed. Section 6 turns these into a reviewer checklist.

5 Empirical Synthesis of Extracted Contrasts

5.1 Evidence base and extraction

We extracted results from the primary tables of nine studies. The five initial studies are Tran and Kiela [9] (Table 1), Choi et al. [13] (Table 1), Kim et al. [10] (Table 16 of the arXiv version), Jwalapuram et al. [11] (Table 4 and Appendix Table 6), and Wunderlich et al. [12] (accuracies stated in Section 4). Tables were parsed from source PDFs with pdftotext and inspected against rendered pages. We synthesize 9 primary empirical studies comprising 516 unique multi-agent configurations across 531 raw extracted table rows (Table 1). From the five initial studies (252 raw extracted rows), excluding 14 majority-voting baseline rows in Choi et al. and 1 self-consistency baseline row in Wunderlich et al. yields 237 unique multi-agent configurations spanning thinking tokens, iteration limits, monetary cost, agent counts, and Pareto compute sweeps. Seven additional candidate papers suggested during preliminary review were then screened against written eligibility criteria requiring paired tabular multi-agent and single-agent accuracy on identical benchmark splits with objective scoring (Appendix C). Three were excluded (including Wang et al. [23], which reports token-budget curves only in plots), and four met all criteria: Ke et al. [34] (29 configurations), Yang et al. [26] (42), Zhang et al. [25] (180), and Smit et al. [24] (28), totaling 279 configurations. This screening is not a systematic literature search, and this paper makes no claim of completeness. Sample sizes come from source appendices where stated. The MuSiQue 4-hop test size is the official dev split (\(N=405\)), FRAMES (\(N=824\)) uses the published benchmark size, and SMFR (\(N=588\)) comes from Appendix Table 6 of Jwalapuram et al.

Evidence flow and audit.

As summarized in Figure 5, the five initial studies were chosen without a systematic search protocol to span different compute dimensions, after which seven candidate papers were screened against written eligibility criteria (Appendix C), yielding four included studies and three exclusions. Combined, the 9 studies provide 516 unique multi-agent configurations across 531 raw table rows; Table 2 gives the split by baseline category. Tran and Kiela matched thinking tokens, Kim et al. matched iterations, and Yang et al. matched generations (16 samples); the other added studies compare multi-agent graphs against self-consistency without verified budget equality. Values were extracted from primary source tables and verified through programmatic PDF concordance checks (336 of 336 table values verified cell-by-cell for Tran & Kiela; page-level value checks across studies) and a stratified 40-contrast audit (evidence/spot_check_ledger.md, four to five contrasts per study across all nine studies) against the rendered primary tables, with zero numerical discrepancies.

Pairing rules.

Tran and Kiela report five multi-agent architectures, and the main analysis uses Sequential (their primary baseline) and Debate. Pooling all five (adding subtask-parallel, parallel roles, and ensemble) gives 240 contrasts with a mean difference of \(-0.017\) against \(-0.007\) for the two arms (Table 11), where only Debate has a positive mean (\(+0.002\)). For Tran and Kiela we pair SAS with the Sequential and Debate architectures at the same budget of thinking tokens across four models, two benchmarks, and six budgets (\(m=96\)). For Choi et al. [13], five-sample majority voting (\(0.747\)) is treated as a Category B baseline rather than a multi-agent system: the \(m=14\) decentralized debate configurations (\(T=2\), five agents, mean \(0.715\)) are paired against single-run decoding (Category A, mean \(0.670\), \(\bar{\Delta}=+0.045\)) and against five-sample majority voting (Category B, \(\bar{\Delta}=-0.031\)). For Kim et al. we pair Single with Centralized across nine models on SWE-bench Verified and Terminal-Bench (\(m=18\), \(n=20\) instances per cell). Centralized was fixed before computing summaries, and the other three architectures appear in the released extraction table. For Jwalapuram et al. we pair chain-of-thought with each of seven automatic MAS frameworks and Expert MAS across five benchmarks (GPQA-Diamond, HLE-Maths, SWE-Bench Lite, BrowseComp-Plus, and SMFR) and up to four models (\(m=107\)). For Wunderlich et al. [12], 10-sample self-consistency (\(0.687\)) is treated as the comparable-compute Category B/D baseline rather than a multi-agent arm, pairing debate (\(0.700\), \(+0.013\)) and mixture-of-agents (\(0.714\), \(+0.027\)) against it (\(m=2\), \(\bar{p}_{\text{MAS}}=0.707\), \(\bar{\Delta}=+0.020\), vs. greedy CoT \(0.643\)). The four added studies contribute 279 configurations against their primary baselines (Ke et al. 29, Yang et al. 42, Zhang et al. 180, Smit et al. 28). Total unique multi-agent configurations: \(M=516\) (from \(531\) raw extracted rows).

5.2 Descriptive results and sensitivity across two baselines

Table 6 gives unweighted mean differences by study and benchmark. We report both \(\bar{\Delta}\) (accuracy difference) and the mean log odds ratio; the latter is less sensitive to ceiling compression than the raw difference [33]. No standard errors or \(p\)-values are attached to descriptive summaries in this subsection because contrasts within a study share baselines.

Budget-matched and cost-audited evaluations (Categories C and A).

When thinking tokens are matched, \(\bar{\Delta}=-0.007\) over 96 contrasts, with one third favoring MAS. These contrasts compare the single-agent arm with the Debate and Sequential arms of Table 1 in the source (4 models, 2 benchmarks, 6 budgets, 2 arms). The Subtask, Roles, and Ensemble arms and the longer-thinking single-agent variant are not included, so the result describes two multi-agent designs rather than all five. The pattern depends on budget: at 100 thinking tokens MAS averages \(+0.077\), where the source authors document truncated reasoning outputs for both systems; from 500 tokens upward the mean difference is negative (about \(-0.012\) at 500 tokens and \(-0.023\) to \(-0.035\) from 1,000 to 10,000 tokens). Under matched iterations, \(\bar{\Delta}=-0.042\) over 18 contrasts (\(-0.017\) on SWE-bench Verified, \(-0.067\) on Terminal-Bench), though each contrast rests on 20 instances.11 1 On SWE-bench Verified, although the unweighted accuracy difference is \(-0.017\), the unweighted mean log odds ratio is \(+0.056\) in Table 6. This divergence arises from Jensen’s inequality near floor boundaries: on gpt-5-nano, MAS rises from \(5\%\) to \(35\%\) (\(+30\%\)), yielding \(\ln\text{OR}=+1.98\) that offsets smaller negative differences across eight other models.

Comparison against greedy baseline versus self-consistency in Jwalapuram et al.

In the evaluation of Jwalapuram et al. (\(m=107\)) where dollar costs were audited, multi-agent systems incur median dollar costs \(8.1\times\) higher than greedy chain-of-thought (mean \(27.1\times\), ranging up to \(225\times\)). Against greedy CoT, the unweighted accuracy difference averages \(\bar{\Delta}=-0.007\), with small gains on GPQA-Diamond (\(+0.010\)) and HLE-Maths (\(+0.025\)). The same paper also reports a self-consistency row with five samples (CoT-SC). Against that row the unweighted difference is \(\bar{\Delta}=-0.041\) (multi-agent systems ahead in \(25\%\) of contrasts versus \(42\%\) against greedy CoT; Table 7). The source caption states that the single-agent CoT and CoT-SC rows “report the best observed score across MAS system entries.” Because per-entry baseline scores are not published, differences are computed against these reported rows, which represent an upper-bound single-agent baseline. Because the rows are maxima over entries, differences against them are biased against the multi-agent systems.

Tooling versus prompting on SMFR.

Figure 6 plots accuracy against cost for GPT-5 on SMFR (\(N=588\)). Automated multi-agent frameworks score between \(20.2\%\) (ADAS) and \(63.0\%\) (MAS-Orchestra) at costs from \$427 to \$9,239, compared with \(48.5\%\) for the CoT row and \(57.0\%\) for the CoT-SC row. Tooling built by humans (Expert MAS) reaches \(96.51\%\) at \$555, suggesting that gains on this benchmark were associated with domain-specific tooling rather than conversational prompting alone; this observation reflects one benchmark and one specialized system.

Sample-matched comparisons and voting in Choi et al. (Category B).

In Choi et al. [13], majority voting over five samples without communication attains an unweighted gain of \(+0.076\) over single-pass greedy decoding across 14 model and benchmark cells (\(0.747\) vs. \(0.670\)). Decentralized debate with two rounds among five agents attains \(+0.045\) against single-pass greedy decoding (\(0.715\)). When debate is compared against majority voting (holding agent count equal at five), debate trails by \(\bar{\Delta}=-0.031\). Averaged over all nine decentralized debate configurations in the source table, debate trails voting on average. This pattern is consistent with the interpretation that positive agent count differences reflect variance reduction from repeated sampling rather than communicative coordination.

Pareto frontiers (Category D).

The stated configurations in Wunderlich et al. [12] on MMLU-Pro with Llama-3.1-70B (\(N=1{,}000\)) exceed greedy CoT (\(64.3\%\)) at up to about \(20\times\) compute, reaching \(68.7\%\) for 10-sample self-consistency, \(70.0\%\) for debate, and \(71.4\%\) for mixture-of-agents. Under matched compute, debate and mixture-of-agents exceed self-consistency by \(+1.3\) and \(+2.7\) percentage points (\(\bar{p}_{\text{MAS}}=70.7\%\), \(\bar{\Delta}=+0.020\) across the two multi-agent configurations). Among extracted studies in our corpus, Wunderlich et al. is the sole positive exception, at comparable compute read off Pareto fronts. Recent investigations of debate mechanisms (Zhu et al. [36] on confidence calibration and Chen et al. [37] on collaborative debate designed for a downstream judge, whereas Ferreira et al. [16] observe that debate often ties or trails majority voting at matched generation budgets) suggest candidate design hypotheses when cognitive diversity or oversight structure is altered.

5.3 Descriptive synthesis and sensitivity checks

Because contrasts are unevenly distributed across studies (14 to 180 unique configurations per study; Table 6), we summarize outcomes across aggregations weighted by contrast and weighted equally by study (Table 2) and check stability when omitting one study at a time (Appendix E).

Headline by baseline category.

A single pooled mean mixes baselines of different strength, so Table 2 and Figure 7 disaggregate outcomes by category. Category A compares multi-agent systems against a baseline with a single pass (358 contrasts, five studies): the contrast mean is \(-0.032\) (\(-0.010\) when weighted equally by study), with multi-agent systems ahead in 0.37 of contrasts (\(-0.005\) contrast mean and \(+0.003\) study mean without Zhang et al., 0.48 ahead). Category B uses baselines matched on sample count (360 contrasts, six studies): \(-0.051\) contrast mean (\(-0.043\) study mean), ahead in 0.24 (\(-0.038\) without Zhang et al.). Category C uses baselines matched on budget (114 contrasts, two studies): \(-0.012\) contrast mean (\(-0.024\) study mean). Combined Category B/C encompasses 474 contrasts across eight studies (\(-0.042\) contrast mean overall, \(-0.038\) study mean, and \(-0.029\) contrast mean without Zhang et al.). The multi-agent system’s accuracy equals or falls below its baseline’s in 352 of these 474 contrasts (74%, with 0.26 ahead), and in 275 of the 360 contrasts against sampled baselines (76%). By the Pareto-dominance definition of Section A.1, a baseline Pareto dominates a multi-agent system only if its accuracy is at least as high and it uses no more of every resource in \(\mathbf{R}\). We did not check the resource condition contrast by contrast, so these shares are upper bounds on the share of multi-agent configurations that a baseline dominates. In 8 of 9 studies with baselines matched on sample count or budget the study mean is nonpositive, from \(-0.007\) (Tran and Kiela) to \(-0.073\) (Zhang et al., Figure 7), while Wunderlich et al. averages \(+0.020\) across its two arms against self-consistency, at comparable compute read off Pareto fronts. The categories overlap because five studies compare identical multi-agent systems against both Category A and Category B baselines. Cost ratios are observed only in Jwalapuram et al. (median 8.1\(\times\) vs. greedy CoT, and 1.6\(\times\) vs. CoT-SC).

Sampling gap.

For the 5 studies that report both baselines (318 paired contrasts), subtracting \(\Delta\) vs. Category A from \(\Delta\) vs. Category B gives \(-0.033\) for Jwalapuram et al. (\(95\%\) of 107 pairs negative), \(-0.016\) for Zhang et al. (\(79\%\) of 140), \(-0.021\) for Smit et al. (\(100\%\) of 28), \(-0.042\) for Ke et al. (\(86\%\) of 29), and \(-0.076\) for Choi et al. (\(100\%\) of 14). The sampling gap is below zero in all 5 studies, averaging \(-0.038\) with studies weighted equally and \(-0.043\) without Zhang et al. (\(-0.028\) weighted by contrast). Yang et al., Tran and Kiela, and Kim et al. report only a sampled or matched baseline, so no sampling gap can be computed for them. The Jwalapuram et al. CoT-SC row carries the upper-bound baseline caveat noted above.

Dependence on Zhang et al.

Zhang et al. contribute 180 of the 516 unique multi-agent configurations and yield the lowest study mean (\(-0.058\) vs. CoT, \(-0.073\) vs. SC). For Category A, only the mean weighted equally by study changes sign when omitting Zhang et al. (from \(-0.010\) with Zhang et al. to \(+0.003\) without), whereas the contrast-weighted Category A mean remains negative in both cases (\(-0.032\) with Zhang et al. vs. \(-0.005\) without). Category B/C remains negative across every weighting with or without Zhang et al. (contrast mean \(-0.042\) vs. \(-0.029\), and study mean \(-0.038\) vs. \(-0.033\)), as does the sampling gap in all five paired studies. Across the full nine-study corpus against each study’s reference baseline (Table 6), the 516 multi-agent configurations average \(-0.026\). Item counts for the added studies come from each source paper’s text (evidence/extension_long.csv, column n_basis). AGIEval (Zhang et al.) lacks a published item count (\(N=100\) placeholder), and capping every cell size at 100 preserves every sign.

Disaggregated study-by-benchmark summaries (Table 6) and sensitivity analyses omitting one study at a time (Appendix E) appear in the appendices.

5.4 Exploratory multilevel model

We fit exploratory REML models with three levels (contrasts nested in studies) on the log odds ratio, assuming item correlation \(\varphi=0.50\) and using CR2 cluster-robust intervals grouped by study with Satterthwaite degrees of freedom [30, 32]. Table 3 reports the exact category split matching Table 2: Category A alone (A9; 5 studies, 358 contrasts), Category B alone (\(\mathrm{B}_{\mathrm{only}}\); 6 studies, 360 contrasts), combined Category B/C (B9; 8 studies, 474 contrasts), Category B/C without Zhang et al. (B9\(-\)Z; 7 studies, 334 contrasts), and the baseline-strength check (D; 5 studies, 318 paired contrasts modeling \(\operatorname{logit}(p_{\text{A}})-\operatorname{logit}(p_{\text{B}})\)). Category C alone contains only two studies (Tran & Kiela and Kim et al.) and is kept descriptive in Table 2.

Under comparable baselines matched on sample count or budget (B9), the pooled log odds estimate is \(\hat{\beta}=-0.195\) (SE 0.052, CR2 \(95\%\) CI [\(-0.320\), \(-0.070\)], \(\nu=7.2\)), remaining negative when restricted to sampled baselines (\(\mathrm{B}_{\mathrm{only}}\): \(\hat{\beta}=-0.235\), CR2 [\(-0.380\), \(-0.090\)]), when omitting Zhang et al. (B9\(-\)Z: \(\hat{\beta}=-0.145\), CR2 [\(-0.242\), \(-0.049\)]), and when omitting Jwalapuram et al. whose CoT-SC row is an upper-bound maximum (B9\(-\)J: 7 studies, 367 contrasts, \(\hat{\beta}=-0.190\), CR2 [\(-0.341\), \(-0.039\)]). In B9 sensitivity checks (Section A.3, Table 5), \(\hat{\beta}\) varies from \(-0.195\) to \(-0.194\) across \(\varphi\in[0.00,0.90]\) with CR2 intervals below zero, stays negative across all eight checks omitting one study at a time (\(-0.233\) to \(-0.145\), with upper CR2 bound at most \(-0.039\)), and stays below zero under correlated-effects (CHE) block covariance up to \(\rho=0.80\) within shared baselines (\(-0.321\) to \(-0.054\)) and shared benchmarks (upper bound \(-0.044\)). Only an adversarial uniform correlation (\(\rho=0.50\)–\(0.80\)) spanning disjoint benchmarks inside a study pushes upper CR2 bounds past zero (\(+0.002\) to \(+0.053\)). Across five to eight studies, within-study heterogeneity remains high (\(I^{2}_{(2)}=93\%\) in B9), \(\varphi\) is assumed rather than observed, and baseline category coincides with individual papers; descriptive summaries remain the primary basis for inference.

5.5 Why the studies appear to disagree

The evidence is consistent with a baseline explanation of the apparent divergence: studies comparing multi-agent graphs against single greedy passes without budget parity show positive or mixed differences, whereas studies holding token or iteration budgets constant (Category C) or comparing against sampled baselines (Category B) yield nonpositive averages, and in Choi et al. majority voting outperforms debate. Because matching condition coincides with study, paper-specific differences cannot be excluded.

5.6 The \(\sim 45\%\) Capability Threshold: What the Extracted Data Support

Kim et al. [10] report that on tasks where single-agent accuracy already exceeds about \(45\%\), adding communicating agents yields negative returns across all four topologies they study, and that returns depend on task structure. A threshold claim is hard to establish for three reasons. Accuracy is bounded, so raw differences compress near the ceiling [33]; baseline accuracy is confounded with benchmark and model family. Moreover, a ceiling can only be attributed to coordination if compute is matched.

Threshold illustration.

Proposition 3.3 gives one way a ceiling of this kind could arise. If, without ground-truth feedback, an unverified step in a multi-step plan is easier to break than to repair, then \(\tau_{c\to i}\) exceeds \(\tau_{i\to c}\), \(\kappa&lt;1\), and communication lowers per-agent accuracy for every baseline above \(p^{*}=\kappa/(1+\kappa)\). A value \(\kappa\approx 0.82\) gives \(p^{*}\approx 0.45\); because transition rates are not reported for the systems of Kim et al. [10], this parameterization illustrates the required ratio rather than providing direct empirical evidence. The explanation predicts that adding an external verifier raises the threshold (route II in Section 3.4), and it would be refuted by transcripts in which wrong-to-right changes are at least as frequent as right-to-wrong changes above \(0.45\). The segmented regression in Appendix E finds no break in the extracted contrasts, so we do not use the model to claim that a threshold exists.

Where thinking tokens are matched (Tran and Kiela), single agents lead from \(500\) tokens upward across both FRAMES and MuSiQue 4-hop deduction regardless of baseline accuracy (Figure 9), while the unexplained advantage at \(100\) tokens rests on incomplete reasoning outputs. We therefore treat capability thresholds as task-dependent rather than universal. Tables, budget curves, and regression details are in Appendix E.

5.7 Limitations

(i) The corpus spans nine studies, with study, matching condition, and baseline category partially confounded; one paper contributes 180 of 516 unique multi-agent configurations (531 raw extracted rows), and the five initial studies were selected without a search protocol, permitting selection bias. (ii) Descriptive means are unweighted; the exploratory REML models with three levels span five to eight studies (except two studies in descriptive Category C), assume item correlation \(\varphi\), and rely on assumed block correlations \(\rho\) in CHE sensitivity models when shared baselines are modeled. (iii) Log odds use the Haldane–Anscombe continuity correction \(\tilde{p}=(pN+0.5)/(N+1)\), which shifts near-boundary cells toward 0.5. (iv) Some contrasts rely on small test samples (such as \(n=20\) in Kim et al.). (v) Primary multi-agent arms (Centralized, debate at \(T=2\)) were selected prior to pooling, constituting an analytical degree of freedom. (vi) Sample sizes for Tran and Kiela come from published benchmark definitions rather than the primary table text.

6 Discussion: Decision Rules, Reviewer Checklist, and Evaluation Utilities

6.1 What the evidence supports

The evidence supports an empirical conclusion conditional on baseline strength. Against a single greedy pass (Category A), multi-agent systems show an unweighted contrast mean of \(-0.032\) across 358 contrasts (0.37 of contrasts ahead) and \(-0.010\) weighted equally by study. Omitting Zhang et al., who supply 180 of these configurations, yields \(-0.005\) contrast-weighted (0.48 ahead) and \(+0.003\) weighted equally by study. Against sampled baselines (Category B; 360 contrasts), multi-agent systems trail on average (\(-0.051\) contrast mean, 0.24 ahead; \(-0.038\) without Zhang et al.). When thinking tokens or iterations are controlled (Category C; 114 contrasts), the average is \(-0.012\) (\(-0.024\) study mean), and with matched thinking tokens single agents match or beat debate from 500 tokens upward. Across combined baselines matched on sample count or budget (474 contrasts across eight studies), the contrast mean is \(-0.042\) (\(-0.195\) on log odds in REML). In 8 of 9 studies with equal compute or sampled baselines, the study mean is nonpositive. The sole positive exception among extracted studies is Wunderlich et al. [12], where debate (\(+0.013\)) and mixture-of-agents (\(+0.027\)) lead self-consistency at comparable compute read off Pareto fronts (not an exact budget match) on MMLU-Pro with Llama-3.1-70B (\(+0.020\) mean; the mixture-of-agents proposers are copies of one model). In the cost audit, the mean multi-agent difference is \(-0.041\) against a self-consistency row with five samples and \(-0.007\) against greedy chain-of-thought (Section 5).

6.2 Practitioner decision rules

Rule 1: Exhaust single-agent search before introducing multi-agent topologies.

Before engineering multi-agent communication pipelines, allocate equivalent inference compute to single-agent test-time scaling [6, 7, 8]. In deduction matched on thinking tokens, single agents match or outperform debate from 500 tokens upward; and under matching on agent count, majority voting without communication exceeds decentralized debate with two rounds (\(0.747\) vs. \(0.715\)) and, on average, the nine debate configurations of the same study. A cost audit finds a mean difference of \(-0.041\) against a row for self-consistency with five samples and \(-0.007\) against greedy chain-of-thought (Section 5). In addition, borrowing the noise placebo control of Bertalanič and Fortuna [17], injecting unrelated rationales under equal token volume allows researchers to separate semantic peer communication from raw prompt expansion.

Rule 2: Deploy multiple agents based on task structure, not accuracy targets.

Teams of agents are justifiable under specific structural constraints: input contexts exceeding context windows of a single model, independent parallel tools, or sandboxed execution states. Kim et al. [10] report that multi-agent systems achieve gains on decomposable financial tasks but incur penalties on sequential software planning. MAS-Orchestra aligns with this pattern on ordered deduction tasks [34]. Under partial observability, communication topology affects token efficiency, reinforcing the need to audit communication overhead within \(\mathbf{R}\) [35].

Rule 3: Enforce external verification against ground truth.

Agreement among model instances does not guarantee correctness, as language models struggle to verify their own outputs without external feedback [48]. Without compiler checks, unit tests, or database queries, multi-agent debate risks propagating initial errors. On the SMFR benchmark with GPT-5, automated conversational graphs score between \(20.2\%\) and \(63.0\%\), whereas tooling built by humans reaches \(96.51\%\); the single-agent rows of the same table are \(48.5\%\) (CoT) and \(57.0\%\) (CoT-SC). Figure 10 diagrams these candidate failure modes, and Figure 11 maps the deployment flowchart.

6.3 The PACE Reviewer Checklist

We propose a reviewer checklist with six items for conference review guidelines:

The PACE Reviewer Checklist for Multi-Agent LLM Submissions. 1. Resource vector \(\mathbf{R}\) with six dimensions: Does the submission report the verification status of all six resource dimensions: thinking tokens (\(R_{\text{reason}}\)), total tokens (\(R_{\text{token}}\)), dollar cost (\(R_{\text{cost}}\)), execution latency (\(R_{\text{lat}}\)), sample count (\(R_{\text{sample}}\)), and tool scaffolding (\(R_{\text{sys}}\))? 2. Baselines with Equal Compute: When comparing against a single agent, is the baseline allocated equal compute through self-consistency (CoT-SC), best-of-\(N\), or extended reasoning tokens, rather than a single greedy call? 3. Scaffold Accounting: Are system prompts, role headers, echoed message histories, and routing calls deducted from the multi-agent system’s effective reasoning budget? 4. Dispersion and Sample Size: Are benchmark test sizes (\(N_{\text{items}}\)) and variance across runs disclosed, with paired statistics or outcomes for each instance? 5. Task Decomposability: Does the paper characterize task decomposability and test whether single agents with equivalent tools achieve identical gains? 6. Full Architecture Search Disclosure: Are cumulative compute costs of architecture search and negative graph configurations disclosed?

Suggested reporting text. For authors (experimental setup). “Following the Parity-Aware Compute Evaluation (PACE) protocol, we report the resource vector \(\mathbf{R}\) with six dimensions for every system. We compare our multi-agent system with both a baseline with a single pass (Category A, Greedy Single-Pass) and a sample-matched or thinking-budget-matched single-agent baseline (Category B, Sampled Baseline, for example \(k\)-sample CoT-SC with \(k\) equal to our number of agents), so that the coordination effect is separated from the effect of extra samples and test-time compute.” For reviewers (baseline parity request). “The submission compares only against a single greedy pass (Category A). Under the PACE reporting checklist, please add a Category B (sampled baseline, e.g. CoT-SC with \(k\) samples) or Category C (baseline matched on budget) comparison, and report the resource vector \(\mathbf{R}\) for both. Without compute-matched controls, the reported advantage cannot be disentangled from sample multiplicity or inference expansion.”

6.4 Evaluation Utilities and Prototype Implementation

To support benchmark reporting with matched compute, we provide prototype utilities in the companion repository (code/pace), implementing resource tracking across \(\mathbf{R}\) and automated parity checks via the pace command-line interface (Appendix D, Section D.1).

6.5 Beyond Large Language Models

The problem of separating coordination from sample multiplicity and compute is not specific to LLMs. Bagging reduces variance without communication [49], which is how we treat self-consistency. Cooperative multi-agent reinforcement learning [50, 51] likewise needs interaction steps and parameters accounted for before coordination is credited. In social choice, independent voting gains accuracy with group size [45] while deliberation can induce cascades [52, 53], in line with voting matching or exceeding debate in Choi et al. [13]. The 516 multi-agent configurations (531 raw extracted rows) here are measured on LLM reasoning and agent tasks only, so the resource vector \(\mathbf{R}\) is a template for other settings rather than a tested result there.

7 Conclusion

Across 9 studies comprising 516 unique multi-agent configurations, multi-agent systems show no consistent advantage once single-agent baselines receive repeated samples or matched compute budgets. Against baselines matched on sample count or budget the mean difference is \(-0.042\) (REML \(\hat{\beta}=-0.195\), CR2 95% CI [\(-0.320\), \(-0.070\)]), and the multi-agent system’s accuracy equals or falls below its baseline’s in 74% of the 474 contrasts (Table 2). The one positive exception among extracted studies is Wunderlich et al. [12], at comparable compute read off Pareto fronts, not an exact budget match. The sampling gap is below zero in all 5 studies that report both baselines (Section 5.3).

Architectural coordination cannot be demonstrated without holding test-time compute constant. Practitioners should allocate single agents equal inference budgets before deploying multi-agent pipelines, and reserve multi-agent topologies for tasks in which communication can add something. With shared evidence it adds no information (Proposition 3.1); it can help when the evidence is split across agents, when an external verifier filters changes, or when different models make different errors (Section 3.4).

Open Science and Audit Trail

Audit trail and data extraction.

All 516 unique multi-agent configurations (across 531 raw extracted table rows) of the nine studies were extracted from primary source tables and verified through programmatic PDF concordance checks across the corpus (confirming all 336 cells in Tran and Kiela and page-level values across the remaining studies), alongside a stratified 40-contrast audit (40 of 531 raw table rows, 7.5%, covering four to five contrasts per study across all nine studies in evidence/spot_check_ledger.md) inspected against the rendered primary tables with zero numerical discrepancies. Kim et al. values were additionally compared against the source-data file of the published version (see below). Item counts for the four added studies come from each paper’s text, with the basis recorded per row (stated, dataset size stated, derived, or estimated).

Analysis protocol.

The synthesis was not preregistered, and the analysis choices below were made while analyzing the extracted data, not fixed in advance. They are documented here for transparency: (i) the evidence base consists of nine studies (516 unique multi-agent configurations from 531 raw table rows), with five initial studies chosen to span different compute dimensions and four added studies selected from seven candidates screened against written criteria; (ii) descriptive summaries and sensitivity analyses are prioritized over inferential pooling because cluster-robust degrees of freedom are limited and matching condition is confounded with study; (iii) questions regarding capability thresholds are examined in light of task structure and baseline levels; (iv) studies are characterized along the resource vector \(\mathbf{R}\).

Reference verification.

The bibliography was audited against Crossref, OpenAlex, and arXiv records. The audit corrected author lists, titles, venues, and publication years, including for Kim et al., whose work appeared in Nature Machine Intelligence in 2026. Our extracted values for Kim et al. (Table 16) come from the arXiv preprint (v3). Comparing resolution rates with the source-data file of the published version shows 80 of 90 values agree; the other 10 values, for gemini-3-flash, are absent from that file and appear in Table S11 of the published supplement, matched by value but not by table position.

Data and code availability.

The analysis protocol, reproduction code, extraction tables (including contrasts_anchor5_core.csv and contrasts_dual_baseline.csv), the stratified audit ledger, the PACE Reviewer Checklist, and the evaluation utilities are publicly available at https://github.com/mahmoudsajjadi/pace and archived on Zenodo with an immutable DOI upon publication. The archive record lists the author as Seyed Mahmoud Sajjadi Mohammadabadi, Department of Computer Science and Engineering, University of Nevada, Reno.

Use of AI Tools

Generative AI and large language model tools were used solely for language editing and grammar checking during manuscript preparation. The author reviewed all edited text and takes full responsibility for the content of the publication.

References

- [1] Zhiheng Xi, Wenxiang Chen, Xin Guo, Wei He, Yiwen Ding, Boyang Hong, Ming Zhang, Junzhe Wang, Senjie Jin, Enyu Zhou, et al. The rise and potential of large language model based agents: A survey. arXiv preprint arXiv:2309.07864, 2023.
- [2] Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang, Xu Chen, Yankai Lin, et al. A survey on large language model based autonomous agents. Frontiers of Computer Science, 18(6):186345, 2024a.
- [3] Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, Li Jiang, Xiaoyun Zhang, Shaokun Zhang, Jiale Liu, et al. AutoGen: Enabling next-gen LLM applications via multi-agent conversation. arXiv preprint arXiv:2308.08155, 2023.
- [4] Sirui Hong, Mingchen Zhuge, Jonathan Chen, Xiawu Zheng, Yuheng Cheng, Jinlin Wang, Ceyao Zhang, Zili Wang, Steven Ka Shing Yau, Zijuan Lin, et al. MetaGPT: Meta programming for a multi-agent collaborative framework. In International Conference on Learning Representations (ICLR), 2024.
- [5] Weize Chen, Yusheng Su, Jingwei Zuo, Cheng Yang, Chenfei Yuan, Chi-Min Chan, Heyang Yu, Yujia Qin, Yuting Lu, Shengding Hu, et al. AgentVerse: Facilitating multi-agent collaboration and exploring emergent behaviors. In International Conference on Learning Representations (ICLR), 2024.
- [6] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang, Aakanksha Chowdhery, and Denny Zhou. Self-consistency improves chain of thought reasoning in language models. In International Conference on Learning Representations (ICLR), 2023.
- [7] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute optimally can be more effective than scaling model parameters. arXiv preprint arXiv:2408.03314, 2024.
- [8] Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and Azalia Mirhoseini. Large language monkeys: Scaling inference compute with repeated sampling. arXiv preprint arXiv:2407.21787, 2024.
- [9] Dat Tran and Douwe Kiela. Single-agent LLMs outperform multi-agent systems on multi-hop reasoning under equal thinking token budgets. arXiv preprint arXiv:2604.02460, 2026.
- [10] Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang, Yuchen Zhuang, Yun Liu, Mark Malhotra, Paul Pu Liang, Hae Won Park, Yuzhe Yang, Xuhai Xu, Yilun Du, Shwetak Patel, Tim Althoff, Daniel McDuff, and Xin Liu. Capable language models can outgrow the benefits of collaboration. Nature Machine Intelligence, 8(7):1157–1172, 2026. doi: 10.1038/s42256-026-01268-y. Published online 24 July 2026 (Crossref). Earlier arXiv preprint: “Towards a Science of Scaling Agent Systems”, arXiv:2512.08296.
- [11] Prathyusha Jwalapuram, Hehai Lin, Chuyuan Li, Fangkai Jiao, Sudong Wang, Yifei Ming, Zixuan Ke, Chengwei Qin, Giuseppe Carenini, and Shafiq Joty. The illusion of multi-agent advantage. arXiv preprint arXiv:2606.13003, 2026.
- [12] Florian Valentin Wunderlich, Lars Benedikt Kaesberg, Jan Philip Wahle, Terry Ruas, and Bela Gipp. Multi-agent reasoning improves compute efficiency: Pareto-optimal test-time scaling. In Proceedings of the ACL Student Research Workshop, 2026. doi: 10.18653/v1/2026.acl-srw.1. arXiv:2605.01566.
- [13] Hyeong Kyu Choi, Xiaojin Zhu, and Yixuan Li. Debate or vote: Which yields better decisions in multi-agent large language models? In Advances in Neural Information Processing Systems (NeurIPS Spotlight), volume 38, 2025. doi: 10.52202/085713-3405.
- [14] Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch. Improving factuality and reasoning in language models through multiagent debate. In International Conference on Machine Learning (ICML), 2024.
- [15] Junyou Li, Qin Zhang, Yangbin Yu, Qiang Fu, and Deheng Ye. More Agents Is All You Need. Transactions on Machine Learning Research, 2024. URL https://openreview.net/forum?id=bgzUSZ8aeg.
- [16] Leonardo Ferreira, Gardenia Liu, and Kaden Zheng. Beyond symmetric agents: Cognitive diversity and multi-agent debate in small language models. arXiv preprint arXiv:2609.35875, 2026.
- [17] Blaž Bertalanič and Carolina Fortuna. The cost of consensus: Isolated self-correction prevails over unguided homogeneous multi-agent debate. arXiv preprint arXiv:2605.00914, 2026a.
- [18] Blaž Bertalanič and Carolina Fortuna. The Ringelmann effect in multi-agent LLM systems: A scaling law for effective team size. arXiv preprint arXiv:2606.02646, 2026b.
- [19] Manh Nguyen, Sunil Gupta, and Hung Le. Think more or read more? A Token-Budget theory of reasoning with shared context. arXiv preprint arXiv:2610.23246, 2026.
- [20] Summer Eunhyung Ann, Haokun Liu, and Chenhao Tan. The interaction tax: When communication erases diversity in multi-agent teams. arXiv preprint arXiv:2608.23541, 2026.
- [21] Sayash Kapoor, Benedikt Stroebl, Peter Kirgis, Nitya Nadgir, Zachary S. Siegel, Boyi Wei, Tianci Xue, Ziru Chen, Felix Chen, Saiteja Utpala, Arvind Narayanan, et al. Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation. In Fourteenth International Conference on Learning Representations (ICLR), 2026. URL https://arxiv.org/abs/2510.11977.
- [22] Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, and Arvind Narayanan. AI agents that matter. arXiv preprint arXiv:2407.01502, 2024.
- [23] Junlin Wang, Siddhartha Jain, Dejiao Zhang, Baishakhi Ray, Varun Kumar, and Ben Athiwaratkun. Reasoning in token economies: Budget-aware evaluation of LLM reasoning strategies. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, 2024b. doi: 10.18653/v1/2024.emnlp-main.1112.
- [24] Andries Petrus Smit, Nathan Grinsztajn, Paul Duckworth, Thomas D. Barrett, and Arnu Pretorius. Should we be going MAD? a look at multi-agent debate strategies for LLMs. In International Conference on Machine Learning (ICML), 2024.
- [25] Hangfan Zhang, Zhiyao Cui, Jianhao Chen, Xinrun Wang, Qiaosheng Zhang, Zhen Wang, Dinghao Wu, and Shuyue Hu. Stop overvaluing multi-agent debate: We must rethink evaluation and embrace model heterogeneity. arXiv preprint arXiv:2502.08788, 2025.
- [26] Yongjin Yang, Euiin Yi, Jongwoo Ko, Kimin Lee, Zhijing Jin, and Se-Young Yun. Revisiting multi-agent debate as test-time scaling: A systematic study of conditional effectiveness. arXiv preprint arXiv:2505.22960, 2025.
- [27] Janez Demšar. Statistical comparisons of classifiers over multiple data sets. Journal of Machine Learning Research, 7:1–30, 2006.
- [28] Evan Miller. Adding error bars to evals: A statistical approach to language model evaluations. arXiv preprint arXiv:2411.00640, 2024.
- [29] Spyros Konstantopoulos. Fixed effects and variance components estimation in three-level meta-analysis. Research Synthesis Methods, 2(1):61–76, 2011.
- [30] Mike W.-L. Cheung. Modeling dependent effect sizes with three-level meta-analyses: A structural equation modeling approach. Psychological Methods, 19(2):211–229, 2014.
- [31] Larry V. Hedges, Elizabeth Tipton, and Matthew C. Johnson. Robust variance estimation in meta-regression with dependent effect size estimates. Research Synthesis Methods, 1(1):39–65, 2010.
- [32] Elizabeth Tipton. Small sample adjustments for robust variance estimation with meta-regression models. Psychological Methods, 20(3):375–393, 2015.
- [33] Rylan Schaeffer, Brando Miranda, and Sanmi Koyejo. Are emergent abilities of large language models a mirage? In Advances in Neural Information Processing Systems, 2023. doi: 10.52202/075280-2425.
- [34] Zixuan Ke, Yifei Ming, Austin Xu, Ryan Chin, Xuan-Phi Nguyen, Prathyusha Jwalapuram, Jiayu Wang, Semih Yavuz, Caiming Xiong, and Shafiq Joty. MAS-Orchestra: Understanding and improving multi-agent reasoning through holistic orchestration and controlled benchmarks. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research, 2026. arXiv:2601.14652.
- [35] Qizhi Chu, Zekai Yu, Sijie Wen, Yang Liu, Chen Qian, Cheng Yang, Chuan Shi, and Zhiyuan Liu. MASBench: Benchmarking LLM-based multi-agent collaboration under partial observability. arXiv preprint arXiv:2610.04672, 2026.
- [36] Xiaochen Zhu, Caiqi Zhang, Yizhou Chi, Tom Stafford, Nigel Collier, and Andreas Vlachos. Demystifying multi-agent debate: The role of confidence and diversity. arXiv preprint arXiv:2601.19921, 2026.
- [37] Yongqiang Chen, Gang Niu, James Cheng, Bo Han, and Masashi Sugiyama. When and why does multi-agent debate fail and does it really underperform? In Proceedings of the International Conference on Machine Learning (ICML), 2026. arXiv:2510.20963.
- [38] Vinoth Nageshwaran, Soundararajan Ezekiel, Tin T. Tran, and V. Lakshmi Narasimhan. Large language model agent evaluation and benchmarking: a systematic survey, meta-taxonomy, and critical research roadmap. Artificial Intelligence Review, 2026. doi: 10.1007/s10462-026-11678-4.
- [39] Qineng Wang, Zihao Wang, Ying Su, Hanghang Tong, and Yangqiu Song. Rethinking the bounds of LLM reasoning: Are multi-agent discussions the key? In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 2024c. doi: 10.18653/v1/2024.acl-long.331.
- [40] Wei Yang, Shixuan Li, Heng Ping, Peiyu Zhang, Paul Bogdan, and Jesse Thomason. Auditing multi-agent LLM reasoning trees outperforms majority vote and LLM-as-judge. arXiv preprint arXiv:2602.09341, 2026.
- [41] Priyaranjan Pattnayak and Apoorv Bhatia. ReproEvalCard: A reporting standard for reproducible evaluation of LLM pipelines. In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers), pages 238–249, 2026. doi: 10.18653/v1/2026.acl-short.22.
- [42] Charlie Masters, Ziyuan Liu, and Stefano V. Albrecht. Rollout cards: A reproducibility standard for agent research. arXiv preprint arXiv:2605.12131, 2026.
- [43] Alibek T. Kaliyev and Artem Maryanskyy. How much coordination gain is real? a paired noise-floor protocol for multi-agent LLM benchmarks. arXiv preprint arXiv:2606.20695, 2026.
- [44] Garold Stasser and William Titus. Pooling of unshared information in group decision making: Biased information sampling during discussion. Journal of Personality and Social Psychology, 48(6):1467–1478, 1985. doi: 10.1037/0022-3514.48.6.1467.
- [45] Nicolas de Condorcet. Essai sur l’application de l’analyse à la probabilité des décisions rendues à la pluralité des voix. Imprimerie Royale, Paris, 1785.
- [46] Krishna K. Ladha. The Condorcet jury theorem, free speech, and correlated votes. American Journal of Political Science, 36(3):617–634, 1992. doi: 10.2307/2111584.
- [47] Leslie Kish. Survey Sampling. John Wiley & Sons, New York, 1965.
- [48] Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, and Denny Zhou. Large language models cannot self-correct reasoning yet. In International Conference on Learning Representations (ICLR), 2024.
- [49] Leo Breiman. Bagging predictors. Machine Learning, 24(2):123–140, 1996. doi: 10.1007/BF00058655.
- [50] Ryan Lowe, Yi Wu, Aviv Tamar, Jean Harb, Pieter Abbeel, and Igor Mordatch. Multi-agent actor-critic for mixed cooperative-competitive environments. In Advances in Neural Information Processing Systems (NeurIPS), volume 30, 2017.
- [51] Jakob N. Foerster, Gregory Farquhar, Triantafyllos Afouras, Nantas Nardelli, and Shimon Whiteson. Counterfactual multi-agent policy gradients. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 32, pages 2974–2982, 2018.
- [52] Norbert L. Kerr and R. Scott Tindale. Group performance and decision making. Annual Review of Psychology, 55:623–655, 2004. doi: 10.1146/annurev.psych.55.090902.142009.
- [53] James Surowiecki. The Wisdom of Crowds. Doubleday, 2004.

Appendix A Mathematical Formulations and Robustness Checks

A.1 Pareto Dominance Formalism and the Resource Vector

Let \(\mathcal{M}\) denote a system configuration evaluated on benchmark task \(\mathcal{T}\). Performance is evaluated by empirical accuracy \(p\in[0,1]\) and a resource vector \(\mathbf{R}\) across six dimensions:

where \(R_{\text{reason}}\) is the internal reasoning token budget, \(R_{\text{token}}\) is total token consumption (including system instructions and echoed histories), \(R_{\text{cost}}\) is monetary cost in USD, \(R_{\text{lat}}\) is execution latency, \(R_{\text{sample}}\) is independent generation draws, and \(R_{\text{sys}}\) is external tool or environment invocations.

Definition A.1 (Pareto Dominance).

A system \(A=(p_{A},\mathbf{R}_{A})\) Pareto dominates system \(B=(p_{B},\mathbf{R}_{B})\), denoted \(A\succ_{\text{Pareto}}B\), if and only if:

where vector inequalities apply componentwise.

Definition A.2 (Pareto Incomparability).

Systems \(A\) and \(B\) are incomparable in the Pareto sense, denoted \(A\parallel_{\text{Pareto}}B\), if there exist dimensions \(i,j\in\{0,1,\dots,6\}\) (treating \(p\) as dimension 0 where larger is better) such that \(A\) is superior along dimension \(i\) while \(B\) is superior along dimension \(j\).

Budget decomposition.

The additive decomposition of the apparent gain into a coordination effect and a compute scaling effect is stated in Section 3.3 of the main text.

A.2 Proofs for Section 3.4 and Shared-Baseline Variance Deflation

Proof of Proposition 3.1.

Let each agent \(i\) send, in round \(t\), a message \(M_{i,t}=g_{i,t}(X_{\mathrm{shared}},X_{i},\mathcal{H}^{(t-1)},U_{i,t})\), where \(\mathcal{H}^{(t-1)}\) collects earlier messages and \(U_{i,t}\) is private randomness independent of \((Y,X_{\mathrm{shared}},X_{1},\dots,X_{M})\). By induction on \(t\), \(\mathcal{H}^{(T)}\) is a function of \((X_{\mathrm{shared}},X_{1},\dots,X_{M},U)\) with \(U=(U_{i,t})\). Conditional mutual information is monotone under taking functions of the second argument, so

The first term is zero by the redundancy assumption and the second is zero because \(U\) is independent of \(Y\) given the other variables. Hence \(Y\) and \(\mathcal{H}^{(T)}\) are conditionally independent given \(X_{\mathrm{shared}}\), so \(\Pr(Y\mid X_{\mathrm{shared}},\mathcal{H}^{(T)})=\Pr(Y\mid X_{\m
