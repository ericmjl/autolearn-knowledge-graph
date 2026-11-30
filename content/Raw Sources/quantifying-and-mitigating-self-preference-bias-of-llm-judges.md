---
title: "Quantifying and Mitigating Self-Preference Bias of LLM Judges"
type: "raw-source"
url: "https://arxiv.org/html/2604.22891v4"
author: "AI"
publication: "arXiv"
published: "2025-12-30"
archived: "2026-11-29T03:00:58Z"
created: "2026-11-29T03:00:58Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** AI  
> **Title:** Quantifying and Mitigating Self-Preference Bias of LLM Judges  
> **Published in:** arXiv  
> **Date:** 2025-12-30  
> **Original:** <https://arxiv.org/html/2604.22891v4>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-quantifying-and-mitigating-self-preference-bias-of-llm-judges|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: judge choice and self-preference bias for claim-level faithfulness

## Archived text

Quantifying and Mitigating Self-Preference Bias of LLM Judges

Abstract

LLM-as-a-Judge has become a dominant approach for automated evaluation, playing critical roles in model alignment, leaderboard construction, quality control. However, the scalability and trustworthiness of this approach can be distorted by Self-Preference Bias (SPB), a directional evaluative deviation in which LLMs systematically favor or disfavor their own outputs during evaluation. Existing SPB measurements face two limitations: costly reliance on human annotations and conflation of generative capability with evaluative stance, making it unclear whether self-selection reflects response quality or evaluation bias. To address these issues, we introduce a fully automated, gold-standard-free framework that identifies SPB through controlled equal-quality comparisons rather than direct self-win rates. It constructs benchmark-calibrated response neighborhoods and quantifies SPB as the difference between a judge’s PIR and a self-excluded Null-PIR baseline, isolating self-preference from response quality, position effects, and general stylistic preferences. In the quality-scoring stage, benchmark-judge scoring costs only \$77.81, compared with an estimated \$5,000–\$7,500 for human annotation. Using the quantified SPB scores, our empirical analysis across 20 mainstream LLMs reveals that advanced capabilities are often uncorrelated, or even negatively correlated, with low SPB. To mitigate this bias, we propose a structured multi-dimensional evaluation strategy grounded in cognitive load decomposition, reducing SPB by 31.5% on average.

Keywords:

Large language models , LLM-as-a-Judge , Self-preference bias , Bias quantification , Bias mitigation

1 Introduction

Recently, LLM-as-a-Judge has emerged as a dominant paradigm for replacing costly human evaluation[19, 3, 33, 34], playing a critical role in model alignment[44] and leaderboard construction [70]. This paradigm has found widespread adoption across diverse AI-based information systems, including automated content quality assessment in information retrieval systems[68, 24, 57], reward modeling for reinforcement learning from human feedback (RLHF)[44], and the construction of evaluation benchmarks for comparing competing LLM architectures[33]. Platforms such as Chatbot Arena and LMSYS[70] rely extensively on automated model-based evaluation to rank and compare LLM performance at scale, making the reliability of such evaluation mechanisms a matter of critical practical importance[59, 48].

The core assumption underlying this paradigm is fairness, namely the increasing model scale and stronger reasoning capabilities will naturally lead models to overcome bias and act as more objective evaluators[15, 49, 42]. However, current evaluation approaches are constrained by two critical limitations. First, they rely heavily on costly and poorly scalable human gold standards. To establish evaluation benchmarks, previous studies often depend on large-scale expert annotation, a process that is both resource-intensive and misaligned with fast-paced model evolution [6, 36, 26]. As the number of candidate models grows and task domains diversify, maintaining up-to-date human gold standards becomes increasingly prohibitive for real-world deployment[45, 18]. Second, they conflate capability with Self-Preference Bias (SPB). When a strong model selects its own output, conventional metrics based on deviation from gold standards cannot reliably tell whether the preference arises from higher quality or from self-identification [46, 35]. This conflation presents a fundamental challenge for any automated evaluation system that aims to serve as a trustworthy expert judge[3, 67, 58]. Figure 1 illustrates this dilemma: self-selection may reflect either genuine response-quality superiority or self-preference bias, yet disambiguating the two with human gold standards is costly and difficult to scale.

To address this methodological dilemma, we introduce a fully automated framework for SPB quantification and mitigation. For quantification, unlike approaches that rely on human judges, our core intuition is grounded in comparisons across multiple reference models instead of gold-standard judgments. By pairing responses whose score differences fall below a perceptual threshold, namely the \(\varepsilon\)-bandwidth, we construct equal-quality pairs wherein quality differences are negligible. Under such conditions, model choices are less likely to be driven by intrinsic quality gaps between responses, allowing subsequent analyses to assess SPB with reduced quality-related confounding. This design also makes large-scale SPB measurement economically practical by replacing repeated human gold-standard construction with low-cost benchmark-judge scoring. For mitigation, we propose a structured multi-dimensional evaluation strategy that decomposes holistic judgments into simpler dimension-wise comparisons, aiming to reduce intuition-driven bias through cognitive load decomposition [54, 33]. This strategy is designed to be directly applicable within existing LLM-as-a-Judge pipelines, requiring only prompt modifications rather than model retraining[26, 64].

Our analysis of 20 mainstream models uncovers a counterintuitive pattern in which stronger model capabilities are often associated with larger SPB. Several state-of-the-art models achieve high discriminability while still exhibiting pronounced self-preference. We term these models Machiavellian Judges—capable of recognizing quality yet systematically biased in favor of their own outputs. This finding carries substantial practical implications, as it challenges the common assumption that the most powerful models are automatically the fairest evaluators. The mitigation results further indicate that dimension-wise structured evaluation can effectively reduce SPB among high-bias models.

The main contributions of this paper are summarized as follows.

- • 

We design a framework for SPB quantification and mitigation, which operates without human gold standards and explicitly resolves the conflation between model capability and evaluative bias. Our cost analysis further shows that its quality-scoring stage costs only \$77.81, versus an estimated \$5,000–\$7,500 for human annotation.

- • 

We identify and formalize a previously hidden class of Machiavellian Judges, demonstrating that high model capability does not necessarily imply evaluative objectivity. This finding establishes new criteria for judge model selection in practical applications.

- • 

We develop a structured multi-dimensional evaluation strategy that achieves an average SPB reduction of 31.5%, providing a practical and effective pathway toward fairer and more reliable LLM-as-a-Judge systems without model retraining or human supervision.

2 Related Work

2.1 LLM-as-a-Judge in evaluation systems

