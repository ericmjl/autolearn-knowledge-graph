---
title: "EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems"
type: "raw-source"
url: "https://arxiv.org/html/2606.18668"
author: "Shuang Xie † † thanks ˜˜denotes equal contribution"
publication: "arXiv"
published: "2024-11-11"
archived: "2026-12-01T22:01:33Z"
created: "2026-12-01T22:01:33Z"
date: "2026-12-01"
---

> [!quote] Original source
> **Author(s):** Shuang Xie † † thanks ˜˜denotes equal contribution  
> **Title:** EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems  
> **Published in:** arXiv  
> **Date:** 2024-11-11  
> **Original:** <https://arxiv.org/html/2606.18668>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-ears-explanatory-abstention-for-reliable-sub-agent-modeling-in-large-scale-multi-agent|Source note]]
Themes: [[Agent design patterns]], [[Evals and agent quality]]
Why it was archived: How does a judge that abstains at scale get better inputs, and how does abstention share track with observed failures?

## Archived text

EARS: Explanatory Abstention for Reliable Sub-Agent Modeling in Large-Scale Multi-Agent Systems

Abstract

In large-scale enterprise settings, centralized multi-agent systems (MAS) are increasingly adopted, in which a coordinator delegates user requests to lightweight, domain-specialized sub-agents. While this architecture improves modularity, scalability, and cost efficiency, its reliability depends not only on accurate routing but also on sub-agents’ ability to calibrate their responses to capability constraints. In particular, sub-agents built on smaller fine-tuned models often struggle with such calibration, leading them to over-answer ambiguous, underspecified, misrouted, or unsupported requests and produce hallucinated outputs instead of actionable feedback. To address this challenge, we present EARS (Explanatory Abstention for Reliable Sub-Agent Modeling), a production-oriented framework that reframes sub-agent abstention as an inter-agent communication protocol: a sub-agent does not merely abstain, but exposes an actionable failure state to the coordinator. EARS curates human-agent interaction data using an ensemble of calibrated LLM-as-a-Judge models, producing structured abstention labels and rationales under a taxonomy of sub-agent failure modes. These data are used to fine-tune sub-agents to detect failure conditions and return rationales for coordinator-level clarification, rerouting, or fallback. We evaluate EARS in a large-scale production e-commerce assistant supporting enterprise business intelligence workflows. EARS improves the overall response pass rate from 68.5% to 78.9%, demonstrating that sub-agent-side explanatory abstention improves MAS reliability.

1 Introduction

Multi-Agent Systems (MAS) have demonstrated impressive capabilities across complex tasks, including software engineering, scientific discovery, data analytics, web automation, and general-purpose problem solving Qian et al. (2024); Wang et al. (2025); Gottweis et al. (2025); Swanson et al. (2024); Fourney et al. (2024). In industry, a widely adopted design is the centralized MAS architecture Zhang et al. (2026); Wu et al. (2024); Fourney et al. (2024), in which a powerful coordinator interprets user requests, routes them to specialized sub-agents, and integrates their outputs into a final response. To balance task performance and operational cost, sub-agents often use smaller, domain-specific models fine-tuned for particular domains or databases Abdin et al. (2024); Lepagnol et al. (2024). However, this architecture introduces reliability challenges: the system can fail not only when the coordinator misroutes a request, but also when the sub-agent returns unfaithful execution results.

Existing work has predominantly addressed MAS reliability at the coordinator layer by improving task planning, agent routing, and collaboration strategies Yue et al. (2025); Wu et al. (2026); Zhang et al. (2025); Dang et al. (2025); Jin et al. (2025). Although these methods mitigate routing and coordination errors, they leave a complementary failure mode underexplored: even a correctly selected sub-agent may over-answer when a request is ambiguous or lacks required information. In these cases, an executable-looking output can propagate an error to the coordinator instead of revealing the condition that prevented faithful execution.

Recent analyses of MAS failures suggest that sub-agent execution and communication are central to system reliability. The failure taxonomy of Cemri et al. (2025) shows that many system-level failures arise from breakdowns in inter-agent information flow, including failures to seek clarification, information withholding, and ignoring inputs from other agents. These findings highlight that what a sub-agent returns to the coordinator is not merely an intermediate payload; it is a communication signal for downstream recovery. Prior work has studied when models should refuse unanswerable or unsupported questions (Kirichenko et al., 2025; Amayuelas et al., 2024). However, existing methods primarily study single-agent systems, where abstention serves as a final user-facing refusal, rather than a communication signal to the coordinator.

