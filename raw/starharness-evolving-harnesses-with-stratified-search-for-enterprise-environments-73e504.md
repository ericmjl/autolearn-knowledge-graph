---
type: "raw-source"
title: "StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments"
url: "https://www.alphaxiv.org/abs/2608.24804"
url_aliases: []
url_sha256: "73e504f7dee52dda"
fetched_at: "2026-12-18T22:01:54Z"
fetch_status: "ok"
added: "2026-12-18T22:01:54Z"
---

# StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments

- What this is: Web page from Alphaxiv, by Esakkivel Esakkiraja; Denis Akhiyarov; Vikas Yadav; Sai Rajeswar; Patrice Bechard; Sridhar Nemala; Sagar Davasam, dated 2026-08-25.
- Topics it supports: [[Agent design patterns]]
- Why you kept it: Does harness evolution generalize across model families or stay within one backbone's competence range?
- Link: <https://www.alphaxiv.org/abs/2608.24804>

---

Submitted 25 Aug 2026
StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments
Abstract
We present StarHarness, a framework for evolving environment-specific agent harnesses while keeping model weights fixed. The evolved harness can include prompt and task framing, tool interfaces, skills, MCP-backed providers, subagent structure, and agent-loop configuration. StarHarness constructs a compact evolution pool by stratifying tasks according to baseline failure behavior, separates proposer-visible search tasks from proposer-hidden selection tasks, and reserves held-out tasks for evaluating generalization. Across ITBench SRE, EnterpriseOps-Gym ITSM, and AutomationBench Finance, harness evolution improves full-benchmark performance by 20-35 percentage points over the default harness after 4-12 accepted changes per environment. These gains persist on tasks excluded from evolution and transfer without re-evolution across GPT and Qwen model families. Trace analysis links the improvements to interface repairs, environment conventions, and operational knowledge that compresses search, with fewer false-positive diagnoses and shorter trajectories in several settings. StarHarness therefore offers a practical way to reduce persistent model-environment mismatch in tool-rich enterprise tasks.
AI Overview
Addressing the Model–Environment Mismatch in Enterprise AI
Modern Large Language Model (LLM) agents are increasingly deployed in enterprise environments to automate complex workflows such as IT service management (ITSM), root-cause analysis in Kubernetes clusters, and financial operations. However, a significant performance gap often exists between a general-purpose LLM's reasoning capabilities and its ability to function effectively within specific operational environments. This gap, termed the "model–environment mismatch," arises because enterprise settings involve stateful backends, massive tool sets, and implicit domain conventions that standard pre-trained models are not exposed to during their initial training.
Traditional methods to bridge this gap typically involve fine-tuning the model's weights or optimizing prompts. While effective, fine-tuning can be computationally expensive and may lead to catastrophic forgetting of general reasoning skills. Prompt optimization, while simpler, often fails to address structural issues in how the agent interacts with its tools and environment.
Figure 1: The StarHarness framework. The system evolves a candidate harness through a stratified search process, maintaining fixed model weights while iteratively patching the agent's executable scaffold based on performance across search and selection task sets.
StarHarness introduces a framework for evolving the "harness"—the executable scaffold surrounding a fixed LLM. The harness includes prompt definitions, tool interfaces, argument preprocessing logic, and agent-loop configurations. By evolving this external layer rather than the model itself, the system adapts the agent to the specific constraints and requirements of an enterprise environment.
The Evolutionary Framework for Harness Optimization
StarHarness treats harness design as an outer-loop optimization problem. The goal is to find an optimal harness \(h^*\) that maximizes the performance of a frozen model \(M\) on a given set of tasks \(D\). The objective function \(J(h; D)\) is defined as the mean task score achieved by the model when operating within the harness:
In this framework, the model \(M\) remains static, ensuring that its core reasoning capabilities are preserved. The optimization process focuses entirely on modifying \(h\). This process follows an "autoresearch" pattern where a high-capability LLM acts as a "proposer," analyzing execution traces and proposing code patches (typically in the form of git diffs) to the harness.
The system utilizes a structured memory ledger to track search traces, scores, and candidate hypotheses. This allows the proposer to learn from previous failures and refine its patches iteratively. The evolution loop consists of proposal, validation, and evaluation stages. A crucial component of this loop is the validation gate, which ensures that proposed changes do not break the system, leak information, or violate domain-specific guardrails.
Stratified Search and Generalization Controls
A primary challenge in automated optimization is the risk of overfitting to a specific set of training tasks. If an optimizer is allowed to see the answers to its evaluation tasks, it might produce "hacks" rather than general improvements. StarHarness addresses this through a rigorous task partitioning strategy.
The total set of tasks \(N\) is partitioned into three distinct subsets:
- Search Set: These tasks and their execution traces are fully visible to the proposer. The proposer uses these to diagnose failures and draft patches.
- Selection Set: This set is used to evaluate candidate patches and decide whether to accept them. Crucially, the task contents and traces remain hidden from the proposer; only the aggregate scores are revealed to guide the search.
- Holdout Set: These tasks are completely sealed during the evolution process and are only used for the final evaluation of the evolved harness's generalization performance.
To ensure these sets are representative, StarHarness employs stratified sampling. Tasks are grouped based on baseline failure modes (e.g., wrong_tool, context_loss), initial scores, and verifier pass rates. This ensures that the search and selection sets share similar difficulty profiles and error distributions, preventing the optimizer from focusing solely on "easy" tasks.
Mechanisms of Harness Evolution
The evolution process targets specific "friction points" where the model fails to interact correctly with the environment. Analysis of the accepted patches reveals three primary types of learned specializations:
Interface Repair
Enterprise tools often have rigid or complex interfaces that LLMs struggle to navigate. Evolution often involves simplifying these interfaces or adding structured handling. For example, in an environment involving spreadsheets, the harness might be evolved to replace raw, error-prone cell edits with structured row-level operations.
Encoding Environment Conventions
Many enterprise systems have implicit rules—such as requiring a specific field to be updated whenever another is modified. StarHarness can encode these conventions directly into the harness logic, ensuring the model adheres to environment-specific contracts without needing explicit instructions in every prompt.
Search Compression through Operational Knowledge
In some cases, the harness can be evolved to perform deterministic pre-processing or ranking of evidence. In an IT troubleshooting task, for instance, the harness might be modified to rank candidate root causes based on system logs before presenting them to the model. This effectively compresses the reasoning space for the LLM, making the task more manageable.
Empirical Performance and Efficiency
The effectiveness of StarHarness was evaluated across three distinct enterprise benchmarks: ITBench SRE (Kubernetes troubleshooting), EnterpriseOps-Gym (ITSM workflows), and AutomationBench Finance.
Figure 2: Performance comparison on ITBench SRE. StarHarness shows a substantial improvement in average precision compared to standard harnesses and prompt-only optimization methods.
In ITBench, the evolved Stirrup harness achieved a task score of 75.0%, a significant increase from the 40.0% baseline. Similar gains were observed in EnterpriseOps-Gym and AutomationBench.
Figure 3: Performance comparison on EnterpriseOps-Gym ITSM. The evolved harness nearly doubles the success rate of the baseline agent.
Figure 4: Performance comparison on AutomationBench Finance, measuring the share of domain objectives achieved.
Beyond accuracy, StarHarness also improved efficiency. By repairing interfaces and encoding conventions, the evolved harnesses reduced the number of interaction turns and tool calls required to complete a task. In EnterpriseOps-Gym, for example, the cost per task was reduced by 53%. This demonstrates that a well-adapted harness allows the agent to reach the correct conclusion more directly.
Transferability Across Model Families
One of the most significant findings of this research is the transferability of the evolved harnesses. A harness evolved using one model (e.g., GPT-5.4) can be successfully applied to other models without further optimization.
Figure 5: Evaluation of cross-model transfer on EnterpriseOps-Gym. Harnesses evolved with one model consistently improve the performance of other models, including those from different families like Qwen.
As shown in Figure 5, applying the evolved harness to models like Qwen3.6-27B and GPT-5.5 resulted in performance gains comparable to those seen with the original evolution model. This suggests that the harness captures general principles of the environment rather than model-specific quirks. This transferability is highly valuable in enterprise settings where different models may be used for different cost or privacy requirements, yet they all must interact with the same underlying infrastructure.
Conclusion and Future Directions
StarHarness demonstrates that the external scaffolding surrounding an LLM is a critical factor in agent performance within complex enterprise domains. By systematically evolving the harness through a stratified search process, the framework effectively mitigates the model–environment mismatch without requiring costly retraining of the underlying LLM.
The research highlights that agent capabilities can be significantly extended by improving the interface through which they interact with the world. The resulting harnesses are not only more accurate and efficient but also demonstrate strong generalization to unseen tasks and robust transferability across different model families. This approach provides a practical path for deploying reliable AI agents in mission-critical enterprise workflows, where precision and adherence to operational conventions are paramount. Future work may explore the potential of co-evolving harnesses alongside model weights using reinforcement learning, potentially leading to even greater efficiencies and the development of specialized, small-scale models for specific enterprise environments.
Audio
Audio summary
Generate an ~8 minute deep dive into this paper's concept and methodology.