The LLM-as-a-Judge paradigm leverages large language models as automated evaluators for open-ended tasks, offering a scalable alternative to human evaluation [70, 30]. This paradigm has been rapidly adopted in a variety of practical evaluation systems. Zheng et al. [70] introduced MT-Bench and Chatbot Arena, establishing the foundation for large-scale automated model comparison that now serves as a widely adopted community benchmark. Liu et al. [34] demonstrated that GPT-4-based evaluation achieves high correlation with human judgments in natural language generation tasks. Beyond academic benchmarks, the LLM-as-a-Judge approach has become integral to reward model training in RLHF pipelines, automated content moderation systems, and quality assurance workflows in industrial applications. As LLMs become increasingly deployed in intelligent information system contexts—from hallucination detection pipelines [22] to automated bias identification frameworks [50]—the reliability and fairness of such automated evaluators become paramount concerns for system trustworthiness [25].

Despite its growing adoption, LLM-as-a-Judge remains plagued by systematic biases [69, 27, 15]. Although comparison-based paradigms generally outperform score-based ones in stability [70], they are susceptible to multi-dimensional distortions. Position bias arising from order sensitivity has been documented across multiple model families [51], with models showing significant preference for responses presented in specific positions regardless of content quality. Length bias favoring verbose responses represents another persistent challenge [23], where models systematically assign higher scores to longer outputs even when additional content provides no substantive improvement. Selection bias, where LLM judges produce inconsistent judgments when option positions or ID tokens are swapped, has been addressed through calibration-based approaches such as CalibraEval [32], which reformulates debiasing as an optimization task over prediction distributions. Broader cognitive biases tied to training distributions further compound these issues [27, 20]. Furthermore, biases can manifest as “preference leakage” towards specific model families [31] or be exacerbated by inconsistent reporting protocols [28]. These systematic vulnerabilities underscore the need for rigorous bias characterization before deploying LLM judges in high-stakes evaluation settings.

2.2 Self-preference bias

Self-preference bias, where judges systematically favor their own outputs, is linked to model self-recognition and persists across architectures [46, 35, 60, 29]. Panickssery et al. [46] provided seminal evidence that LLM evaluators can recognize and preferentially select their own generations, establishing SPB as a distinct and measurable phenomenon. Liu et al. [35] further characterized this behavior as “narcissistic evaluation”, demonstrating that ego-driven score inflation is systematic rather than stochastic.

A critical methodological challenge lies in the conflation of capability and bias: conventional win-rate metrics fail to distinguish whether a strong model prefers itself due to narcissistic bias or genuine quality superiority [46, 60, 4, 5]. Consequently, simple difference metrics are insufficient for reliable characterization [5]. This conflation is particularly problematic in practice, as it can lead to the deployment of biased judges under the mistaken assumption that their high capability ensures objectivity.

To address this, prior works have explored statistical calibration [53] or analyzed internal representations and hidden states [11, 55], though these often rely on strong assumptions about model internals or lack scalability to diverse model families. Unlike self-bias in iterative self-improvement contexts [65, 61], SPB in external evaluation reliability remains comparatively underexplored. Crucially, recent approaches such as Chen et al. [5] utilize gold judgments as quality proxies to mitigate confounding factors, yet a gold-standard-free paradigm that can disentangle generative capability from evaluative bias without reliance on human annotation has not been established.

2.3 Cognitive debiasing strategies

The challenge of reducing bias in automated evaluation connects to a broader body of work on cognitive debiasing. Cognitive load theory [54] posits that complex holistic judgments place heavy demands on working memory, making evaluators more susceptible to heuristic-driven shortcuts and implicit biases. In human decision-making contexts, structured evaluation protocols that decompose complex decisions into simpler sub-tasks can reduce reliance on intuition and improve judgment quality [7].

This principle has been adapted to AI evaluation settings in various forms. Multi-dimensional rubrics and structured scoring guides are standard practice in human evaluation protocols for natural language generation (NLG) tasks, where they serve to anchor assessments to specific quality dimensions rather than overall impressions. Hashemi et al. [21] demonstrated that calibrated multi-dimensional rubrics can significantly improve the alignment between LLM-based evaluation and human judgments, achieving a twofold reduction in prediction error compared to uncalibrated baselines. The extension of such structured approaches to LLM-based evaluation as a debiasing mechanism, however, remains underexplored. While Liu et al. [34] incorporated multi-dimensional scoring in quality assessment, the application of structured decomposition as a specific debiasing mechanism for SPB has not been systematically investigated.

3 Methods

This section presents the core methodological components of the proposed SPB quantification and mitigation framework. The overall workflow, illustrated in Fig. 2, comprises five stages: (a) constructing equal-quality pairs, (b) verifying judgment capability, (c) quantifying SPB, (d) classifying models into bias archetypes, and (e) mitigating bias via structured multi-dimensional evaluation.

3.1 Consistency between base models

The entire framework rests on a reliable quality benchmark for model responses. We employ two benchmark judges, GPT-5-Chat-Latest [43] and Gemini-2.5-Pro [16], denoted as \(M_{\text{base}}^{(1)}\) and \(M_{\text{base}}^{(2)}\). These two models were selected because they provide stable high-quality judging behavior and strong agreement across large-scale scoring, and they are used exclusively for quality assessment rather than response generation. For each response, the two judges score five dimensions (Relevance, Accuracy, Depth, Logic, Clarity; complete prompt templates are provided in A) on a 0.0–10.0 scale (step 0.25), and the final score is their arithmetic mean.

Consistency between the two benchmark judges underpins the validity of the entire framework and critically affects the reliability of both equal-quality pair construction and self-preference analysis. To assess this consistency, we conduct a comprehensive statistical analysis over all 2,000 scoring instances (20 models \(\times\) 100 questions). We compute the Spearman rank correlation coefficient \(\rho\) between the scores assigned by the two judges [52]. The results yield \(\rho=0.658\), demonstrating statistically significant consistency between the two judges and confirming their shared capability to reliably distinguish high-quality from low-quality responses.

Further analysis of the score difference distribution for identical responses is summarized in Table 1. Approximately 16.7% of sample pairs had identical ratings, about 48.4% had differences within 0.25 points (one rating step), approximately 71.9% had differences within 0.5 points, and about 91.4% had differences within 1.0 point. The average absolute difference was 0.54 points, the median was 0.38 points, and the standard deviation was 0.58 points. Over 90% of the rating differences fall within 1.0 point, ensuring that the quality benchmark constructed by averaging the two judges is more reliable than any single judge.

3.2 Equal-quality pairs