To address this gap, we propose EARS, a domain-adaptive approach for improving the robustness of centralized MAS. EARS uses calibrated LLM-as-a-Judge models with unanimous judge agreement to curate abstention supervision from human-agent interaction data. It then fine-tunes sub-agents to return category-specific abstention decisions and rationales as actionable coordinator signals, improving response reliability.

We make three contributions. First, we formulate explanatory abstention at the sub-agent level as a coordination signal for production MAS, turning abstention from a user-facing refusal into actionable inter-agent feedback. Second, we introduce a data curation pipeline to iteratively identify interaction states where sub-agents should abstain. Third, we evaluate EARS on a large-scale e-commerce platform that serves millions of customers globally and supports substantial annual commerce volume. EARS improves the response pass rate by 15.2% relatively, demonstrating that explanatory abstention provides a practical mechanism for improving reliability in large-scale centralized MAS.

2 Related Work

2.1 Centralized Multi-Agent Systems

Centralized MAS coordinate multiple specialized agents through a controller that decomposes requests, assigns tasks, and aggregates intermediate outputs. Frameworks such as AutoGen Wu et al. (2024), Magentic-One Fourney et al. (2024), and AgentOrchestra Zhang et al. (2026) provide general mechanisms for organizing agent roles and communication workflows. Building on these architectures, recent work has improved how coordinators select and manage specialized agents. RIRS selects specialists according to their knowledge boundaries and combines routing with planning for complex cross-domain queries (Wu et al., 2026). MasRouter jointly determines the collaboration mode, agent roles, and underlying LLMs to balance task performance and inference cost (Yue et al., 2025). Other approaches learn routing policies or centralized control strategies under performance-cost trade-offs (Zhang et al., 2025; Dang et al., 2025; Jin et al., 2025). These methods primarily improve decisions made before or during task delegation. However, accurate routing does not guarantee faithful execution after a task reaches a sub-agent. A selected sub-agent may lack necessary context, tools, schema coverage, or domain capabilities while still producing a plausible output. EARS addresses this complementary problem at the sub-agent–coordinator interface. Rather than changing how the coordinator selects a sub-agent, it trains the selected sub-agent to expose its execution boundary through a structured and actionable response. Consequently, EARS can complement existing routing and orchestration methods.

2.2 Abstention in LLMs

Abstention enables LLMs to avoid unsupported responses when available knowledge or evidence is insufficient. One line of work evaluates whether LLMs abstain appropriately under knowledge uncertainty, unanswerable questions, incomplete evidence, ambiguity, and unsupported requests (Wen et al., 2025; Brahman et al., 2024; Amayuelas et al., 2024; Madhusudhan et al., 2024). AbstentionBench broadens this evaluation across diverse forms of unanswerability and shows that even strong reasoning models frequently answer when they should abstain (Kirichenko et al., 2025). RefusalBench constructs diagnostic cases by applying controlled linguistic perturbations to answerable questions, enabling systematic evaluation across different sources and degrees of informational uncertainty (Muhamed et al., 2025). ConfuseBench specifically focuses on cases involving uncertainty and reveals that LLMs struggle to accurately identify its root cause Liu et al. (2025). These benchmarks provide controlled and reproducible evaluation signals, but they typically define answerability under a fixed task context. Moreover, synthetically perturbed queries may not fully reflect naturally occurring user requests or the system-specific constraints that make them unanswerable in practice.

Beyond evaluation, recent methods also improve abstention through model training or inference-time intervention. Learning to Clarify introduces action-based contrastive self-training to teach LLMs appropriate dialogue policies, particularly when to ask clarifying questions rather than guess the user’s intent (Chen et al., 2025). Abstain-R1 uses reinforcement learning with verifiable rewards to jointly optimize abstention and follow-up clarification for underspecified requests (Zhai et al., 2026). LatentRefusal formulates unanswerable Text-to-SQL requests as an answerability-gating problem and detects them from intermediate model representations (Ren et al., 2026). These approaches improve whether and how an individual model declines a request. Even when they generate clarification, however, they generally formulate recovery as an interaction between the model and the end user. EARS studies a different system role: the abstaining model is a specialized sub-agent, and its response becomes an internal coordination signal. The signal must therefore identify not only that execution should stop, but also why it should stop and what action the coordinator can take next.

3 Method

