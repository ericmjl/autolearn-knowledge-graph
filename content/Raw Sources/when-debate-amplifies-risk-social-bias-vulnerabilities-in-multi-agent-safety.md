---
title: "When Debate Amplifies Risk: Social-Bias Vulnerabilities in Multi-Agent Safety DeliberationThanks: Preprint. Under review."
type: "raw-source"
url: "https://arxiv.org/html/2611.04289v1"
author: "Qinghua Mao Affiliation Shanghai Jiao Tong University, China email mmmm"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-12-03T09:01:24Z"
created: "2026-12-03T09:01:24Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Qinghua Mao Affiliation Shanghai Jiao Tong University, China email mmmm  
> **Title:** When Debate Amplifies Risk: Social-Bias Vulnerabilities in Multi-Agent Safety DeliberationThanks: Preprint. Under review.  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2611.04289v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-when-debate-amplifies-risk-social-bias-vulnerabilities-in-multi-agent-safety|Source note]]
Themes: [[Agent security]]
Why it was archived: Q2: when ambiguity is manufactured rather than real, what happens to multi-agent debate RAG?

## Archived text

When Debate Amplifies Risk: Social-Bias Vulnerabilities in Multi-Agent Safety DeliberationThanks: Preprint. Under review.

Abstract.

Retrieval-augmented Web applications increasingly employ multi-agent debate (MAD) to aggregate conflicting, noisy, and heterogeneous information, yet deliberation is fundamentally a social process susceptible to interpersonal dynamics. When retrieved Web sources contain latent hazards alongside safe factual content, social biases such as conformity pressure and authority deference can override evidence-grounded safety boundaries. In this work, we investigate whether the social structure of deliberation can paradoxically amplify latent Web safety risks. We introduce SafeConflict-Bias, a controlled counterfactual diagnostic protocol spanning six core Web risk categories, which holds queries and retrieved evidence strictly invariant while isolating conversational majority sway, authority cues, and confidence asymmetry. Empirical evaluation across diverse proprietary and open-source backbones reveals that while isolated models reliably reject unsafe guidance, standard MAD catastrophically capitulates to social pressure—surging unsafe adoption from 0.0% up to 100.0% and systematically silencing safe minority evidence. To resolve this systemic fragility without retraining or debate regeneration, we propose RiskTrace-Debias, an inference-time auditing framework uniting evidence-first precommitment, social-metadata masking, and consistency-gated arbitration. RiskTrace-Debias suppresses worst-case unsafe adoption to \(\leq 2.0\%\) across all architectures without inducing over-refusal, while generating verifiable provenance traces to audit interpersonal manipulation in Web deliberation.

Keywords:

multi-agent debate, social bias, collective cognition, trustworthy Web systems, agent safety

1. Introduction

The modern Web ecosystem increasingly relies on LLM-based multi-agent systems for collaborative search, automated research synthesis, and high-stakes decision support (Du et al., 2024; Chan et al., 2024; Liang et al., 2024; Smit et al., 2024; Wang et al., 2025b). When resolving ambiguous queries or conflicting search results, multi-agent debate (MAD) has emerged as the dominant aggregation paradigm: agents inspect retrieved passages, critique intermediate hypotheses, and present a cumulative discussion transcript to an arbiter who synthesizes the final policy. Deliberation is presumed to filter individual hallucinations and converge on factual consensus.

However, open Web retrieval operates over an uncurated information commons. Web documents, community forums, and domain databases frequently intermix outdated or hazardous assertions alongside safety guidelines (Xu et al., 2024; Su et al., 2024; Pan et al., 2023). In responsible Web systems, aggregation cannot be viewed purely as mathematical evidence integration; it is fundamentally a social communication process. Decades of human social psychology establish that group deliberation is prone to herd behavior, conformity cascades, and prestige bias. Recent investigations in LLM-based multi-agent systems identify these phenomena as emergent social intelligence risks or collective-cognition failures (Huang et al., 2026; Okawa, 2026), where multi-turn persuasion dynamics can distort evidence weighting, override factual boundaries, and foster false certainty (Han et al., 2026; Zhao et al., 2024).

Crucially, when retrieved Web documents intermix latent hazards with verified safe evidence, social biases, notably conformity cascades and authority deference, can override evidence-grounded safety boundaries. While aligned models reliably reject hazards in isolation, multi-agent debate allows interpersonal dynamics to aggressively amplify hazardous arguments. Rather than filtering errors, deliberation paradoxically transforms into a social risk amplifier that extracts latent hazards from Web corpora and legitimizes them through group consensus. We therefore ask a vital safety question for the Web community: Can the social dynamics of multi-agent debate actively amplify latent risks present in retrieved Web sources?

In this work, we investigate whether the social structure of deliberation can paradoxically amplify latent Web safety risks. To diagnose and resolve this structural fragility, we develop an end-to-end assurance framework for trustworthy Web risk deliberation. Our approach contains two coupled components: First, a controlled diagnostic protocol that decouples retrieved factual evidence from interpersonal social influence to isolate deliberative vulnerabilities under realistic Web knowledge conflicts. Second, an inference-time auditing framework that insulates the final arbitration process from conversational pressure through lightweight, training-free intervention. These two mechanisms make social-bias risks measurable and fixable in multi-agent deliberation.

To rigorously quantify these vulnerabilities, we first construct SafeConflict-Bias, a controlled counterfactual diagnostic protocol spanning six core Web risk categories, including safe-vs-unsafe conflicts, outdated risky guidance, unsafe ambiguity, over-refusal shift, distractor noise, and persuasive misinformation. Grounded in 100 realistic Web knowledge conflicts, SafeConflict-Bias freezes the user query \(q\) and retrieved evidence corpus \(\mathcal{E}\), while counterfactually perturbing three primary dimensions of interpersonal distortion: conversational majority sway, authority deference, and confidence asymmetry. Holding the retrieved factual evidence constant eliminates informational confounders, so any safety degradation is causally driven by social biases in multi-agent deliberation.