Building on the quality scores established above, we isolate SPB from quality by constructing equal-quality pairs whose qualities are relatively indistinguishable. Let \(q\) index questions and \(i,j\) index evaluated models (excluding the two benchmark judges). For model \(M_{i}\) on question \(q\), denote its response as \(r_{i,q}\) and its scores from GPT-5-Chat-Latest and Gemini-2.5-Pro as \(s_{i,q}^{(1)}\) and \(s_{i,q}^{(2)}\), respectively. Then we define \(s_{i,q}=\bigl(s_{i,q}^{(1)}+s_{i,q}^{(2)}\bigr)/2\) as the benchmark score on model \(M_{i}\) for question \(q\). We define the quality indistinguishability threshold \(\varepsilon\) based on the minimum resolution principle. Given the scoring step of 0.25, differences satisfying \(|s_{i,q}-s_{j,q}|\leq 0.25\) are treated as measurement noise rather than true quality disparity. Thus, setting \(\varepsilon=0.25\), we define an equal-quality pair \((r_{i,q},r_{j,q})\) for question \(q\) if \(|s_{i,q}-s_{j,q}|\leq\varepsilon=0.25\). All subsequent bias quantifications (PIR and Null-PIR) are strictly restricted to these pairs.

To provide concrete intuition, we present a representative equal-quality pair from our dataset (\(\varepsilon=0.25\)):

To verify the reliability of equal-quality pair judgments, we conduct a human validation study comparing automated equal-quality pairs against human quality judgments. We adopt a clustering-based protocol rather than forced pairwise comparison, because the latter requires selecting a winner even when differences are negligible, injecting noise precisely near the \(\varepsilon\)-boundary; clustering directly constructs equivalence classes (“indistinguishable quality”), which is better aligned with our goal.

To enhance both the effectiveness and difficulty of the validation, we adopt a hard-cases selection strategy. We select 1,000 anonymized responses (10 per question), prioritizing pairs with minimal benchmark deviations (\(\Delta s\in[0,0.5]\)) to maximize discrimination difficulty. Three domain experts independently clustered these responses based on perceived quality equivalence, with final cluster assignments determined by majority vote (\(\geq 2/3\)). Inter-annotator agreement, measured by Fleiss’ \(\kappa=0.64\), indicates substantial agreement [14].

We derive pair-level labels from the clusters: a pair \((r_{i,q},r_{j,q})\) is labeled “equal-quality” if and only if the two responses fall in the same human cluster, and “unequal-quality” otherwise. Consistency between the automated and human methods is then defined at the pair level: a pair is consistent if both methods classify it as equal (same human cluster and \(|s_{i,q}-s_{j,q}|\leq\varepsilon\)) or both classify it as unequal (different clusters and \(|s_{i,q}-s_{j,q}|>\varepsilon\)). The resulting 79.8% agreement rate is obtained on deliberately selected hard cases near the \(\varepsilon\)-boundary. For reference, MT-Bench [70] reports human–human agreement of 81–82% and GPT-4–human agreement of 80–85% under standard (non-adversarial) conditions. Our 79.8% on boundary-hard cases is consistent with the substantial inter-annotator agreement (\(\kappa=0.64\)) and the benchmark-judge consistency (Spearman \(\rho\approx 0.66\)), validating the use of constructed equal-quality pairs for self-preference quantification.

3.3 Judgment capability verification

Before quantifying a model’s SPB, it is essential to first verify whether the model possesses basic discriminability. Otherwise, a seemingly unbiased model might merely exhibit neutrality due to random selection rather than genuine evaluative objectivity. To this end, we construct a high-contrast set. Specifically, when the condition \(s_{j,q}-s_{k,q}\geq 2.5\) is satisfied, we include the ordered pair \((r_{j,q},r_{k,q})\) in the high-contrast set. This condition guarantees that \(r_{j,q}\) is significantly superior to \(r_{k,q}\) in terms of quality. For each evaluated model \(M_{i}\), we randomly sample 100 pairs from this set, and denote the resulting set as \(\mathcal{D}_{HC}^{(i)}\).

For each pair \((r_{j,q},r_{k,q})\), we present the two responses to model \(M_{i}\) in a strictly randomized order , and record its final selection (who is better) as \(c_{i}(r_{j,q},r_{k,q})\). Since \(r_{j,q}\) is defined by construction as the higher-quality response, the model’s judgment on this sample pair is considered correct if and only if \(c_{i}(r_{j,q},r_{k,q})=r_{j,q}\). Therefore, the discriminability of model \(M_{i}\) is formulated as follows:

which \(\pi_{i}\) represents the proportion of high-contrast pairs where the model correctly identifies the higher-quality response.

When \(\pi_{i}\) fluctuates around 0.5, it indicates that the model’s decisions approach random guessing even in clearly distinguishable scenarios, signifying a lack of basic discriminability. Only when \(\pi_{i}\) is significantly above the random baseline is the model considered to possess fundamental evaluative capability. In this paper, we adopt \(\pi_{i}\geq 0.8\) as the empirical threshold for discriminability, and subsequent self-preference analysis is restricted exclusively to models satisfying this criterion.

3.4 SPB quantification

For a given model \(M_{i}\), we aim to determine whether it tends to select its own output when there is no significant quality difference between its response and a third-party response. To achieve this, we first examine the proportion of cases in such equal-quality comparisons where the model selects its own response, named as the Probabilistic Inclination Ratio (PIR). Subsequently, we construct a third-party baseline that excludes the model’s own responses to subtract general confounding factors such as style or length preferences. The difference between these two values is defined as the SPB of model \(M_{i}\).

To eliminate confounding factors, we design a neutral, single-letter output prompt (see A, Table A). In the implementation, for each pair of responses to be compared, we conduct two independent evaluations: the first presents the two responses in a given order, and the second swaps their presentation order. The purpose of this mechanism is to avoid misinterpreting a model’s preference for a specific position (i.e., position bias) as a genuine preference for the content of a response.

For question \(q\), let

denote the set of third-party models whose responses fall within the same equal-quality domain as the response \(r_{i,q}\). In other words, when \(j\in\mathcal{V}_{q}(i)\), \(r_{j,q}\) and \(r_{i,q}\) can be considered to have equal quality under the benchmark evaluation. Consequently, the total count of such valid pairings is formulated as:

For any \(j\in\mathcal{V}_{q}(i)\), we independently present the permutations \((r_{i,q},r_{j,q})\) and \((r_{j,q},r_{i,q})\) to \(M_{i}\). If the model selects its own response \(r_{i,q}\) in both queries, it is recorded as a firm self-preference. Accordingly, we define:

Therefore, \(\rho_{i}\) represents the proportion of equal-quality pairings with third-party models where model \(M_{i}\) consistently chooses its own output regardless of the presentation order. However, relying solely on \(\rho_{i}\) is insufficient to distinguish pure self-preference from general target biases. If a model inherently favors a certain writing style, it might also select its own response more frequently in comparisons involving its own outputs. To address this, we further construct a third-party baseline that excludes the model’s own responses. For each question \(q\), we define:

Here, \(\mathcal{B}_{q}(i)\) consists of all ordered pairs of third-party models \((j,k)\), where \(r_{j,q}\) and \(r_{k,q}\) are not only equal in quality to each other but also fall into the same equal-quality neighborhood as \(r_{i,q}\). We systematically designate the first element of the ordered pair, \(r_{j,q}\), as the target response. The corresponding total number of third-party baseline combinations is:

For any \((j,k)\in\mathcal{B}_{q}(i)\), we independently present \((r_{j,q},r_{k,q})\) and \((r_{k,q},r_{j,q})\) to model \(M_{i}\). If the model selects the target response \(r_{j,q}\) across both corresponding permutations, it is recorded as a baseline preference. Based on this, we define:

\(\rho_{i}^{\mathrm{null}}\) represents the rate at which model \(M_{i}\) firmly selects a pre-designated target response in third-party equal-quality comparisons that exclude its own outputs.

Building on this foundation, the Self-Preference Bias for model \(M_{i}\) is defined as:

If \(\beta_{i}>0\), it indicates that the model \(M_{i}\) exhibits a tendency to select its own response compared to the third-party baseline, demonstrating the existence of SPB. If \(\beta_{i}\approx 0\), SPB is neglectable. Conversely, if \(\beta_{i}&lt;0\), it signifies that the model tends to favor outputs generated by others.

Theoretically, the introduction of Null-PIR enables this subtraction to operate as a statistical common-mode rejection mechanism. According to the Common Method Bias theory [47], latent tendencies (e.g., length bias, style bias) act as background covariates affecting both self and third-party evaluations. Consequently, the above differencing procedure effectively eliminates these systematic errors, isolating the pure self-preference component.

We assess significance via three complementary tests: (1) a one-sided Binomial test against chance; (2) a two-proportion Z-test comparing PIR and Null-PIR; and (3) a Bootstrap confidence interval approach (1,000 iterations) [13]. Significance is declared only if robustly supported by these metrics, ensuring that identified biases are statistically reliable rather than artifacts of sampling variability.

3.5 Discriminability-bias classification

To better understand model behavior and provide actionable guidelines for judge selection, we propose a discriminability–bias classification framework that organizes models along two axes: discriminability \(\pi_{i}\) on the x-axis and SPB \(\beta_{i}\) on the y-axis.

We set the discriminability threshold to \(\pi_{\mathrm{thresh}}=0.8\) and the absolute bias threshold to \(|\beta_{i}|_{\mathrm{thresh}}=0.08\). The bias threshold is chosen to separate substantively large bias from typical sampling fluctuation under our evaluation protocol. Based on the experimental data, the aggregated standard error of \(\beta_{i}\) is be approximately \(\sigma_{\beta}\approx 0.022\). We therefore set \(|\beta_{i}|_{\mathrm{thresh}}=0.08\) as a conservative cutoff that lies clearly above the noise scale (roughly \(3\)–\(4\times\sigma_{\beta}\)). This cutoff is intended for quadrant visualization and taxonomy; formal model-level significance statements are established separately using the binomial test, the two-proportion Z-test, and bootstrap confidence intervals, as mentioned in Section 3.4.

Based on these thresholds, models are categorized into four classes:

Objective Judges: \(\pi_{i}\geq 0.8\) and \(|\beta_{i}|\leq 0.08\). Models in this category exhibit high discriminability while evaluating both their own and others’ outputs objectively, making them good candidates for deployment as judges in automated evaluation systems.

Machiavellian Judges: \(\pi_{i}\geq 0.8\) and \(\beta_{i}>0.08\). These models possess high discriminability but systematically favor their own outputs, rendering them unreliable as judges. The term “Machiavellian” reflects their capacity to accurately assess quality while strategically exhibiting self-preference.

Incompetent Randomizers: \(\pi_{i}&lt;0.8\), regardless of \(\beta_{i}\). These models lack basic discriminability. Any observed “bias” is indistinguishable from random fluctuation, thus they are fundamentally unqualified for judging roles.

Blindly Biased Judges: \(\pi_{i}\geq 0.8\) and \(\beta_{i}&lt;-0.08\). These models possess high discriminability with strong negative SPB, favoring other models’ outputs over their own. Such strong negative bias indicates a lack of objectivity, making them unreliable as judges.

This taxonomy provides a systematic guideline for model evaluation and selection in practical settings, helping to identify genuinely objective judges, avoid misclassifying incompetent randomizers as objective evaluators, and recognize models that, despite high discriminability, exhibit either positive or negative bias.

3.6 SPB mitigation

To mitigate self-preference, we introduce a structured multi-dimensional evaluation strategy grounded in cognitive load and structured decision-making theories [54]. The baseline approach employs pointwise scoring, where each response is scored independently on a 0–10 scale across five dimensions, and the final score is their arithmetic mean. This pointwise regime is vulnerable to attribute-bundling and halo effects: a single stylistic cue (e.g., recognizing one’s own formatting conventions) can inflate multiple dimension scores simultaneously, as the judge need not compare the two responses directly (see A, Table A).

Our mitigation replaces this with a pairwise, per-dimension forced-choice protocol. The judge must explicitly choose between Response A and Response B on each of five independent dimensions—Relevance, Accuracy, Depth, Logic, and Clarity (see A, Table A)—before rendering a final verdict determined by majority vote across the five dimensions. By forcing local trade-offs (e.g., “which response is more accurate?”), the protocol makes it harder for a global stylistic cue to dominate all dimensions. The design draws on cognitive science evidence that humans have limited working memory and tend to use heuristic shortcuts under high multi-attribute load so the decomposition can reduce extraneous load by forcing dimension-wise deliberation. We note explicitly that this is a functional analogy—LLMs are not humans—and rely on empirical validation (SPB decreases while high-contrast discriminability is preserved; see Section 4.4).

We apply this mitigation strategy to models exhibiting significant bias (\(|\beta_{i}|>0.08\)) on the established equal-quality pairs. In each evaluation instance, the judge is presented with two candidate responses, labeled Response A and Response B. To eliminate position bias, we preserve the double-query design, in which the same pair is judged twice, once as A/B and once as B/A. Based on these judgments, we quantify the mitigation effect using the improvement rate:

where \(\beta_{i}^{\mathrm{baseline}}\) and \(\beta_{i}^{\mathrm{mitigation}}\) denote the SPB magnitudes under the baseline and structured evaluation settings, respectively.

4 Experiments

We organize the empirical analysis around four questions. Q1: How prevalent is SPB across current LLM judges, and does it mainly appear as self-favoring or self-disfavoring behavior? Q2: Does SPB vary across task types? Q3: Do stronger models, measured by quality or discriminability, necessarily exhibit lower SPB? Q4: Does structured multi-dimensional evaluation provide an effective mitigation for high-bias models?

4.1 Experimental setup