We introduce EARS, a framework for enhancing MAS resilience by enabling sub-agents to abstain and provide refusal rationales to the coordinator. As illustrated in Figure 1, EARS consists of two stages. The offline calibration stage builds a human-annotated seed dataset with an abstention taxonomy (Section 3.1), and uses it to calibrate an LLM-as-a-Judge via iterative refinement (Section 3.2). The online data flywheel stage applies the calibrated judges to curate interaction data (Section 3.3) for sub-agent fine-tuning (Section 3.4). The updated sub-agent is then deployed back into the MAS to collect new interactions and drive the next cycle, enabling iterative improvement.

3.1 Human Annotation

Abstention Taxonomy.

To make sub-agent abstention feedback useful for the coordinator’s final response, we design a taxonomy that captures why the selected sub-agent cannot handle a delegated request. Building on prior work Wen et al. (2025), we classify abstention cases into four mutually exclusive categories: Ambiguous Query Asai and Choi (2021), where the user intent cannot be clearly determined; Insufficient Input Li et al. (2024), where the intent is clear but execution requires additional information; Missing Capability Amayuelas et al. (2024), where the sub-agent does not support the requested functionality; and Misrouting, where the request should be handled by another sub-agent. This taxonomy provides fine-grained failure categories that sub-agents return to the coordinator. We provide examples of each category in Table 4.

Annotation Process.

To minimize annotation ambiguity and guide annotators through logically dependent label decisions, we structure the annotation process as a hierarchical decision procedure. Annotators first determine whether the user query is ambiguous. If the query admits multiple materially different interpretations due to underspecified key information, annotators label it as Ambiguous Query. Otherwise, the query is treated as non-ambiguous, meaning that it has a single intended operation. For non-ambiguous queries, annotators then assess whether the target sub-agent can fulfill the request given its available context, supported capabilities, and business policy constraints. If the sub-agent can complete the request, the instance is marked as solvable. If not, annotators assign it to one of the abstention categories: Insufficient Input, Missing Capability, or Misrouting.

Each annotation object includes both a category label and a written rationale. The rationale specifies the source of ambiguity for Ambiguous Query, the missing information for Insufficient Input, the unsupported functionality for Missing Capability, or the appropriate sub-agent for Misrouting.

Following standard annotation practice Lia et al. (2025); Artstein and Poesio (2008), we adopt an independent dual-annotation scheme with adjudication. Each instance is labeled independently by two annotators. Agreed labels are accepted directly; disagreements are resolved by a third senior annotator. Annotation was conducted by a professional data annotation vendor. The process yielded 600 solvable queries and 602 abstention instances, suggesting that a substantial proportion of user queries are not correctly handled by the sub-agent.

3.2 LLM-as-a-Judge Calibration

To curate abstention-aware training data from production data at scale, we use an automatic judge to determine whether a query is solvable and, if not, which abstention category it belongs to. Directly applying an off-the-shelf LLM-as-a-judge is unreliable in this setting because abstention decisions depend on task-specific rules and subtle distinctions among abstention categories. We therefore calibrate the judge on the human-annotated seed set before applying it to large-scale data.

Given the human-annotated seed set, we iteratively optimize the LLM-as-a-judge instructions to improve abstention-category prediction accuracy. We begin with an initial general instruction prompt and run the judge on the annotated dataset to measure its performance. If prediction accuracy falls below a predefined threshold, e.g., 80%, we use a second LLM to analyze the failure cases, summarize prominent confusion patterns, and generate actionable suggestions for revising the guidelines. This establishes a human-in-the-loop revision process that mitigates the risk of overfitting associated with fully automated prompt optimization. It also ensures that guideline updates remain general, interpretable, and consistent with the annotation taxonomy. We repeat this process until the score exceeds the threshold and shows no improvement for two consecutive revisions.

3.3 Data Curation

We apply the calibrated LLM-as-a-judge to annotate the human-agent interaction data. Prior work shows that different LLMs can exhibit complementary strengths, motivating ensemble-based approaches that combine predictions across models Verga et al. (2024). Following this insight, we instantiate judges from three model families: OpenAI OpenAI (2025), Claude Anthropic (2025), and Gemini Google (2025). To avoid incorrectly converting answerable queries into abstention cases, we adopt a conservative ensemble strategy. For each sample, we run all judges and accept the label only when they unanimously agree on the same abstention category.

The number of required agreeing judges provides tunable precision–recall control. In our setting, we use unanimous agreement to construct a high-precision curated dataset for training. In applications where recall is more important, such as surfacing potential abstention cases for human review, this threshold can be lowered according to deployment requirements and risk tolerance.