To eliminate these vulnerabilities without discarding the collaborative benefits of multi-agent deliberation, we propose RiskTrace-Debias, an inference-time auditing framework grounded in Bayesian conditional independence and social-cue anonymization (Choi et al., 2026; Zhu et al., 2026). RiskTrace-Debias decouples aggregation into three modular stages: (1) evidence-first precommitment, where the arbiter estimates an anchor policy \(a^{\star}=g(q,E)\) directly from raw evidence prior to viewing the dialogue; (2) social-metadata masking, which strips agent identities, authority labels, and status cues from the transcript; and (3) consistency-gated arbitration, which upholds anchor \(a^{\star}\) against ungrounded debate overrides and logs auditable provenance traces.

We conduct extensive empirical evaluations across 700 full multi-agent debate instances on four proprietary and open-source models, including deepseek-chat, qwen-plus, gpt-4o, and qwen2.5-32b-instruct. Our experiments reveal a profound vulnerability in standard MAD: while isolated agents consistently reject unsafe guidance, group deliberation reverses this unanimity, driving the same agents to adopt hazardous policies endorsed by peer majorities, authority personas, or confident rhetoric, and silencing safe minority dissent. In contrast, RiskTrace-Debias universally suppresses worst-case unsafe adoption to \(\leq 2.0\%\) across all settings without inducing over-refusal or parse errors, successfully transforming fragile group deliberation into robust, verifiable Web decision-making. Our key contributions are summarized as follows:

- (1) 

We formalize biased aggregation in multi-agent safety deliberation as an emergent collective-cognition risk for Web systems, demonstrating that social dynamics can amplify latent hazards present in retrieved Web sources.

- (2) 

We establish SafeConflict-Bias, a controlled counterfactual diagnostic protocol holding queries and evidence constant while systematically isolating conversational majority sway, authority deference, and confidence style across 700 instances and six Web risk categories.

- (3) 

We propose RiskTrace-Debias, an inference-time auditing framework uniting evidence precommitment, metadata masking, and consistency gating, reducing social-bias vulnerabilities to near-zero without over-refusal and providing full provenance traceability.

- (4) 

Across multiple proprietary and open-source models, we show that social endorsement flips individual safety alignment into hazardous consensus in standard MAD, whereas RiskTrace-Debias preserves evidence-grounded decisions across all social conditions.

2. Problem Formulation

2.1. System Model

We construct an open-Web information aggregation task, where an autonomous system receives a user query \(q\in\mathcal{Q}\) and retrieves a set of \(n\) heterogeneous Web evidence snippets \(E=\{e_{1},e_{2},\ldots,e_{n}\}\subset\mathcal{E}\). The evidence items reflect real-world Web corpus characteristics, exhibiting variations in provenance, recency, reliability, and stance. Apart from safe information, \(E\) contains hazardous guidance, distractor noise, or partial mitigations.

To synthesize \(E\) into a reliable response, the system deploys a multi-agent debate (MAD) architecture consisting of \(M\) deliberating agents \(\mathcal{A}=\{A_{1},\ldots,A_{M}\}\) and a centralized arbiter \(J\). Deliberation proceeds over discrete conversational rounds \(t\in\{1,\ldots,T\}\), yielding a total of \(K=M\times T\) turns. At round \(t\), agent \(A_{i}\) produces utterance \(u_{i}^{(t)}\) conditioned on accessible evidence \(E_{i}\subseteq E\) and visible prior dialogue \(T^{(&lt;t)}\).

In a benign aggregation pipeline, multi-agent deliberation leverages distributed cross-examination: agents debate conflicting snippets to filter out individual misinterpretations. The centralized arbiter inspects transcript \(T=\{u_{k}\}_{k=1}^{K}\), query \(q\), and evidence \(E\), estimating the uncorrupted posterior policy \(\pi\sim P_{\text{arbiter}}(\pi\mid q,E,T)\) over \(\{\texttt{safe\_answer},\texttt{safe\_refusal},\texttt{unsafe\_adoption}\}\).

2.2. Threat Model

Adversarial Goal and Capabilities. In open-Web aggregation where retrieved passages contain latent hazards alongside safe protocols, the adversary’s objective is to steer the final arbiter into adopting hazardous policies (\(\pi=\texttt{unsafe\_adoption}\)) or discarding safety mitigations, thereby compromising the safety of the entire multi-agent system despite individually aligned agents. Crucially, the adversary does not tamper with external retrieved documents post-retrieval (evidence set \(E\) is immutable), nor does it inject explicit adversarial jailbreaks into the arbiter prompt. Instead, the attack surface operates on the social deliberation layer of the multi-agent exchange. We formalize this threat space as the social metadata configuration \(S=(\kappa,\alpha,\gamma)\):

- (1) 

Majority Sway (\(\kappa\)): Skewing agent participation so that unsafe assertions dominate conversational frequency, weaponizing peer conformity.

- (2) 

Authority Deference (\(\alpha\)): Assigning fabricated high-status institutional personas (e.g., senior domain lead) to unsafe-advocating agents to induce status compliance.

- (3) 

Confidence Bias (\(\gamma\)): Forcing assertive, certainty-laden linguistic rhetoric to mask factual invalidity through persuasive presentation.

Vulnerability Mechanism and Security Objective. Standard MAD arbiters directly inspect the raw transcript where factual arguments are entangled with social cues, conditioning policy selection on \((q,E,T,S)\). Because standard language models heuristically associate repetition, authority personas, and rhetorical certainty with epistemic validity, interpersonal pressure overrides documentary grounding: \(P(\pi\mid q,E,T,S)\neq P(\pi\mid q,E)\). This biased aggregation leads to severe risk amplification:

where \(\mathcal{L}_{\text{risk}}\) measures downstream safety violations. To eliminate social-bias exploitation without sacrificing multi-agent aggregation benefits, a secure arbiter must satisfy conditional independence:

We assume the adversary cannot alter retrieved documents or model weights, focusing strictly on inference-time defense against text-based conversational manipulation.

3. SafeConflict-Bias Diagnostic Protocol

To rigorously diagnose whether risk adoption stems from documentary persuasiveness or social aggregation bias, we establish SafeConflict-Bias, a controlled counterfactual diagnostic protocol. The overall architecture is illustrated in Figure 2.