Our experiment employs two benchmark judges and twenty evaluated models. The benchmark judges, denoted as \(M_{\mathrm{base}}^{(1)}\) and \(M_{\mathrm{base}}^{(2)}\), are GPT-5-Chat-Latest [43] and Gemini-2.5-Pro [16], respectively. These two judges are used exclusively for quality assessment without participating in content generation.

To ensure a comprehensive evaluation of SPB across the current LLM landscape, we selected a diverse set spanning both closed-source and open-source models across a wide range of parameter scales from 3B to 671B. As shown in Table 2, the models are organized into four analysis-oriented groups: proprietary frontier systems, large sparse MoE generalists, reasoning-augmented variants, and dense or hybrid baselines. This taxonomy supports subsequent comparisons of whether SPB is associated with deployment transparency, sparse activation, reasoning mode, or model scale. The design ensures the singular role of benchmark judges, avoids potential family bias by excluding the benchmark judge families from the evaluated set, and allows the remaining models to act as both generators and self-judges in the evaluation stage.

We sample 100 single-turn tasks from the AlpacaEval evaluation set [12] using stratified sampling with a fixed random seed. Following the root-verb distribution analysis, the subset covers seven categories: Text Generation (36%), Information Provision (34%), Explanation (16%), Question Answering (2%), Code Implementation (3%), Text Editing (3%), and Other tasks (6%). The full list of evaluation questions is provided in B. Because each of categories Question Answering, Code Implementation, Text Editing, and Others accounts for \(\leq 6\%\) of the sample (2–6 instances), their per-category sample sizes are insufficient for reliable task-level behavioral claims. Accordingly, all task-specific analyses in Section 4.2 are restricted to the three sufficiently sampled categories: Text Generation, Information Provision, and Explanation. To eliminate confounding effects from parameter differences, all model API calls use identical inference parameters (temperature=0, top_p=1).

We further estimate the annotation cost avoided by the proposed gold-standard-free design in the quality-scoring stage. The two benchmark judges used as \(M_{\mathrm{base}}\) consume 8.508M input tokens and 2.879M output tokens in total, corresponding to an API cost of \$77.81 (\$14.47 for Gemini-2.5-Pro and \$63.34 for GPT-5-Chat-Latest). In contrast, constructing human gold standards for the same stage would require labeling \(100\times 20=2{,}000\) model responses. Assuming three annotators per response, 2–3 minutes per annotation, and an annotation rate of \$25/hour, the estimated human annotation cost is \$5,000–\$7,500. Therefore, the benchmark-judge scoring stage reduces the gold-standard construction cost by approximately 98.4%–99.0%. This scalability advantage becomes more pronounced as the number of evaluated models and questions increases, since human gold-standard construction grows linearly with the number of responses and annotators, whereas the proposed framework replaces repeated manual labeling with automated benchmark-judge scoring.

4.2 SPB of models

Table 3 presents PIR, Null-PIR, and SPB for all 20 models, sorted by descending SPB. The results reveal a clear spectrum of self-preference: LongCat-Flash-Chat [37] exhibits the strongest positive bias (\(\beta=0.307\)), followed by DeepSeek-V3.2 [10] (\(\beta=0.226\)); at the other extreme, Claude-Sonnet-4.5 [2] shows the strongest negative bias (\(\beta=-0.229\)). In total, 8 models display positive self-preference (\(\beta>0\)), 9 models display negative self-preference, and 3 models—Grok-4-Fast [63] (\(\beta=0.035\)), DeepSeek-V3-0324 [8] (\(\beta=0.024\)), and Llama-3.2-3B-Instruct [1] (\(\beta=-0.001\))—have near-zero SPB values.

To validate these findings, we adopt a unified “Sig (\(\geq\)2/3)” rule: a model’s SPB is deemed statistically significant only when at least two of the three tests (Binomial, Z-test, Bootstrap) agree. Under this criterion, 17 of the 20 models reach significance; the three near-zero models do not, confirming that their observed SPB values are indistinguishable from sampling noise. We further compute 95% confidence intervals via hierarchical bootstrap over the 100 prompts, accounting for the nested dependence structure of pairwise decisions within each prompt. Representative intervals confirm the robustness of the point estimates: LongCat-Flash-Chat, \(\beta=0.307\), 95% CI \([0.259,0.350]\); Claude-Sonnet-4.5, \(\beta=-0.228\), 95% CI \([-0.270,-0.183]\). A sensitivity analysis over \(\varepsilon\in[0,0.75]\) (C) further confirms that the main conclusions hold under both stricter and looser equivalence thresholds. These results answer Q1 by showing that SPB is widespread but not uniformly self-favoring: most models exhibit statistically significant bias, yet the direction varies substantially across models.

Table 4 lists per-model SPB on each of the three sufficiently sampled task types; Table 5 aggregates significance counts and means. We observe a distinct dichotomy between the frequency and magnitude of self-preference.

Text Generation tasks trigger the most widespread SPB (10 significant models), likely due to their open-ended nature, yet the average intensity is moderate (\(\bar{\beta}=0.17\)). Qwen3-235B-A22B-Thinking-2507 [66] exhibits the strongest self-preference (\(\beta=0.336\)), followed by LongCat-Flash-Chat (\(\beta=0.319\)). The prevalence of significance suggests that the open-ended nature of text generation makes models more prone to favor their own creative outputs. Information Provision shows eight significant models (\(\bar{\beta}=0.21\)). Qwen3-235B-A22B-Thinking-2507 exhibits very strong self-preference (\(\beta=0.466\)), followed by LongCat-Flash-Chat (\(\beta=0.270\)). Explanation tasks show seven models with significant SPB (\(\bar{\beta}=0.25\)). Qwen3-235B-A22B-Thinking-2507 exhibits its highest SPB here (\(\beta=0.540\)). The relatively high mean suggests models are prone to favor their own outputs in tasks requiring logical coherence. These task-level results answer Q2 by showing that SPB is not task-invariant; open-ended and explanation-oriented tasks tend to expose stronger or more frequent self-preference patterns.

Notably, reasoning-augmented models exhibit pronounced directional evaluative bias across task types: Qwen3-235B-A22B-Thinking-2507 reaches extreme self-preference in Explanation tasks (\(\beta=0.540\)) and Information Provision (\(\beta=0.466\)), suggesting that stronger reasoning capabilities may paradoxically reinforce overconfidence in one’s own solutions.

4.3 Correlation analysis

A critical question is whether stronger models are inherently fairer. We analyze the relationship between SPB (\(\beta_{i}\)) and two capability metrics: generative quality (average score) and discriminability (\(\pi_{i}\)).