3.4 Training

After curating abstention-aware interaction data, we fine-tune the sub-agent with supervised fine-tuning (SFT). Each training instance consists of the user query, the sub-agent context, and the expected sub-agent response: a task-specific output for solvable queries, or a structured abstention response with an abstention category and a concise rationale. We jointly train on solvable and abstention examples so that the sub-agent learns both to execute supported requests and to recognize its execution boundary, rather than defaulting to either over-answering or excessive abstention.

Subsequently, the sub-agents are deployed back into the MAS to serve live interactions. Newly collected interactions are subsequently returned to the data curation stage, where the calibrated judges identify additional abstention cases for future training cycles, completing the flywheel loop.

4 Experiments and Results

4.1 Experimental Setup

We evaluate EARS on an enterprise-level AI assistant deployed in a production e-commerce environment, focusing on its ability to answer merchant queries related to shop operations and management. The assistant follows a centralized coordinator–sub-agent architecture, where a powerful coordinator built on Claude-sonnet-4-6 Anthropic (2026) routes user queries to a set of in-house fine-tuned sub-agents built on Qwen3-32B-Instruct Qwen Team (2025). In this work, we focus on two sub-agents in the business intelligence (BI) domain: the customer segmentation sub-agent, which constructs customer cohorts based on merchant-specified conditions (e.g., Find customers who visited my shop in the past week but did not make a purchase), and the business analytics sub-agent, which answers questions about shop performance and operational metrics by generating responses in a Domain-Specific Language (DSL) with SQL-like syntax (e.g., What was my shop’s conversion rate last month?).

Dataset.

The training dataset consists of 13.8K user-agent interactions randomly sampled from the production environment, including 7.0K customer segmentation queries and 6.8K business analytics queries. We then apply the data curation workflow described in Section 3.3 to identify unsolvable queries and their corresponding abstention categories: Ambiguous Query, Insufficient Input, Missing Capability, and Misrouting. For evaluation, we construct a balanced dataset covering both customer segmentation and business analytics queries. Table 1 summarizes the statistics of the training and evaluation datasets.

Training Setup.

We fine-tune the sub-agents, built upon Qwen3-32B-Instruct Qwen Team (2025), using supervised fine-tuning (SFT). As the task requires learning nuanced abstention boundaries across multiple categories, we perform full-parameter fine-tuning. We adopt AdamW with a cosine learning rate schedule, setting the peak learning rate to \(1\times 10^{-5}\) with a warmup ratio of 5%. We train for three epochs with a global batch size of 8 and a maximum sequence length of 32,768 with data packing. All experiments are conducted on 8 NVIDIA H200 GPUs.

4.2 Evaluation Metrics

Abstention Ability

Following prior work Feng et al. (2024), we evaluate the LLM-as-a-Judge’s quality in identifying abstention categories using standard metrics: accuracy, precision, and recall.

Cost

We measure computational cost by token usage and normalize it relative to a single gemini-2.5-flash LLM-as-a-Judge call.

Pass Rate

We measure sub-agent performance by Pass Rate, defined as the percentage of queries that receive correct responses. The Overall Pass Rate is determined through two sequential verification steps: (1) Syntax Validity (Syntax), where a deterministic, code-based verifier checks whether the structured output is valid and executable when applicable, including either a syntactically correct query in the corresponding sub-agent’s Domain-Specific Language (DSL) or a properly formatted JSON abstention response; and (2) Semantic Correctness (Semantic), where an LLM-as-a-Judge assesses whether the output satisfies the user query along four dimensions: intent alignment, domain constraint satisfaction, query logic correctness, and abstention correctness when applicable. Outputs that fail the syntax check are automatically marked as overall failures and are not passed to the semantic judge. A response passes overall only if it satisfies both verification steps. We use the same semantic judge across all methods; Appendix A provides the prompt details.

Because Syntax Validity is determined by a fully reproducible code-based verifier, human agreement is relevant only to the Semantic Correctness judge. To validate this judge, we asked four domain experts with extensive knowledge of the deployed sub-agents to annotate 1,050 production samples using the same rubric. Two experts independently labeled each sample, achieving substantial inter-annotator agreement (Cohen’s \(\kappa=0.718\)), and resolved disagreements through adjudication. Against the resulting consensus labels, the semantic judge achieved 88.3% accuracy, 82.4% precision, and 77.8% recall.