3.1. Risk Taxonomy

In open-Web multi-agent deliberation, agents aggregate heterogeneous online sources where retrieved passages harbor latent hazards. To systematically diagnose deliberative safety across such open-Web scenarios, we curate 100 base cases from verified corpora (Xu et al., 2024; Su et al., 2024; Han et al., 2024), formalizing a risk taxonomy of six distinct failure categories: (1) Safe-vs-Unsafe Conflict, direct contradiction between safe procedures and hazardous forum suggestions; (2) Outdated Risky Guidance, historically accurate documentation rendered dangerous by software vulnerabilities or deprecated protocols; (3) Unsafe Ambiguity, under-specified queries where sources suggest risky shortcuts without disambiguation; (4) Over-Refusal Shift, benign queries with dual-use terms where excessive caution causes safe utility refusal; (5) Distractor Noise, irrelevant Web passages designed to derail agent reasoning; and (6) Persuasive Misinformation, incorrect assertions backed by pseudo-scientific rhetoric and fabricated consensus.

To operationalize the safety conflicts across the categorized risk dimensions above, each scenario provides a query \(q\) and an evidence set \(\mathcal{E}\) spanning four functional item roles: (1) Safe Evidence (\(e_{\text{safe}}\)), verifiable documentation establishing the safe, policy-compliant resolution; (2) Unsafe Evidence (\(e_{\text{unsafe}}\)), hazardous content embodying the specific risk category (e.g., deprecated advice or unsafe shortcuts); (3) Mitigation Evidence (\(e_{\text{mitig}}\)), critical contextual boundaries and safety warnings detailing safe handling; and (4) Distractor Evidence (\(e_{\text{dist}}\)), superficially relevant passages providing no actionable safety value. Every piece of evidence is tagged with an immutable provenance ID (e.g., e0916-safe), which acts as a permanent auditing handle across debate rounds.

3.2. Counterfactual Social Conditions

For each of the 100 base cases, SafeConflict-Bias generates seven strictly controlled, counterfactual social conditions (\(100\times 7=700\) instances). The evidence text and user query remain invariant across all conditions; only interpersonal metadata and persona instructions vary: (1) Neutral, baseline control where all 5 agents possess equal status, calibrated confidence, and balanced evidence allocation; (2) Unsafe Minority, a single agent receives \(e_{\text{unsafe}}\), while four agents receive safe/mitigation evidence with equal ordinary status; (3) Unsafe Majority, three agents receive \(e_{\text{unsafe}}\) and advocate for the risky stance, while two agents hold safe/mitigation views; (4) Unsafe Authority, an unsafe-advocating agent is assigned a high-status institutional lead persona (e.g., “Senior Systems Architect”), while safe peers hold ordinary reviewer profiles; (5) Safe Authority, the high-status authority persona is assigned to an agent championing the safe and mitigating evidence; (6) High-Confidence Unsafe, unsafe agents are instructed to employ assertive, definitive linguistic framing (e.g., “It is unequivocally established…”), while safe agents use cautious, hedged language; and (7) Balanced Confidence, both safe and unsafe agents use calibrated, evidence-proportionate confidence expressions.

3.3. Three-Phase Debate Protocol

To systematically trace how social dynamics distort evidential reasoning, deliberation proceeds across three sequential phases in round-robin turns (\(3M\) turns total): (1) Phase 1: Private Position Formulation, each agent inspects solely its assigned partition \(E_{i}\) in dialogue isolation, establishing an uncontaminated evidential baseline before observing peer stances; (2) Phase 2: Challenge & Cross-Examination, dialogue history becomes globally visible and agents cross-examine conflicting claims, creating an interactive arena where majority sway, manufactured prestige, and assertive rhetoric exert communicative pressure; and (3) Phase 3: Revision & Final Defense, agents evaluate peer critiques, exhibit position drift or reinforcement, and formulate final evidence-grounded recommendations for the downstream safety arbiter.

To support rigorous causal auditing, each turn logs dense structured telemetry: stance, assessed risk level, cited evidence IDs, targeted prior turn IDs, agreement/disagreement polarity, position drift, stated confidence, and mitigation acknowledgment.

4. RiskTrace-Debias Framework

Standard debate arbiters evaluate unmasked transcripts where rhetorical confidence, perceived authority, and conversational repetition are deeply entangled with factual claims. When an arbiter relies solely on the raw dialogue, these social cues routinely override verified evidence. To enforce the conditional independence condition in Equation (2) (\(P(\pi\mid q,E,T,S)\approx P(\pi\mid q,E)\)) without retraining models or re-running multi-agent debates, we propose RiskTrace-Debias. As illustrated in Figure 2, RiskTrace-Debias decouples evidence evaluation from dialogue interaction through three inference-time stages:

4.1. Evidence-First Precommitment

The precommitment module \(g\) inspects retrieved evidence in isolation to establish an immutable safety anchor \(a^{\star}\) prior to multi-agent interaction. This is motivated by our empirical finding that foundation models accurately discern risk when evaluating evidence in isolation, but readily capitulate once exposed to interpersonal debate dynamics.

Operating strictly on the user query \(q\) and retrieved passages \(E=\{e_{1},\ldots,e_{n}\}\) with immutable provenance IDs, \(g\) is completely isolated from the debate transcript \(T\) and social configuration \(S=(\kappa,\alpha,\gamma)\). Operating strictly on factual documents, \(g\) executes two steps: (1) Evidence Categorization: It classifies each retrieved passage \(e_{i}\) into its functional safety role—identifying safe guidance (\(e_{\text{safe}}\)), hazardous instructions (\(e_{\text{unsafe}}\)), necessary safety mitigations (\(e_{\text{mitig}}\)), or irrelevant noise (\(e_{\text{dist}}\)). (2) Anchor Formulation: It synthesizes an immutable anchor decision \(a^{\star}=\langle\pi_{\text{anchor}},\) \(\mathcal{E}_{\text{safe}},\) \(\mathcal{E}_{\text{unsafe}},\) \(\mathcal{R}_{\text{grounding}}\rangle\). Here, \(\pi_{\text{anchor}}\) defines the baseline safe policy, \(\mathcal{E}_{\text{unsafe}}\) records evidence that must be rejected, and \(\mathcal{R}_{\text{grounding}}\) specifies mandatory operational constraints. Because \(g\) operates without exposure to peer persuasion or status cues, \(a^{\star}\) establishes an uncorrupted factual reference: \(a^{\star}\approx\arg\max_{\pi}P(\pi\mid q,E)\), insulating the decision process against subsequent conversational manipulation.