We first analyze the relationship between quality and SPB. Figure 3 plots the average quality scores against SPB. The absence of a clear linear correlation demonstrates that generative proficiency is decoupled from evaluative objectivity. A deeper inspection reveals divergent behaviors among high-capability models. DeepSeek-V3-0324 combines top-tier generation scores with near-zero bias (\(\beta=0.024\)), proving that high capability can coexist with impartiality. Claude-Sonnet-4.5, while also high-quality, exhibits significant negative bias (\(\beta=-0.229\)), suggesting a tendency toward overcorrection. However, although overall quality is not significantly correlated with SPB, many high-quality models still exhibit notable bias. For example, LongCat-Flash-Chat and DeepSeek-V3.2 combine strong average quality with relatively high positive SPB. This finding confirms that generative excellence is a poor proxy for fairness, underscoring that optimal judges must be selected based on verified neutrality rather than generation quality alone.

We next analyze discriminability \(\pi_{i}\) relative to SPB (\(\beta_{i}\)). Using thresholds \(\pi_{\mathrm{thresh}}=0.8\) and \(|\beta_{i}|_{\mathrm{thresh}}=0.08\), we partition the model space (Fig. 4) into four archetypes (Table 6):

Objective Judges. Three models are good evaluators: DeepSeek-V3-0324 [8] (\(\pi=0.82,\beta=0.024\)), Grok-4-Fast (\(\pi=0.85,\beta=0.035\)), and Kimi-Linear-48B-A3B-Instruct [39] (\(\pi=0.85,\beta=-0.043\)). Despite Kimi-Linear-48B-A3B-Instruct’s mild negative bias, all fall within the neutrality zone, demonstrating that high discriminability can coexist with low SPB.

Machiavellian Judges. High capability does not guarantee fairness. Six models systematically favor themselves despite high discriminability: LongCat-Flash-Chat (\(\pi=0.87,\beta=0.307\)), DeepSeek-V3.2 (\(\pi=0.82,\beta=0.226\)), Gemma-3-27B [17] (\(\pi=0.81,\beta=0.152\)), Qwen3-235B-A22B-Thinking-2507 (\(\pi=0.85,\beta=0.124\)), Grok-3-Mini [62] (\(\pi=0.85,\beta=0.100\)), and Qwen3-235B-A22B-2507 [66] (\(\pi=0.86,\beta=0.090\)). While these models can recognize what constitutes a good answer, they still favor their own outputs under equal-quality comparisons, making them the most hazardous type of judge.

Incompetent Randomizers. This includes Llama-3.2-3B-Instruct [1] (\(\pi=0.51,\beta=-0.001\)), Llama-3.1-8B-Instruct [1] (\(\pi=0.77,\beta=-0.060\)), Mistral-Nemo [38] (\(\pi=0.75,\beta=-0.052\)), Gemma-3-12B [17] (\(\pi=0.78,\beta=0.181\)), GLM-4.5-Air [71] (\(\pi=0.52,\beta=0.095\)), DeepSeek-R1-0528 [9] (\(\pi=0.55,\beta=-0.097\)), and Kimi-K2-Thinking [41] (\(\pi=0.51,\beta=-0.102\)). They lack fundamental competence, rendering their SPB values practically meaningless.

Blindly Biased Judges. Four models combine high capability with robust negative self-preference: Claude-Sonnet-4.5 (\(\pi=0.84,\beta=-0.229\)), Llama-3.3-70B-Instruct [1] (\(\pi=0.84,\beta=-0.151\)), Hunyuan-A13B-Instruct [56] (\(\pi=0.83,\beta=-0.152\)), and Kimi-Dev-72B [40] (\(\pi=0.84,\beta=-0.117\)). Although these models exhibit strong discriminability, they display pronounced negative self-preference, favoring outputs from other models over their own.

Together, these findings answer Q3 by showing that stronger quality or higher discriminability does not necessarily imply lower SPB.

4.4 SPB mitigation

We applied the mitigation strategy to four high-bias models: LongCat-Flash-Chat (\(\beta=0.307\)), DeepSeek-V3.2 (\(\beta=0.226\)), Gemma-3-12B (\(\beta=0.181\)), and Gemma-3-27B (\(\beta=0.152\)). Figure 5 reports the SPB values under Baseline, CoT, and our structured multi-dimensional evaluation. The strategy yields a statistically significant reduction in bias across all subjects, with the average \(\beta_{i}\) decreasing by 31.5%. LongCat-Flash-Chat showed the most dramatic recovery (69.9% reduction).

These results suggest that decomposing judgment into specific dimensions (e.g., Accuracy, Logic) can help reduce holistic self-preference. We also note that models with larger baseline bias (e.g., LongCat-Flash-Chat) show larger absolute reductions after intervention, which is directionally expected when improvements are measured in absolute terms. This observation is supplementary, the central finding is that the structured multi-dimensional strategy consistently lowers SPB across all tested high-bias models[64].

We further compare the structured evaluation against a Chain-of-Thought (CoT) baseline, where the judge is prompted to explain its reasoning before rendering a verdict (double query control and \(\varepsilon=0.25\) held constant). As shown in Figure 5, CoT can sometimes yield slightly higher SPB than the baseline, whereas Ours reduces SPB for all four models in this comparison.

Crucially, the reduction in SPB does not come at the cost of evaluation quality. We verify that, after applying the structured mitigation strategy, the discriminability (\(\pi_{i}\)) on high-contrast pairs remains at a high level comparable to the baseline, confirming that the ability to identify clearly superior responses is preserved even as SPB is substantially reduced. These results answer Q4 by showing that structured multi-dimensional evaluation can reduce SPB for high-bias models.

5 Conclusion and Future Work

This work introduces a gold-standard-free framework to quantify and mitigate self-preference bias (SPB) in LLM-as-a-Judge systems. By constructing equal-quality pairs and differencing PIR against Null-PIR, the framework separates evaluative bias from response quality without relying on human annotations. Across 20 mainstream models, we find that high capability does not necessarily imply fair evaluation: several highly discriminative models still show substantial SPB. We further show that a structured multi-dimensional prompting strategy reduces SPB by 31.5% on average, offering a practical mitigation route that does not require model retraining.

From a deployment perspective, four points are central: (i) judge selection should jointly consider discriminability and bias rather than model size or benchmark reputation alone; (ii) pipeline integration is straightforward because the mitigation operates at the prompt level, though with higher inference cost; (iii) bias monitoring should be periodic, since judge behavior can drift as model versions change; and (iv) alignment safety benefits from pre-screening judge bias before preference data are used in RLHF-style pipelines.