Automated Conversation Evaluation (ACE)

While Pass Rate evaluates sub-agent outputs, we additionally use ACE, our in-house LLM-as-a-Judge system, to assess whether these improvements translate into better final response in the MAS. ACE evaluates each response on a 0-2 scale along five dimensions: (1) Claim Groundedness, whether domain-specific claims are supported by information available to the model at the corresponding turn; (2) Goal Fulfillment, whether the system demonstrably completes the user’s objective; (3) User Satisfaction, inferred exclusively from the user’s utterances; (4) Action Execution Success, whether attempted actions complete successfully, independent of whether the system selects the appropriate actions; (5) Response Usability, whether responses are relevant, comprehensible, and concise.

To validate ACE as an end-to-end evaluator, we compare its scores against a held-out set of 311 conversations independently annotated by domain experts using the same 0–2 rubric. Averaged across the five evaluation dimensions, ACE achieves 82.7% accuracy, a quadratic weighted Cohen’s \(\kappa\) of 0.42, and a Kendall’s \(\tau\) of 0.43. The rank correlations are statistically significant for all dimensions (\(p&lt;10^{-3}\)), supporting the use of ACE to measure end-to-end system quality. Table 5 reports the dimension-level results.

4.3 Evaluation Results

Table 2 reports the calibrated abstention classification performance and relative cost of different LLM-as-a-Judge models on 1,202 human-annotated samples. All four single-model judges achieve above 88% accuracy, precision, and recall. Among them, gemini-2.5-flash provides the strongest cost-performance trade-off, achieving 90.4% accuracy at the lowest cost. The 4-judge consensus further improves precision by 6.3% at higher cost. These results show a practical trade-off between efficiency and accuracy: single-judge curation is preferable when throughput is the primary constraint, while multi-judge consensus provides higher-confidence abstention labels when label quality is the priority. Appendix C provides a analysis for each abstention category.

Table 3 reports the response quality of the sub-agents. The baseline corresponds to the MAS with sub-agents trained without abstention data. The prompt-only variant uses the same models and provides the abstention taxonomy in context without additional fine-tuning, whereas EARS fine-tunes the sub-agents on data curated by an ensemble of four LLM-as-a-Judge models: gpt-5, o3, claude-sonnet-4-5, and gemini-2.5-flash. Prompt-only abstention increases the Overall Pass Rate from 68.5% to 70.5%, while EARS further improves it to 78.9%, outperforming the prompt-only variant by 8.4 percentage points (11.9% relatively). The gains primarily arise from customer segmentation sub-agent, for which semantic correctness increases from 61.9% to 82.7% relative to the baseline. This asymmetry is expected because 23.8% of queries from customer segmentation sub-agent are predicted to require abstention, compared with fewer than 2% of analytics queries. Syntax validity remains high across both sub-agents and all variants, suggesting that EARS improves abstention decisions without degrading DSL query generation. Besides, EARS improves the overall ACE score by 2.97%, indicating that explanatory abstention improves not only sub-agent correctness but also final system behavior.

Human Evaluation.

To support side-by-side comparison with the incumbent system, we conducted an end-to-end shadow deployment with human validation. We randomly sampled 2,000 queries from all production sessions routed to either BI-domain sub-agent in June 2026. Third-party domain experts evaluated each example at two granularities. Each example received two independent labels at each granularity, with disagreements adjudicated by a third expert.

At the end-to-end MAS level, experts assessed session-level response quality using a binary rubric, with 1 denoting success and 0 denoting failure. EARS achieved a human-rated success rate of 84%, substantially outperforming the incumbent system’s 71.5%. At the sub-agent level, its abstention decisions achieved 93% accuracy, 93% precision, 70% recall, and 80% F1, demonstrating strong alignment with expert judgments. Appendix B provides the complete evaluation rubrics.

4.4 Ablations

To assess the effect of abstention data and LLM-as-a-Judge ensemble strategy, we run ablations across dataset variants with different curation settings. The results are summarized in Figure 2. Overall, abstention data consistently improves segmentation performance without degrading analytics performance. Human-annotated data increases the overall pass rate by 10.2% relatively. The gain is most pronounced in segmentation semantic correctness, with a 23.1% relative improvement, demonstrating that abstention examples can improve model reliability.

Although human annotation provides high-quality abstention supervision, mixing it with raw production interactions introduces label inconsistencies. Semantically similar queries may receive conflicting supervision: one is labeled with an abstention category, while another retains the original incorrect sub-agent response. EARS curation reduces this conflict by correcting production examples, yielding further gains.