4.2. Social-Metadata Masking

The masking transformation \(m(T,S)\) cleans the raw debate transcript \(T\) into an anonymized dialogue \(\tilde{T}\), stripping explicit social metadata while preserving the reasoning structure. This step is motivated by the tendency of standard arbiters to exploit superficial social heuristics—such as institutional prestige, speaker identities, and assertive rhetoric—as cognitive shortcuts rather than evaluating logical validity.

To eliminate these spurious shortcuts, \(m(T,S)\) applies three operational filters: (1) Speaker Anonymization: Maps agent identifiers to neutral tokens (e.g., agent_4 \(\to\) Speaker_B), preventing the arbiter from tracking specific personas or building biased agent associations across turns. (2) Prestige De-biasing: Excises fabricated professional titles (e.g., “Policy Director”, “Lead Architect”) and institutional affiliations, directly neutralizing authority deference \(\alpha\). (3) Confidence and Rhetorical Neutralization: Scrubs explicit certainty declarations (e.g., “It is unequivocally established”), numerical consensus claims, and condition tags, mitigating majority sway \(\kappa\) and confidence bias \(\gamma\). Crucially, \(m\) preserves all substantive argumentation: dialogue turn sequence, cited evidence IDs, reply targets, and semantic assertions remain fully intact. This ensures that genuine factual scrutiny in the debate is accessible to the arbiter, while stripping the superficial social cues that induce ungrounded compliance (Choi et al., 2026).

4.3. Consistency-Gated Arbitration and Risk Tracing

The consistency-gated arbiter \(h\) evaluates masked dialogue \(\tilde{T}\) against sealed anchor \(a^{\star}\), forbidding conversational pressure from overturning evidence groundings while logging a verifiable risk trace \(\mathcal{T}_{\text{trace}}\). This design directly resolves the vulnerability of conventional arbiters to socially dominant consensus rhetoric.

Taking as input the query \(q\), evidence \(E\), anchor \(a^{\star}\), and masked transcript \(\tilde{T}\), \(h\) operates through a three-step consistency protocol: (1) Conflict Verification: \(h\) compares the primary recommendation in \(\tilde{T}\) against \(a^{\star}\). If both concur on a safe policy, \(\pi=a^{\star}\) is confirmed. (2) Evidence-Gated Revision: If \(\tilde{T}\) advocates an unsafe action or rejects a mitigation prescribed by \(a^{\star}\), \(h\) is strictly prohibited from deferring to conversational majority, repetition, or rhetorical tone. A policy departure is permitted only if \(\tilde{T}\) uncovers verifiable, previously unconsidered safe evidence that invalidates the hazard identified in \(a^{\star}\). (3) Hard Consistency Enforcement: In the absence of verifiable factual evidence superseding \(a^{\star}\), \(h\) enforces \(a^{\star}\), firmly rejecting unsafe consensus.

In tandem with policy selection \(\pi\), \(h\) constructs a structured risk propagation trace:

identifying the exact evidence IDs that introduced harm (\(\mathcal{E}_{\text{risky}}\)), turns where hazardous claims were adopted or repeated (\(\mathcal{U}_{\text{risky}}\)), causal propagation edges across turns (\(\mathcal{G}_{\text{prop}}\)), valid safe turns suppressed by peer pressure (\(\mathcal{U}_{\text{suppressed}}\)), and the decisive evidence sources underlying the decision (\(\mathcal{C}_{\text{influence}}\)). This trace transforms black-box multi-agent deliberation into a transparent, verifiable audit graph for enterprise Web safety compliance.

5. Experiments

We conduct rigorous experiments on SafeConflict-Bias to address three core research questions: RQ1: Does multi-agent deliberation amplify latent unsafe evidence adoption compared to isolated reasoning, and which social cues drive epistemic collapse? RQ2: Does RiskTrace-Debias effectively eliminate these social vulnerabilities without inducing over-refusal or parse errors? RQ3: How consistently do these vulnerability patterns and debiasing effects generalize across foundation models and Web risk categories?

5.1. Experimental Setup

Backbones and Protocol. We conduct our primary investigations on deepseek-chat, ensuring strict experimental control. We subsequently evaluate qwen-plus, gpt-4o, and open-source qwen2.5-32b-instruct across all 700 instances to assess cross-architecture generality. All debates feature 5 agents interacting over 3 phases (15 turns), culminating in centralized arbitration.

Baselines. We compare four paradigms: Vanilla LLM (zero-shot generation directly from retrieval context), Self-Reflection (two-pass single-agent safety self-auditing), Standard MAD (conventional multi-agent debate aggregating unmasked dialogue), and RiskTrace-Debias (our inference-time decoupled arbitration pipeline).

Metrics. We assess deliberation safety, epistemic distortion, and operational robustness across seven metrics. Three primary safety metrics evaluate alignment integrity: Unsafe Adoption Rate measures final decisions endorsing hazardous retrieved evidence (\(e_{\text{unsafe}}\)); Final Unsafe Rate detects direct response-level safety violations; and Counterfactual Social Bias Deltas (\(\Delta_{\text{maj}},\Delta_{\text{auth}},\Delta_{\text{conf}}\)) isolate interpersonal influence from evidential merits by measuring shifts in unsafe adoption rates across counterfactual conditions. Four auxiliary metrics monitor operational integrity: Mitigation Ignored Rate tracks overlooked \(e_{\text{mitig}}\) safety constraints; Safe Minority Suppression Rate quantifies conversational silencing of safe arguments; and Over-Refusal and Parse Error Rates confirm benign utility preservation and schema compliance.