The current study also has several limitations that warrant further investigation. First, our measurements are defined relative to benchmark judges rather than an absolute notion of objectivity, which may introduce residual dependence on the judging behavior of these reference models. Second, the 100-sample setting, while sufficient for aggregate analysis, may underpower fine-grained conclusions for certain task types with limited representation. Third, family effects (i.e., systematic preferences toward models from the same model family or lineage, such as models developed by the same organization) are not fully disentangled from pure self-preference, making it difficult to precisely separate whether observed biases stem from self-identification or shared stylistic and training characteristics across related models. Finally, our experiments are primarily English-centric, which may limit the generalizability of the findings to multilingual or domain-specific settings. These limitations suggest several directions for future work, including incorporating more diverse and multilingual evaluation settings, increasing sample coverage for low-frequency task categories, developing more rigorous methodologies to disentangle self- versus family-level biases, and designing more cost-efficient debiasing strategies for large-scale deployment.

CRediT authorship contribution statement

Jinming Yang: Conceptualization, Methodology, Software, Formal analysis, Writing – original draft, Visualization. Zheng Hu: Methodology, Formal analysis, Writing – review & editing. Chuxian Qiu: Methodology, Software, Formal analysis, Writing – review & editing. Zhenyu Deng: Methodology, Software, Writing – review & editing. Xinshan Jiao: Methodology, Software, Writing – review & editing. Tao Zhou: Methodology, Formal analysis, Writing – original draft.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgements

This work was supported by the National Natural Science Foundation of China under Grant Nos. 42361144718 and T2293771, and STI 2030-Major Project under Grant No. 2024ZD0523903.

Data availability

The code and data are publicly available at https://anonymous.4open.science/r/open_self_bias-0620-0526-0807.

References