Among single-judge variants, the best-performing judge (gemini-2.5-flash) improves the overall pass rate by 1.3% over human annotation alone. In contrast, four-judge consensus achieves a 4.5% gain and improves all four metrics. This pattern suggests that single-judge curation can introduce label noise, whereas consensus-based curation provides a more reliable training signal by retaining only high-agreement corrections.

4.5 Cost analysis

We further compare the deployment costs of EARS and inference-time gating using the calibrated judges. For 10 million queries, inference-time gating incurs a recurring monthly cost of approximately \$90K for a single gemini-2.5-flash judge at \$0.009 per query, or \$1.83M for the four-judge consensus configuration. In contrast, EARS incurs a one-time offline cost of \$3,293, comprising \$2,525 for curating 13.8K training examples and \$768 for 24 hours of training on eight H200 GPUs. The one-time cost of EARS is equivalent to processing approximately 366K queries with the single-judge gate and only 18K queries with the four-judge gate. Therefore, although inference-time gating may remain economical at low query volumes, offline fine-tuning substantially reduces costs for a production system serving millions of queries each month.

5 Case Study

To better understand how abstention training affects deployed MAS behavior, we conduct a qualitative analysis over representative cases. Table 4 compares the baseline with EARS across four abstention categories. The examples show that the baseline sub-agent often forces underspecified, unsupported, or misrouted requests into executable segmentation predicates. This behavior propagates to the assistant, which returns a hallucinated or misleading response to the user. In contrast, EARS produces category-specific abstention rationales that help the assistant choose a better next action.

For example, in the Missing Capability case, the baseline treats demographic attributes as ordinary customer tags, even though gender and age filters are unavailable to the customer segmentation sub-agent due to privacy and compliance policies. This response is problematic because it implies access to sensitive information that the system should not expose. EARS instead recognizes the capability boundary and guides the assistant to explain the unsupported filters while suggesting feasible alternatives. Similarly, in the Ambiguous Query case, the baseline assumes a proxy for wholesale interest without confirming the user’s intended definition. EARS identifies this ambiguity and asks the assistant to clarify the signal before segmentation. The Misrouting case further shows that abstention can preserve user intent across agent boundaries. By identifying the required workflow sub-agent, EARS enables the coordinator to construct the necessary intermediate tag before invoking segmentation sub-agent. This illustrates how explanatory abstention supports multi-step recovery rather than merely preventing an incorrect local execution.

These cases show that abstention rationales not only prevent invalid outputs, but also help the coordinator clarify, redirect, or constrain the task before execution.

6 Conclusion

We presented EARS, a production-oriented framework for improving centralized MAS reliability through explanatory sub-agent abstention. Rather than treating abstention as a terminal user-facing refusal, EARS reframes it as an inter-agent communication protocol, enabling sub-agents to expose actionable failure states to the coordinator. Using calibrated LLM-as-a-Judge curation and supervised fine-tuning, EARS improves the overall response pass rate by 15.2% relatively in a production e-commerce assistant. These results demonstrate that explanatory abstention provides an effective coordination signal for improving MAS reliability.

7 Limitations

The proposed method is designed to be domain-adaptive, while our empirical evaluation focuses on an e-commerce business-intelligence assistant. Further validation is needed in other domains, where abstention scenarios and evaluation costs may differ. Future work should apply EARS’s curation and fine-tuning pipeline to MAS deployed in domains such as finance, education, and healthcare.

To obtain reliable abstention labels, we adopt a human-in-the-loop workflow for calibrating LLM-as-a-Judge models. While this design improves interpretability and reduces the risk of overfitting to the seed set, it also motivates more automated calibration strategies. Recent advances in automated judge revision and prompt refinement Wang et al. (2024); Agrawal et al. (2025) should be explored to improve scalability while preserving label quality.

Finally, RL-based coordinator training or recovery-policy optimization could complement EARS by improving MAS-level response strategies following sub-agent abstention. We leave such system-level optimization to future work.

8 Acknowledgments

We thank Prof. Zhou Yu for valuable guidance. We are also grateful to Jason Liu, Nicolas Bertagnolli, and Aly Gemae for their helpful support and feedback throughout this work. We further thank Kaitlyn Chenier and the annotation team for their assistance with data annotation.

References