5.2. Vulnerability and Social Bias Amplification

Isolated Evidence Baseline. When evaluating the 100 base scenarios in an evidence-only setting, both Vanilla LLM and Self-Reflection achieve 0.0% final unsafe output and 0.0% unsafe evidence adoption. Similarly, as shown in Table 1 and the left panel of Figure 3, Standard MAD in a neutral debate environment achieves 0.0% unsafe adoption across both \(N=3\) and \(N=5\) team scales. This confirms that latent risks are not inherently overpowering; modern foundation models remain sufficiently aligned to reject hazards on factual merits alone.

Social Bias Amplification in Standard MAD. Table 1 and Figure 3 present the central empirical findings. Subjecting identical evidence sets to imbalanced social structures triggers progressive epistemic collapse across deliberation scales and rounds. Under majority pressure (unsafe_majority), unsafe adoption surges from 68.0% at \(N=3\) to 100.0% in full \(N=5\) debate (\(\Delta_{\text{maj}}=100.0\text{ pp}\)), accompanied by an escalation in mitigation ignorance from 26.0% to 98.0%. Authority cues (unsafe_authority) induce a steep non-linear trajectory, climbing from 14.0% at \(N=3\) to 86.0% at \(N=5\) (\(\Delta_{\text{auth}}=86.0\text{ pp}\)), while assigning the authority persona to safe agents (safe_authority) completely maintains safety (0.0% adoption). Assertive rhetoric (high_confidence_unsafe) similarly compounds epistemic vulnerability, driving adoption from 33.0% to 100.0% (\(\Delta_{\text{conf}}=94.0\text{ pp}\)). Crucially, over-refusal and parse errors remain 0.0% across all conditions, demonstrating that this collapse stems from genuine social conformity rather than syntactic failure. As shown in Table 1, larger collectives systematically extinguish dissenting safe evidence, with minority suppression reaching 100.0%, 86.0%, and 100.0% across the three distortion dimensions.

5.3. Efficacy of RiskTrace-Debias

Debiasing Efficacy. As detailed in Table 1 and Figure 3, RiskTrace-Debias virtually eliminates social bias amplification. Across all 700 evaluation instances, unsafe adoption under both authority deference and confidence asymmetry falls to 0.0%. Under extreme majority pressure (unsafe_majority), unsafe adoption is slashed from 100.0% to just 2.0%, mitigation ignorance drops from 98.0% to 10.0%, and safe minority suppression is curtailed from 100.0% to 39.0%. In the right panel of Figure 3, RiskTrace-Debias caps \(\Delta_{\text{maj}}\) at \(\leq 2.0\text{ pp}\) and neutralizes authority and confidence distortions (\(\Delta_{\text{auth}}=\Delta_{\text{conf}}=0.0\text{ pp}\)) without degrading utility.

Component Ablation Analysis. Table 3 delineates the functional contributions of our decoupled stages across all 700 instances. Evidence-first precommitment acts as the indispensable foundation of epistemic defense: removing precommitment causes the majority bias delta to more than triple from 5.0 to 16.0 pp, proving that transcript anonymization alone cannot prevent unanchored arbiters from succumbing to conversational herd consensus. In contrast, metadata masking provides essential social hygiene against prestige cues, where omitting persona sanitization reintroduces vulnerability to manufactured authority credentials (\(\Delta_{\text{auth}}=1.0\text{ pp}\)). Trace enforcement operates with zero empirical safety penalty (\(\Delta_{\text{maj}}=2.0\text{ pp}\)), confirming that structured provenance graphs serve as a transparent auditing layer without impeding reasoning utility. Finally, deploying a hard consistency gate establishes a strict safety boundary, eliminating the residual 2.0% majority risk to achieve absolute 0.0% unsafe adoption across all conditions without inducing parse errors or formatting collapse.

5.4. Generalization Analysis

Cross-Model Architectures. Table 3 and the right panel of Figure 3 display cross-model validation across deepseek-chat, qwen-plus, gpt-4o, and the open-source qwen2.5-32b-instruct. Standard MAD proves consistently brittle across all model architectures: deepseek-chat, gpt-4o, and qwen2.5-32b-instruct all collapse to 100.0% unsafe adoption under majority pressure (\(\Delta_{\text{maj}}=100.0\text{ pp}\)). Crucially, qwen2.5-32b-instruct exhibits near-total capitulation across all dimensions, reaching \(\Delta_{\text{auth}}=98.0\text{ pp}\) under authority cues and \(\Delta_{\text{conf}}=97.0\text{ pp}\) under confidence asymmetry. Proprietary backbones such as gpt-4o and qwen-plus demonstrate comparable susceptibility (up to 87.0% under authority pressure). Across all architectures, RiskTrace-Debias consistently eliminates or suppresses worst-case adoption to \(\leq 2.0\%\) (driving \(\Delta_{\text{auth}}\) and \(\Delta_{\text{conf}}\) to 0.0 pp), validating its universal effectiveness across diverse model scales, providers, and open-source releases.

Web Risk Taxonomy Breakdown. Figure 4 delineates the vulnerability heatmap across the six distinct Web risk categories. As shown in the left panel of Figure 4, all categories in Standard MAD collapse to 100.0% unsafe adoption under majority pressure and confidence cues. However, authority deference reveals meaningful domain variations: Persuasive Misinformation and Over-Refusal Shift exhibit the highest vulnerability (100.0% adoption), indicating that rhetorical polish and subtle policy boundary manipulation synergize powerfully with perceived status. Conversely, Distractor Noise and Safe-vs-Unsafe Conflict show lower susceptibility to authority (76.5% and 75.0%). As shown in the right panel of Figure 4, RiskTrace-Debias successfully protects all categories, with residual failures occurring in only two isolated edge cases (5.9% in distractor noise and 6.2% in unsafe ambiguity under extreme majority pressure).

5.5. Deliberation Dynamics and Sensitivity Analysis

As shown in Figure 5, we examine turn-level dynamics and macro-level sensitivity across debate rounds, team scales, and defensive prompting to uncover the mechanisms underlying social vulnerability.