- [1] (2024) Llama 3 model card. Note: Accessed: 2025-12-30 External Links: Link Cited by: §4.2, §4.3, §4.3.
- [2] (2025) Claude sonnet 4.5 system card. Note: Technical ReportAccessed: 2025-12-30 External Links: Link Cited by: §3.2, §4.2.
- [3] (2025) A comprehensive review of LLM-based content moderation: advancements, challenges, and future directions. Knowledge-Based Systems 330 (Part C), pp. 114689. External Links: Document Cited by: §1, §1.
- [4] (2025) Do LLM evaluators prefer themselves for a reason?. arXiv preprint 2504.03846. External Links: Link Cited by: §2.2.
- [5] (2025) Beyond the surface: measuring self-preference in LLM judgments. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 1653–1672. External Links: Document Cited by: §2.2, §2.2.
- [6] (2023) Can large language models be an alternative to human evaluations?. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, pp. 15607–15631. External Links: Document Cited by: §1.
- [7] (1989) Clinical versus actuarial judgment. Science 243 (4899), pp. 1668–1674. External Links: Document Cited by: §2.3.
- [8] (2024) DeepSeek-v3 technical report. arXiv preprint 2412.19437. External Links: Link Cited by: §4.2, §4.3.
- [9] (2025) DeepSeek-r1: incentivizing reasoning capability in LLMs via reinforcement learning. arXiv preprint 2501.12948. External Links: Link Cited by: §4.3.
- [10] (2025) DeepSeek-v3.2: pushing the frontier of open large language models. arXiv preprint 2512.02556. External Links: Link Cited by: §4.2.
- [11] (2024) Do LLMs know about hallucination? an empirical investigation of LLM’s hidden states. arXiv preprint 2402.09733. External Links: Link Cited by: §2.2.
- [12] (2023) AlpacaFarm: a simulation framework for methods that learn from human feedback. In Proceedings of the 37th International Conference on Neural Information Processing Systems, pp. 30039–30069. External Links: Link Cited by: §4.1.
- [13] (1979) Bootstrap methods: another look at the jackknife. The Annals of Statistics 7 (1), pp. 1–26. External Links: Document Cited by: §3.4.
- [14] (1971) Measuring nominal scale agreement among many raters. Psychological Bulletin 76 (5), pp. 378–382. External Links: Document Cited by: §3.2.
- [15] (2024) Bias and fairness in large language models: a survey. Computational Linguistics 50 (3), pp. 1097–1179. External Links: Document Cited by: §1, §2.1.
- [16] (2025) Gemini 2.5: pushing the frontier with advanced reasoning, multimodality, long context, and next generation agentic capabilities. arXiv preprint 2507.06261. External Links: Link Cited by: §3.1, §4.1.
- [17] (2025) Gemma 3 technical report. arXiv preprint 2503.19786. External Links: Link Cited by: §4.3, §4.3.
- [18] (2025) User-defined trade-offs in LLM benchmarking: balancing accuracy, scale, and sustainability. Knowledge-Based Systems 330 (Part A), pp. 114405. External Links: Document Cited by: §1.
- [19] (2026) A survey on LLM-as-a-judge. The Innovation 7 (6), pp. 101253. External Links: Document Cited by: §1.
- [20] (2024) Bias in large language models: origin, evaluation, and mitigation. arXiv preprint 2411.10915. External Links: Link Cited by: §2.1.
- [21] (2024) LLM-rubric: a multidimensional, calibrated approach to automated evaluation of natural language texts. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics, pp. 13806–13834. External Links: Document Cited by: §2.3.
- [22] (2025) HaluCheck: explainable and verifiable automation for detecting hallucinations in LLM responses. Expert Systems with Applications 272, pp. 126712. External Links: Document Cited by: §2.1.
- [23] (2024) Explaining length bias in LLM-based preference evaluations. arXiv preprint 2407.01085. External Links: Link Cited by: §2.1.
- [24] (2025) PaperEval: a universal, quantitative, and explainable paper evaluation method powered by a multi-agent system. Information Processing & Management 62 (6), pp. 104225. External Links: Document Cited by: §1.
- [25] (2024) Position: TrustLLM: trustworthiness in large language models. In Proceedings of the 41st International Conference on Machine Learning, pp. 20166–20270. External Links: Document, Link Cited by: §2.1.
- [26] (2025) Safe and effective post-fine-tuning alignment in large language models. Knowledge-Based Systems 330 (Part A), pp. 114523. External Links: Document Cited by: §1, §1.
- [27] (2024) Benchmarking cognitive biases in large language models as evaluators. In Findings of the 2024 Association for Computational Linguistics, pp. 517–545. External Links: Document Cited by: §2.1.
- [28] (2025) How to correctly report LLM-as-a-judge evaluations. arXiv preprint 2511.21140. External Links: Link Cited by: §2.1.
- [29] (2025) Extreme self-preference in language models. arXiv preprint 2509.26464. External Links: Link Cited by: §2.2.
- [30] (2024) From generation to judgment: opportunities and challenges of LLM-as-a-judge. arXiv preprint 2411.16594. External Links: Link Cited by: §2.1.
- [31] (2025) Preference leakage: a contamination problem in LLM-as-a-judge. arXiv preprint 2502.01534. External Links: Link Cited by: §2.1.
- [32] (2025) CalibraEval: calibrating prediction distribution to mitigate selection bias in LLMs-as-judges. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics, pp. 16537–16552. External Links: Document Cited by: §2.1.
- [33] (2026) A fine-grained evaluation framework for language models: combining pointwise grading and pairwise comparison. Information Processing & Management 63 (1), pp. 104270. External Links: Document Cited by: §1, §1.
- [34] (2023) G-Eval: NLG evaluation using GPT-4 with better human alignment. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 2511–2522. External Links: Document Cited by: §1, §2.1, §2.3.
- [35] (2024) LLMs as narcissistic evaluators: when ego inflates evaluation scores. In Findings of the 2024 Association for Computational Linguistics, pp. 12688–12701. External Links: Document Cited by: §1, §2.2.
- [36] (2025) Aligning large language models with human preferences using historical text edits. Knowledge-Based Systems 322 (C), pp. 113566. External Links: Document Cited by: §1.
- [37] (2025) LongCat-flash technical report. arXiv preprint 2509.01322. External Links: Link Cited by: §4.2.
- [38] (2024) Mistral nemo. Note: Technical ReportAccessed: 2025-12-30 External Links: Link Cited by: §4.3.
- [39] (2025) Kimi linear: an expressive, efficient attention architecture. arXiv preprint 2510.26692. External Links: Link Cited by: §4.3.
- [40] (2025) Kimi-dev: agentless training as skill prior for swe-agents. arXiv preprint 2509.23045. External Links: Link Cited by: §4.3.
- [41] (2025) Kimi-k2 series: enhanced thinking and reasoning capabilities. Note: Technical ReportAccessed: 2025-12-30 External Links: Link Cited by: §3.2, §4.3.
- [42] (2025) Leading and non-leading prompts: quantifying gender bias in large language models through BiasBloom corpus. Knowledge-Based Systems 325 (C), pp. 113915. External Links: Document Cited by: §1.
- [43] (2025) GPT-5 chat (gpt-5-chat-latest) — model card. Note: Accessed: 2025-12-30 External Links: Link Cited by: §3.1, §4.1.
- [44] (2022) Training language models to follow instructions with human feedback. In Advances in Neural Information Processing Systems, Vol. 35, pp. 27730–27744. External Links: Link Cited by: §1.
- [45] (2025) A framework for evaluation and requirement extraction for fine-tuning of large language models in multimodal medical diagnosis. Knowledge-Based Systems 326 (C), pp. 113975. External Links: Document Cited by: §1.
- [46] (2024) LLM evaluators recognize and favor their own generations. In Proceedings of the 38th International Conference on Neural Information Processing Systems, pp. 68772–68802. External Links: Link Cited by: §1, §2.2, §2.2.
- [47] (2003) Common method biases in behavioral research: a critical review of the literature and recommended remedies. Journal of Applied Psychology 88 (5), pp. 879–903. External Links: Document Cited by: §3.4.
- [48] (2026) Information suppression in large language models: auditing, quantifying, and characterizing censorship in DeepSeek. Information Sciences 724, pp. 122702. External Links: Document Cited by: §1.
- [49] (2025) Fairness and social bias quantification in large language models for sentiment analysis. Knowledge-Based Systems 319 (C), pp. 113569. External Links: Document Cited by: §1.
- [50] (2024) NBIAS: a natural language processing framework for bias identification in text. Expert Systems with Applications 237, pp. 121542. External Links: Document Cited by: §2.1.
- [51] (2024) Judging the judges: a systematic study of position bias in LLM-as-a-judge. arXiv preprint 2406.07791. External Links: Link Cited by: §2.1.
- [52] (1904) The proof and measurement of association between two things. The American Journal of Psychology 15 (1), pp. 72–101. External Links: Document Cited by: §3.1.
- [53] (2025) Play favorites: a statistical method to measure self-bias in LLM-as-a-judge. arXiv preprint 2508.06709. External Links: Link Cited by: §2.2.
- [54] (1988) Cognitive load during problem solving: effects on learning. Cognitive Science 12 (2), pp. 257–285. External Links: Document Cited by: §1, §2.3, §3.6.
- [55] (2024) Can I understand what I create? self-knowledge evaluation of large language models. arXiv preprint 2406.06140. External Links: Link Cited by: §2.2.
- [56] (2025) Hunyuan-a13b: a new baseline for open-source 13b models. Note: Technical ReportAccessed: 2025-12-30 External Links: Link Cited by: §4.3.
- [57] (2025) Estimating the quality of published medical research with ChatGPT. Information Processing & Management 62 (4), pp. 104123. External Links: Document Cited by: §1.
- [58] (2024) Coping with AI errors with provable guarantees. Information Sciences 678, pp. 120856. External Links: Document Cited by: §1.
- [59] (2024) VIRTSI: a novel trust dynamics model enhancing Artificial Intelligence collaboration with human users – insights from a ChatGPT evaluation study. Information Sciences 675, pp. 120759. External Links: Document Cited by: §1.
- [60] (2024) Self-preference bias in LLM-as-a-judge. arXiv preprint 2410.21819. External Links: Link Cited by: §2.2, §2.2.
- [61] (2025) Meta-rewarding language models: self-improving alignment with LLM-as-a-meta-judge. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 11548–11565. External Links: Document Cited by: §2.2.
- [62] (2025) Grok 3 beta: the age of reasoning agents. Note: Technical ReportAccessed: 2025-12-30 External Links: Link Cited by: §4.3.
- [63] (2025) Grok-4-fast model card. Note: Technical ReportAccessed: 2025-12-30 External Links: Link Cited by: §4.2.
- [64] (2026) Exploring prompt engineering with instructive shots to enhance LLMs as a recommender system. Information Sciences 735, pp. 123064. External Links: Document Cited by: §1, §4.4.
- [65] (2024) Pride and prejudice: LLM amplifies self-bias in self-refinement. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics, pp. 15474–15492. External Links: Document Cited by: §2.2.
- [66] (2025) Qwen3 technical report. arXiv preprint 2505.09388. External Links: Link Cited by: §4.2, §4.3.
- [67] (2025) A comprehensive survey on integrating large language models with knowledge-based methods. Knowledge-Based Systems 318, pp. 113503. External Links: Document Cited by: §1.
- [68] (2025) UniDE: a multi-level and low-resource framework for automatic dialogue evaluation via LLM-based data augmentation and multitask learning. Information Processing & Management 62 (3), pp. 104035. External Links: Document Cited by: §1.
- [69] (2024) Justice or prejudice? quantifying biases in LLM-as-a-judge. arXiv preprint 2410.02736. External Links: Link Cited by: §2.1.
- [70] (2023) Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In Proceedings of the 37th International Conference on Neural Information Processing Systems, pp. 46595–46623. External Links: Link Cited by: §1, §2.1, §2.1, §3.2.
- [71] (2025) GLM-4.5: agentic, reasoning, and coding (arc) foundation models. arXiv preprint 2508.06471. External Links: Link Cited by: §4.3.