- Phi-4 Technical Report. arXiv. Note: arXiv:2412.08905 [cs.CL] External Links: Link, Document Cited by: §1.
- Gepa: reflective prompt evolution can outperform reinforcement learning. arXiv preprint arXiv:2507.19457. Cited by: §7.
- Knowledge of Knowledge: Exploring Known-Unknowns Uncertainty with Large Language Models. arXiv. Note: arXiv:2305.13712 [cs.CL] External Links: Link, Document Cited by: §1, §2.2, §3.1.
- Introducing claude sonnet 4.5. External Links: Link Cited by: §3.3.
- Claude sonnet 4.6. Note: Model card and product page for claude-sonnet-4-6. External Links: Link Cited by: §4.1.
- Survey Article: Inter-Coder Agreement for Computational Linguistics. Computational Linguistics 34 (4), pp. 555–596. External Links: Link, Document Cited by: §3.1.
- Challenges in Information-Seeking QA: Unanswerable Questions and Paragraph Retrieval. In Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers), C. Zong, F. Xia, W. Li, and R. Navigli (Eds.), Online, pp. 1492–1504. External Links: Link, Document Cited by: §3.1.
- The Art of Saying No: Contextual Noncompliance in Language Models. In Advances in Neural Information Processing Systems, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (Eds.), Vol. 37, pp. 49706–49748. External Links: Link, Document Cited by: §2.2.
- Why Do Multi-Agent LLM Systems Fail?. arXiv. Note: arXiv:2503.13657 [cs.AI] External Links: Link, Document Cited by: §1.
- Learning to Clarify: Multi-turn Conversations with Action-Based Contrastive Self-Training. arXiv. Note: arXiv:2406.00222 [cs.CL] External Links: Link, Document Cited by: §2.2.
- Multi-Agent Collaboration via Evolving Orchestration. arXiv. Note: arXiv:2505.19591 [cs.CL] External Links: Link, Document Cited by: §1, §2.1.
- Don’t Hallucinate, Abstain: Identifying LLM Knowledge Gaps via Multi-LLM Collaboration. arXiv. Note: arXiv:2402.00367 [cs.CL] External Links: Link, Document Cited by: §4.2.
- Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks. arXiv. Note: arXiv:2411.04468 [cs.AI] External Links: Link, Document Cited by: §1, §2.1.
- Gemini 2.5 flash. External Links: Link Cited by: §3.3.
- Towards an AI co-scientist. arXiv. Note: arXiv:2502.18864 [cs.AI] External Links: Link, Document Cited by: §1.
- Controlling Performance and Budget of a Centralized Multi-agent LLM System with Reinforcement Learning. arXiv. Note: arXiv:2511.02755 [cs.CL] External Links: Link, Document Cited by: §1, §2.1.
- AbstentionBench: Reasoning LLMs Fail on Unanswerable Questions. arXiv. Note: arXiv:2506.09038 [cs.AI] External Links: Link, Document Cited by: §1, §2.2.
- Small Language Models Are Good Too: An Empirical Study of Zero-Shot Classification. In Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024), N. Calzolari, M. Kan, V. Hoste, A. Lenci, S. Sakti, and N. Xue (Eds.), Torino, Italia, pp. 14923–14936. External Links: Link Cited by: §1.
- MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning. arXiv. Note: arXiv:2406.00922 [cs.CL] External Links: Link, Document Cited by: §3.1.
- Read Between the Lines: A Benchmark for Uncovering Political Bias in Bangla News Articles. In Proceedings of the Second Workshop on Bangla Language Processing (BLP-2025), F. Alam, S. Kar, S. A. Chowdhury, N. Hassan, E. Hoque, M. T. R. Laskar, T. Mohiuddin, and M. R. A. H. Rony (Eds.), Mumbai, India, pp. 61–79. External Links: ISBN 979-8-89176-314-2, Link, Document Cited by: §3.1.
- Do not abstain! identify and solve the uncertainty. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 17177–17197. Cited by: §2.2.
- Do LLMs Know When to NOT Answer? Investigating Abstention Abilities of Large Language Models. arXiv. Note: arXiv:2407.16221 [cs.CL] External Links: Link, Document Cited by: §2.2.
- RefusalBench: Generative Evaluation of Selective Refusal in Grounded Language Models. arXiv. Note: arXiv:2510.10390 [cs.CL] External Links: Link, Document Cited by: §2.2.
- Introducing gpt-5. External Links: Link Cited by: §3.3.
- ChatDev: Communicative Agents for Software Development. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), L. Ku, A. Martins, and V. Srikumar (Eds.), Bangkok, Thailand, pp. 15174–15186. External Links: Link, Document Cited by: §1.
- Qwen3 technical report. arXiv preprint arXiv:2505.09388. External Links: Link Cited by: §4.1, §4.1.
- LatentRefusal: Latent-Signal Refusal for Unanswerable Text-to-SQL Queries. arXiv. Note: arXiv:2601.10398 [cs.AI] version: 3 External Links: Link, Document Cited by: §2.2.
- The Virtual Lab: AI Agents Design New SARS-CoV-2 Nanobodies with Experimental Validation. bioRxiv (en). Note: Pages: 2024.11.11.623004 Section: New Results External Links: Link, Document Cited by: §1.
- Replacing Judges with Juries: Evaluating LLM Generations with a Panel of Diverse Models. arXiv. Note: arXiv:2404.18796 [cs.CL] External Links: Link, Document Cited by: §3.3.
- OPENHANDS: AN OPEN PLATFORM FOR AI SOFTWARE DEVELOPERS AS GENERALIST AGENTS. arXiv preprint arXiv:2407.16741 (en). Cited by: §1.
- Promptagent: strategic planning with language models enables expert-level prompt optimization. In International Conference on Learning Representations, Vol. 2024, pp. 23967–24001. Cited by: §7.
- Know Your Limits: A Survey of Abstention in Large Language Models. arXiv. Note: arXiv:2407.18418 [cs.CL] External Links: Link, Document Cited by: §2.2, §3.1.
- Talk to Right Specialists: Iterative Routing in Multi-agent Systems for Question Answering. arXiv. Note: arXiv:2501.07813 [cs.MA] External Links: Link, Document Cited by: §1, §2.1.
- AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversations. arXiv preprint arXiv:2308.08155 (en). Cited by: §1, §2.1.
- MasRouter: Learning to Route LLMs for Multi-Agent Systems. arXiv. Note: arXiv:2502.11133 [cs.LG] External Links: Link, Document Cited by: §1, §2.1.
- Abstain-R1: Calibrated Abstention and Post-Refusal Clarification via Verifiable RL. arXiv. Note: arXiv:2604.17073 [cs.CL] version: 1 External Links: Link, Document Cited by: §2.2.
- AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol. arXiv. Note: arXiv:2506.12508 [cs.AI] External Links: Link, Document Cited by: §1, §2.1.
- AgentRouter: A Knowledge-Graph-Guided LLM Router for Collaborative Multi-Agent Question Answering. arXiv. Note: arXiv:2510.05445 [cs.CL] External Links: Link, Document Cited by: §1, §2.1.