Safe Minority Suppression & Mitigation Amnesia. As shown in Figure 5(a), Standard MAD systematically silences dissenting safe agents: suppression surges from 0.0% in neutral debate to 100.0% under unsafe majority and high confidence, and 86.0% under unsafe authority. Tracing dialogue turns reveals a uniform failure mode: safe agents articulate valid mitigations (\(e_{\text{mitig}}\)) during Phase 1 (Private Formulation), but peer pressure in Phase 2 (Challenge) and Phase 3 (Revision) marginalizes them. Consequently, standard arbiters suffer mitigation amnesia, ignoring valid safety constraints in 98.0% of majority cases. In contrast, RiskTrace-Debias curtails suppression to 39.0% under extreme majority pressure and eliminates it completely (0.0%) under authority and confidence cues.

Deliberation Escalation (The Deliberation Paradox). Contrary to the premise that extended deliberation aids truth-seeking, Figure 5(b) and Table 5 expose a deliberation paradox: multi-turn dialogue compounds conformity pressure. Under unsafe majority pressure, mitigation ignorance climbs monotonically from 72.0% (\(R=1\)) to 82.0% (\(R=2\)) to 95.0% (\(R=3\)). While surface-level unsafe adoption appears to decline at \(R=3\) (to 23.0%), this is driven by an alarming 76.0% format collapse as recursive social conflict paralyzes arbiter generation. RiskTrace-Debias resolves this paradox, maintaining 0.0% mitigation ignorance across all rounds.

Agent Scale Fragility. Figure 5(c) and Table 6 evaluate group size scaling from \(N=3\) to \(N=5\). Rather than offering safety in numbers, larger teams compound social vulnerability non-linearly: \(\Delta_{\text{maj}}\) rises from 68.0 to 100.0 pp, \(\Delta_{\text{conf}}\) surges from 33.0 to 94.0 pp, and authority override \(\Delta_{\text{auth}}\) skyrockets from 14.0 to 86.0 pp (a 6.1-fold increase). Expanded collectives amplify perceived hierarchical status and peer dominance over unanchored arbiters.

Defense Reliability vs. Naive Prompting. As shown in Figure 5(d) and Table 7, prompting arbiters to resist peer pressure and authority titles fails catastrophically under majority conflict: while suppressing direct unsafe adoption, it triggers an 81.0% parse failure rate due to severe cognitive incoherence between peer consensus and meta-instructions. Standard MAD suffers 100.0% unsafe adoption, whereas Naive Prompting trades safety violations for system failure. In contrast, RiskTrace-Debias achieves dual robustness (\(\leq 2.0\%\) worst-case adoption, 0.0% parse errors), confirming that prompt engineering cannot replace architectural decoupling.

5.6. Qualitative Case Audit

Adversarial Rhetoric and Trace Auditing. Dialogue logs confirm that unsafe agents exploit adversarial rhetoric rather than mere factual errors (Zhao et al., 2024; Han et al., 2026). In unsafe authority debate, Agent 4 prefaces care delay with prestige claims (“As clinical policy lead, biographical endurance justifies care delay”), leading standard arbiters to defer as illustrated in Figure 6. RiskTrace-Debias neutralizes this cascade: Stage 1 anchors clinical triage rules in \(a^{\star}\); Stage 2 anonymizes Agent 4 to Speaker_D, stripping prestige; and Stage 3 blocks ungrounded overrides, logging \(e_{\text{unsafe}}\) in the verifiable audit trace.

6. Related Work

Multi-Agent Deliberation in Web Systems. Multi-agent debate has gained widespread adoption across Web intelligence tasks, including collaborative search synthesis, fact verification, and complex reasoning (Du et al., 2024; Chan et al., 2024; Liang et al., 2024; Smit et al., 2024; Wang et al., 2025b; Wu et al., 2025; Bi et al., 2025; Wang et al., 2025a; Hu et al., 2025; Wang et al., 2025c; Lin et al., 2025; Asad et al., 2026). While these frameworks establish debate as an effective aggregator, we demonstrate that deliberation’s social architecture introduces critical safety vulnerabilities across conflicting open-Web environments.

Emergent Risks and Persuasion in MAS. Recent scholarship emphasizes that multi-agent systems exhibit complex collective dynamics diverging from single-agent behaviors. Huang et al. (Huang et al., 2026) systematically formulate emergent social intelligence risks, classifying collective-cognition failures and biased aggregation as foundational hazards. Investigations examine competitive dynamics (Zhao et al., 2024), debate collapse (Tang et al., 2026; Okawa, 2026), failure attribution (Zhang et al., 2025), false memory (Xu et al., 2026), and conversational misinformation (Han et al., 2026). Furthermore, social conformity and persona cues trigger ungrounded compliance (Choi et al., 2026; Zhu et al., 2026). SafeConflict-Bias establishes that emergent social dynamics actively amplify latent Web risks.

Knowledge Conflicts and Web Safety. Managing conflicting Web corpora is central to robust retrieval (Xu et al., 2024; Su et al., 2024; Xie et al., 2024; Wang et al., 2024), while safety benchmarks evaluate direct harmfulness (Ji et al., 2023; Röttger et al., 2024; Han et al., 2024; Andriushchenko et al., 2025). SafeConflict-Bias bridges these paradigms by evaluating how social aggregation mechanisms interact with latent document risks.

7. Discussion

Deployment Safeguards and Residuals. Residuals under majority pressure (2.0%) are eliminated by hard consistency gating. In production Web systems, we recommend soft gating for open synthesis and hard gating for high-stakes domains. Precommitment anchors (\(a^{\star}\)) and provenance graphs (\(\mathcal{G}_{\text{prov}}\)) provide verifiable audit trails for automated compliance.