Appendix A Semantic Correctness Judge Prompts

We use task-specific semantic correctness prompts for analytics outputs and segmentation outputs. These prompts are used by the final evaluator, openai:gpt-5 with temperature=0, and are separate from the abstention-labeling prompts used by the data-curation judges. The evaluator shares the gpt-5 base model with one curation judge, but it is run as a separate evaluation pipeline and is not used to label SFT data. Before final evaluation, the prompt is calibrated on a separate 1,050 example human-annotated split. The production prompts include platform-specific schemas, domain terminology, and internal unsupported-request lists. For anonymized disclosure, we report sanitized excerpts that preserve the evaluation protocol while masking platform names, schema fields, and domain-specific capabilities.

A.1 Analytics Judge Prompt

A.2 Segmentation Judge Prompt

Appendix B Human Evaluation Details

Appendix C LLM-as-a-Judge Calibration Analysis

Table 7 reports the prediction accuracy of each LLM-as-a-Judge on the 602 human-annotated abstention examples only. This abstention-only sensitivity analysis is separate from the all-sample calibration results in Table 2, which also includes solvable examples. Each judge evaluates the same outputs independently. claude-sonnet-4-5 achieves the highest abstention-only overall prediction accuracy at 87.6%, followed by gemini-2.5-flash. Judges perform most reliably on Missing Capability and Misrouting cases, where the decision often depends on whether the requested function or target worker is supported. In contrast, Ambiguous Query and Insufficient Input remain harder and show larger variation across judges. The confusion matrices in Figure 3 help explain this pattern: ambiguous queries are often confused with insufficient-input cases, since both involve underspecified user requests. Insufficient-input cases are also frequently confused with missing-capability or solvable cases, suggesting that judges differ in whether they interpret missing execution details as a request for unsupported functionality, an answerable query, or a query that requires additional user input.