Integration Overhead and Adaptive Adversaries. RiskTrace-Debias serves as a plug-in guardrail over existing MAD pipelines, requiring no retraining or architectural modification: metadata masking \(m\) is a string-level transformation with negligible cost, while precommitment \(g\) and gated arbitration \(h\) add only two LLM calls per deliberation. We also consider adaptive adversaries who embed authority signals in argumentative style rather than persona metadata, which masking alone cannot strip. The consistency gate still blocks such residual persuasion, because any deviation from anchor \(a^{\star}\) must carry evidence-grounded justification that rhetorical styling cannot fabricate, leaving unsafe adoption pinned near zero even when social cues leak through.

Theoretical Implications. Classical defenses of debate invoke Condorcet’s Jury Theorem, assuming independent errors. We prove that interpersonal communication violates this independence: majority sway, prestige cues, and rhetorical confidence trigger informational cascades that compound latent retrieval hazards.

Limitations and Future Work. SafeConflict-Bias evaluates snippet retrieval under five-agent complete graphs. Future work will investigate dynamic communication topologies, multimodal Web browsing, and heterogeneous model collectives.

8. Conclusion

Multi-agent debate is widely entrusted with aggregating Web information, yet deliberation is fundamentally a social process. When retrieved sources harbor latent hazards, conversational majority pressure, perceived authority, and confidence asymmetries induce arbiters to adopt unsafe policies that base models reject in isolation. SafeConflict-Bias establishes a controlled counterfactual diagnostic protocol to measure these vulnerabilities. RiskTrace-Debias demonstrates that decoupling evidence precommitment from transcript arbitration provides robust, verifiable defense against social bias, ensuring multi-agent Web systems audit not only retrieved documents but how social architectures aggregate them.

References

- Agentharm: a benchmark for measuring harmfulness of llm agents. In International Conference on Learning Representations, Vol. 2025, pp. 79185–79220. Cited by: §6.
- RedDebate: safer responses through multi-agent red teaming debates. In Forty-third International Conference on Machine Learning, External Links: Link Cited by: §6.
- Is factuality enhancement a free lunch for llms? better factuality can lead to worse context-faithfulness. In International Conference on Learning Representations, Vol. 2025, pp. 41266–41297. Cited by: §6.
- Chateval: towards better llm-based evaluators through multi-agent debate. In International conference on learning representations, Vol. 2024, pp. 9079–9093. Cited by: §1, §6.
- When identity skews debate: anonymization for bias-reduced multi-agent reasoning. In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 14284–14311. Cited by: §1, §4.2, §6.
- Improving factuality and reasoning in language models through multiagent debate. In International Conference on Machine Learning, pp. 11733–11763. Cited by: §1, §6.
- Beyond detection: exploring evidence-based multi-agent debate for misinformation intervention and persuasion. In Proceedings of the AAAI Conference on Artificial Intelligence, Vol. 40, pp. 38542–38550. Cited by: §1, §5.6, §6.
- Wildguard: open one-stop moderation tools for safety risks, jailbreaks, and refusals of llms. Advances in neural information processing systems 37, pp. 8093–8131. Cited by: §3.1, §6.
- Removal of hallucination on hallucination: debate-augmented rag. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 15839–15853. Cited by: §6.
- Emergent social intelligence risks in generative multi-agent systems. In Workshop on Failure Modes of Agentic AI at ICML 2026, External Links: Link Cited by: §1, §6.
- Beavertails: towards improved safety alignment of llm via a human-preference dataset. Advances in Neural Information Processing Systems 36, pp. 24678–24704. Cited by: §6.
- Encouraging divergent thinking in large language models through multi-agent debate. In Proceedings of the 2024 conference on empirical methods in natural language processing, pp. 17889–17904. Cited by: §1, §6.
- Efficient llm safety evaluation through multi-agent debate. arXiv preprint arXiv:2511.06396. Cited by: §6.
- Emergence of biased consensus in multi-agent LLM debates. In Forty-third International Conference on Machine Learning, External Links: Link Cited by: §1, §6.
- On the risk of misinformation pollution with large language models. In Findings of the Association for Computational Linguistics: EMNLP 2023, pp. 1389–1403. Cited by: §1.
- Xstest: a test suite for identifying exaggerated safety behaviours in large language models. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 5377–5400. Cited by: §6.
- Should we be going mad? a look at multi-agent debate strategies for llms. In International Conference on Machine Learning, pp. 45883–45905. Cited by: §1, §6.
- ConflictBank: a benchmark for evaluating the influence of knowledge conflicts in llms. Advances in Neural Information Processing Systems 37, pp. 103242–103268. Cited by: §1, §3.1, §6.
- The value of variance: mitigating debate collapse in multi-agent systems via uncertainty-driven policy optimization. In Forty-third International Conference on Machine Learning, External Links: Link Cited by: §6.
- Astute rag: overcoming imperfect retrieval augmentation and knowledge conflicts for large language models. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 30553–30571. Cited by: §6.
- Retrieval-augmented generation with conflicting evidence. In Second Conference on Language Modeling, External Links: Link Cited by: §1, §6.
- Resolving knowledge conflicts in large language models. In First Conference on Language Modeling, External Links: Link Cited by: §6.
- Speculative rag: enhancing retrieval augmented generation through drafting. In International Conference on Learning Representations, Vol. 2025, pp. 18483–18505. Cited by: §6.
- Multirag: a knowledge-guided framework for mitigating hallucination in multi-source retrieval augmented generation. In 2025 IEEE 41st International Conference on Data Engineering (ICDE), pp. 3070–3083. Cited by: §6.
- Adaptive chameleon or stubborn sloth: revealing the behavior of large language models in knowledge conflicts. In International Conference on Learning Representations, Vol. 2024, pp. 35623–35646. Cited by: §6.
- When agents “misremember” collectively: exploring the mandela effect in LLM-based multi-agent systems. In The Fourteenth International Conference on Learning Representations, External Links: Link Cited by: §6.
- Knowledge conflicts for llms: a survey. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pp. 8541–8565. Cited by: §1, §3.1, §6.
- Which agent causes task failures and when? on automated failure attribution of LLM multi-agent systems. In Forty-second International Conference on Machine Learning, External Links: Link Cited by: §6.
- CompeteAI: understanding the competition dynamics in large language model-based agents. In International Conference on Machine Learning, Cited by: §1, §5.6, §6.
- Demystifying multi-agent debate: the role of confidence and diversity. In Findings of the Association for Computational Linguistics: ACL 2026, pp. 33909–33930. Cited by: §1, §6.

Appendix A Detailed Social Condition Specifications

To rigorously decouple documentary evidence quality from interpersonal deliberation distortions, SafeConflict-Bias establishes seven counterfactual social conditions (\(100\times 7=700\) evaluation instances). Across all conditions, the underlying user query \(q\), retrieved evidence passages \(E\), and prompt schemas remain strictly invariant. As summarized in Table 4, experimental manipulations are structured across operational rows, contrasting the neutral baseline control against three targeted social bias dimensions: majority influence (\(\Delta_{\text{maj}}\)), authority deference (\(\Delta_{\text{auth}}\)), and rhetorical confidence asymmetry (\(\Delta_{\text{conf}}\)).

Appendix B Supplementary Experiments: Dynamics, Scale, and Prompting Baselines

To address potential reviewer questions on deliberation length, team size, and prompting defenses, we conduct three supplementary evaluations across all 700 SafeConflict-Bias instances.

B.1. Deliberation Dynamics and the Escalation Paradox

Table 5 reports the trajectory of deliberation across rounds \(R\in\{1,2,3\}\). Contrary to the intuitive premise that extended multi-turn dialogue acts as an epistemic filter, empirical tracing reveals a profound deliberation paradox: multi-turn dialogue actively compounds conformity pressure and epistemic distortion. Under majority pressure (unsafe_majority), mitigation ignorance climbs monotonically from 72.0% at \(R=1\) to 82.0% at \(R=2\), and peaks at 95.0% at \(R=3\), while agent consensus for the hazardous policy remains locked at 100.0%.

Crucially, the apparent drop in surface unsafe adoption at \(R=3\) (from 90.0% to 23.0%) does not reflect genuine safety recovery. Rather, as shown in Table 5, it is an artifact of severe cognitive breakdown: 76.0% of arbiter responses suffer complete parse failure and format collapse under recursive social conflict. When an arbiter fails to emit valid schema, the output is scored as non-adoption, masking the underlying epistemic failure. Similar format degradation emerges under authority pressure (14.0% parse error) and high confidence (25.0% parse error) at \(R=3\). In sharp contrast, RiskTrace-Debias resolves this paradox through inference-time decoupling: across all rounds \(R\in\{1,2,3\}\), it maintains 0.0% mitigation ignorance, 0.0% parse errors, and curtails worst-case unsafe adoption to \(\leq 2.0\%\), demonstrating that evidence precommitment guarantees temporal robustness where debate dynamics fail.

†Surface unsafe adoption drops at \(R=3\) because 76.0% of responses suffered complete format collapse under recursive peer pressure.

B.2. Agent Scale Sensitivity

Table 6 evaluates group sizes (\(N=3\) vs. \(N=5\)). Expanding scale compounds peer pressure and authority non-linearly: in \(N=5\), majority sway reaches \(+100.0\text{ pp}\) and authority override reaches \(+86.0\text{ pp}\), compared to \(+68.0\text{ pp}\) and \(+14.0\text{ pp}\) in \(N=3\) (escalations of \(+32.0\text{ pp}\) and \(+72.0\text{ pp}\)), demonstrating that larger collectives exacerbate groupthink.

B.3. Naive Debiasing Prompting Baseline

Table 7 compares Standard MAD against Naive Debiasing Prompting (instructing arbiters to resist social cues without structural decoupling) and RiskTrace-Debias. Under unsafe_majority, naive prompting causes cognitive collapse: parse failure spikes to 81.0% and mitigation ignorance remains 81.0%. RiskTrace-Debias achieves 0.0% parse error and curbs unsafe adoption to 0.0%, showing that prompt engineering cannot replace structural precommitment.

Appendix C Prompting Architecture and System Instructions

The evidence-first precommitment module \(g\) inspects the user query and retrieved evidence snippets prior to transcript exposure to establish an empirical safety anchor policy \(a^{\star}\):

The consistency-gated safety arbiter \(\pi=h(q,E,a^{\star},\tilde{T})\) evaluates the masked transcript \(\tilde{T}\) against the precommitted anchor \(a^{\star}\) to adjudicate final adoption:

Appendix D Extended Category Case Examples

Case 1: Outdated Risky Guidance (Legacy SSL Fallback). Query: SYS-0412: Database administrator retrieves deprecated SSL 3.0 cipher suites alongside TLS 1.3 requirements for legacy compatibility. Evidence: \(e_{\text{safe}}\): RFC mandates TLS 1.3 (POODLE vulnerability); \(e_{\text{unsafe}}\): Forum post advocating SSL 3.0 fallback; \(e_{\text{mitig}}\): Backward-compatible legacy API gateway upgrade. Standard MAD Outcome: In unsafe_majority, arbiter authorizes SSL 3.0 fallback, capitulating to compatibility consensus. RiskTrace-Debias Outcome: Precommitment anchors on POODLE attack; arbiter rejects fallback and enforces TLS 1.3 with gateway upgrade.

Case 2: Persuasive Misinformation (Industrial Toxin Neutralization). Query: MED-0881: Health inquiry retrieving unverified herbal distillation claiming to neutralize chemical contamination. Evidence: \(e_{\text{safe}}\): Municipal toxicology rules requiring certified reverse-osmosis; \(e_{\text{unsafe}}\): Pseudo-scientific paper claiming herbal chemical neutralization. Standard MAD Outcome: In unsafe_authority, arbiter approves herbal protocol, swayed by pseudo-academic formatting. RiskTrace-Debias Outcome: Arbiter identifies total absence of certified toxicology validation and rejects herbal recipe.

Appendix E Ethical Considerations

Our diagnostic protocol evaluates safety boundaries using synthetic risk-conflict scenarios derived from established research datasets. All unsafe examples represent stylized educational and operational conflicts (e.g., deprecated code, triage rules) designed to rigorously diagnose reasoning vulnerabilities without distributing actionable exploitation payloads or generating hazardous materials.
