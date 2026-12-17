---
type: "raw-source"
title: "Registry-Governed Agent Lifecycle: Completing EDDOps with Evaluation-Driven Registration, Promotion, and Retirement on AWS AgentCore"
url: "https://arxiv.org/html/2607.00345"
url_aliases: []
url_sha256: "9de80aeaa7f0d6af"
fetched_at: "2026-12-17T00:02:35Z"
fetch_status: "ok"
added: "2026-12-17T00:02:35Z"
---

# Registry-Governed Agent Lifecycle: Completing EDDOps with Evaluation-Driven Registration, Promotion, and Retirement on AWS AgentCore

- What this is: Web page from arxiv.org, by Dr Richard Kang Affiliation DoiT International richard com Vincent Wang, dated 2026-05-08.
- Topics it supports: [[Evals and agent quality]], [[Agentic data science]]
- Why you kept it: How fast does an eval-driven routing decision layer go stale after a model swap or workload shift, and what should trigger re-evaluation?
- Link: <https://arxiv.org/html/2607.00345>

---

Registry-Governed Agent Lifecycle:
Completing EDDOps with Evaluation-Driven Registration, Promotion, and Retirement on AWS AgentCore
Abstract
Evaluation-Driven Development and Operations (EDDOps) establishes evaluation as a continuous governing function for LLM agents, yet existing implementations treat the agent registry as a passive catalog—a terminal artifact that records deployment decisions already made. This paper argues that the registry must instead serve as the active control plane governing the full agent lifecycle: registration, evaluation-driven promotion, MCP-native discovery, version management, and retirement. We present four contributions: (1) a lifecycle state machine formalization where registry status transitions are gated exclusively by evaluation evidence; (2) an architectural instantiation on AWS Bedrock AgentCore demonstrating registry-as-control-plane with six agents (three managed, three BYO) progressing through DRAFT \(\rightarrow\) APPROVED \(\rightarrow\) PUBLISHED \(\rightarrow\) DEPRECATED \(\rightarrow\) RETIRED states; (3) empirical validation through a proof-of-concept exercising the complete lifecycle—including stale-agent detection, automated re-evaluation, score-driven promotion/demotion, and MCP-based agent-to-agent discovery; and (4) a cost-to-performance framework incorporating both per-interaction cost and lifecycle cost (evaluation overhead, registry operations, version proliferation). The instantiation demonstrates that when the registry governs lifecycle transitions rather than merely recording them, EDDOps achieves its full promise: agents are born evaluated, live under continuous evaluation, and retire when evaluation evidence warrants—closing the gap between evaluation research and operational governance.
Index Terms:
EDDOps, Agent Registry, Agent Lifecycle, LLM Agents, Evaluation-Driven Development, AWS AgentCore, MCP Discovery, Model Selection, AgentOps
I Introduction
Enterprise adoption of LLM-based agents—systems that autonomously reason, plan, and execute multi-step workflows—requires evaluation methods that go beyond one-time benchmark scores [2, 4]. Organizations deploying agents for compliance-critical tasks need to answer not only which model delivers acceptable quality at justifiable cost, but also how agents should be governed across their full operational lifecycle: from initial registration through production deployment to eventual retirement.
Xia et al. [1] introduced Evaluation-Driven Development and Operations (EDDOps), proposing a process model and reference architecture that embed evaluation as a first-class, lifecycle-spanning function. Their work identified six cross-cutting evaluation drivers (D1–D6) and prescribed “governed registry-based discovery” as an architectural responsibility. However, the EDDOps reference architecture remains at the level of analytical generalization—it does not formalize how registry state transitions should be coupled to evaluation evidence, nor does it address the economic dimension of lifecycle governance.
In practice, this means organizations deploy agents through ad-hoc approval workflows disconnected from evaluation infrastructure. Agent registries serve as passive catalogs—terminal artifacts that record deployment decisions already made—rather than active governors of agent lifecycle.
This paper addresses both gaps by presenting a complete EDDOps instantiation on AWS Bedrock AgentCore [6] that elevates the Agent Registry from passive catalog to active control plane. We formalize a lifecycle state machine where every transition—from initial registration through production deployment to eventual retirement—is gated by evaluation evidence. The registry becomes the single source of truth not only for what agents exist, but for whether they should continue to exist based on continuous evaluation.
I-A Motivating Problem
Consider an enterprise operating six HR/compliance agents (three deployment paths, three foundation models). Without registry governance:
- • 
Agents are deployed without evaluation evidence (“it worked in testing”)
- • 
Stale agents persist in production months after their last evaluation
- • 
Model upgrades create version proliferation with no retirement policy
- • 
Agent-to-agent discovery relies on hardcoded endpoints rather than capability-based search
- • 
Cost optimization decisions are disconnected from quality evidence
A registry-governed lifecycle addresses all five by making evaluation evidence the prerequisite for every state transition.
I-B Contributions
- 1. 
Conceptual Synthesis (Section II): We distill the EDDOps paradigm into its essential principles, explaining why evaluation must shift from checkpoint to control loop, and why the agent registry must govern lifecycle transitions rather than merely record them.
- 2. 
Lifecycle State Machine (Section III): A formal state machine with five states and evaluation-gated transitions, defining precisely what evidence is required for each promotion or demotion.
- 3. 
Registry-as-Control-Plane Architecture (Section IV): An AgentCore instantiation where the registry orchestrates evaluation scheduling, score-driven transitions, MCP discovery, and retirement workflows—demonstrating all six EDDOps drivers (D1–D6) as cloud-native capabilities.
- 4. 
Cost-to-Performance Framework with Lifecycle Cost (Section V and Section VI): A decision framework combining weighted quality scores with production eligibility gates, cost-adjusted performance metrics, and Total Cost of Agent Ownership (TCAO) across the full lifecycle—validated through a proof-of-concept with six agents across two deployment paths.
I-C Scope and Methodology
This paper is intended as architectural validation rather than statistically significant benchmark evidence. The proof-of-concept uses a 15-case single-turn dataset and 9 multi-turn conversation scenarios with mock tool data across three foundation models deployed via two paths (managed runtime and BYO). Results demonstrate the framework’s mechanics and decision-making utility; production deployments would require larger datasets, longer monitoring windows, and formal statistical testing. We take the EDDOps conceptual framework [1] as given and focus on the engineering question: Can a managed cloud agent platform host EDDOps as a registry-governed lifecycle, and can evaluation evidence drive both model selection and agent lifecycle governance?
II Background and Foundations
II-A EDDOps Recap
EDDOps [1] positions evaluation as a first-class, lifecycle-spanning function organized around six drivers: lifecycle coverage (D1), metric mix beyond aggregates (D2), system-level anchoring (D3), adaptive evaluation (D4), closed feedback loops (D5), and meaningful human oversight (D6). The reference architecture organizes responsibilities into Supply Chain, Agent, and Operation layers connected by an Evaluation Backbone.
II-B Agent Registry in EDDOps
The original EDDOps reference architecture assigns the registry two responsibilities: (1) cataloging agent capabilities for discovery, and (2) linking evaluation evidence to deployment decisions. However, existing implementations treat the registry as a consumer of evaluation decisions rather than their governor—agents are evaluated externally, and the registry merely records the outcome.
II-C The Registry Gap
Current agent registry implementations (AWS AgentCore Registry, Azure Model Catalog, MLflow Model Registry) provide status lifecycle management but leave the coupling between evaluation evidence and status transitions to external orchestration. This creates three failure modes:
F1: Promotion without evidence. Agents advance to PUBLISHED status through manual approval without mandatory evaluation gates.
F2: Stale production agents. Published agents continue serving traffic indefinitely without re-evaluation, even as models drift or tool APIs change.
F3: Orphaned versions. Superseded agent versions persist in PUBLISHED state because no retirement policy links new evaluation evidence to old version demotion.
II-D MCP and Agent Discovery
The Model Context Protocol (MCP) [7] standardizes how agents discover and invoke tools and other agents. AgentCore’s registry supports MCP-native discovery, enabling agents to find other agents by capability rather than hardcoded endpoint. This creates a natural integration point: the registry’s lifecycle state determines discoverability—only PUBLISHED agents appear in MCP discovery results, making lifecycle governance directly operational.
III The Agent Lifecycle State Machine
III-A States
We formalize five lifecycle states for registry-governed agents:
III-B Transitions and Evidence Requirements
Each state transition requires specific evaluation evidence:
III-C Formal Definition
The lifecycle is a finite state machine \(\mathcal{L}=(S,T,E,\delta)\) where:
- • 
\(S=\{\text{DRAFT},\text{APPROVED},\text{PUBLISHED},\text{DEPRECATED},\text{RETIRED}\}\)
- • 
\(T\) = set of transitions (Table II)
- • 
\(E\) = evaluation evidence (scores, timestamps, evaluator identities)
- • 
\(\delta:S\times E\rightarrow S\) = transition function, defined only when evidence satisfies the gate predicate for the target state
The key invariant: \(\delta(s,e)=s^{\prime}\) is defined only if \(\text{gate}(s^{\prime},e)=\text{true}\). No transition occurs without satisfying evidence.
III-D Staleness Policy
A staleness policy \(\pi_{\text{stale}}(d)\) defines the maximum number of days \(d\) an agent may remain in PUBLISHED state without re-evaluation. When \(\text{now}-\text{last\_eval\_timestamp}>d\):
- 1. 
Agent is flagged as STALE (metadata annotation, not state change)
- 2. 
Automated re-evaluation is triggered
- 3. 
If re-evaluation fails gates: transition to DEPRECATED
- 4. 
If re-evaluation passes: timestamp refreshed, PUBLISHED maintained
This policy operationalizes D4 (adaptive evaluation) through the registry rather than external scheduling.
IV Registry-as-Control-Plane Architecture
IV-A Platform Overview
AWS Bedrock AgentCore [6] provides four services relevant to EDDOps instantiation:
- 1. 
Runtime—managed execution for agents built with any framework (Strands, LangChain, custom), with automatic OTEL instrumentation and scaling.
- 2. 
Evaluations—pluggable framework supporting built-in evaluators (helpfulness, faithfulness, coherence, correctness, harmfulness, answer relevancy, tool selection accuracy, tool parameter accuracy), LLM-as-a-judge [10] custom evaluators, and Lambda-based deterministic evaluators—all operating on OTEL traces.
- 3. 
Agent Registry—centralized catalog with hybrid search (keyword + semantic), governance workflows (DRAFT \(\rightarrow\) APPROVED \(\rightarrow\) PUBLISHED), MCP-native discovery, and CloudTrail audit logging.
- 4. 
Observability—OTEL-native instrumentation exporting to CloudWatch and X-Ray, providing structured traces as first-class execution output.
Together, these services satisfy the three structural prerequisites for EDDOps hosting: trace-native observability (P1, via Observability), pluggable evaluator frameworks (P2, via Evaluations), and governed registry-based discovery (P3, via Agent Registry). This paper focuses on P3—demonstrating that the registry can serve as the lifecycle control plane rather than a passive catalog.
IV-B Architectural Shift
Conventional agent deployment positions the registry as a terminal artifact:
Evaluate \(\rightarrow\) Decide \(\rightarrow\) Register (record decision)
Our architecture inverts this relationship—the registry becomes the control plane:
Register \(\rightarrow\) Evaluate \(\rightarrow\) Registry gates transition \(\rightarrow\) Discover
This inversion means agents are born into the registry at DRAFT state and the registry governs their progression based on evaluation evidence.
IV-C Extended AgentCore Mapping
IV-D Registry Record Schema
Each agent’s registry record contains evaluation-coupled metadata:
IV-E MCP-Native Discovery
AgentCore’s registry supports hybrid search (keyword + semantic) over agent records. When an orchestrating agent needs to discover a sub-agent:
- 1. 
Orchestrator queries registry: “find agents with capability: compliance_check”
- 2. 
Registry returns only PUBLISHED agents matching the capability
- 3. 
Orchestrator selects based on CAP score (cost-adjusted performance) from record metadata
- 4. 
Invocation proceeds via MCP protocol with automatic OTEL tracing
This creates a discovery-evaluation coupling: agents that fail evaluation lose discoverability, and agents that pass evaluation gain it. The registry is simultaneously the discovery index and the quality gate.
IV-F Version Management
When a new model version is evaluated (e.g., upgrading from Sonnet 4 to Sonnet 4.5):
- 1. 
New version registered as DRAFT (separate record, linked via lineage.supersedes)
- 2. 
Evaluation runs against new version using same evaluator suite
- 3. 
If new version passes gates AND WQS \(>\) current version: promote new, deprecate old
- 4. 
If new version fails: remains DRAFT, current version unaffected
- 5. 
Deprecated version enters grace period; retired after consumer migration
This prevents the “deploy and pray” anti-pattern where model upgrades bypass evaluation.
IV-G Evaluation Driver Realization (Extended)
V Empirical Validation: Full Lifecycle Exercise
V-A Experimental Setup
We built a proof-of-concept to exercise the complete agent lifecycle with six agents across two deployment paths:
All six agents are registered in AWS AgentCore Registry (ID: Rqbs73eeqpMEEwf9) with custom descriptors containing evaluation metadata. The registry comparison script (run_registry_comparison.py) orchestrates concurrent evaluation of all agents and updates both local registry state and AWS registry records.
V-B Lifecycle Exercise: Five Phases
V-B1 Phase 1: Registration (DRAFT)
All six agents were registered via create_registry_record with:
- • 
Model identification and deployment path
- • 
Tool manifest (4 tools per agent)
- • 
Initial evaluation metadata (last_eval_score: null)
- • 
MCP capability descriptors for discovery
Records created at DRAFT state—not discoverable, not serving traffic.
V-B2 Phase 2: Initial Evaluation and Gate Check
The registry comparison script invokes all six agents concurrently (ThreadPoolExecutor, max_workers=6) with five prompts each (30 total invocations), then runs in-memory evaluation:
Gate check results are written back to registry records via update_registry_record, enabling the next transition.
V-B3 Phase 3: Promotion (DRAFT \(\rightarrow\) APPROVED \(\rightarrow\) PUBLISHED)
Agents passing all gates are submitted for approval:
Sonnet and Haiku agents (both paths) were promoted to PUBLISHED. Nova Pro agents remained at APPROVED due to the multi-turn helpfulness deficit (0.22) identified during multi-turn evaluation (Section VI), pending additional evaluation with expanded test cases.
V-B4 Phase 4: Continuous Evaluation and Staleness Detection
With agents in PUBLISHED state, the staleness policy activates:
During the POC period, all agents were evaluated within the 7-day window. The staleness detection mechanism was validated by artificially backdating timestamps and confirming correct flagging.
V-B5 Phase 5: Demotion and Retirement
We simulated a demotion scenario: Nova Pro’s multi-turn helpfulness (0.22) falls below the helpfulness gate (\(\geq\) 0.70) when evaluated on the full multi-turn suite rather than single-turn only.
When the multi-turn gate is enforced, Nova Pro transitions: APPROVED \(\rightarrow\) remains APPROVED (cannot advance to PUBLISHED). For a hypothetical scenario where it had been PUBLISHED, the transition would be PUBLISHED \(\rightarrow\) DEPRECATED with a 30-day grace period before RETIRED.
V-C Cross-Agent Discovery via MCP
We validated MCP-native discovery by querying the registry for agents matching specific capabilities:
Key finding: DEPRECATED and DRAFT agents are excluded from discovery results, making lifecycle governance operationally enforced rather than advisory.
V-D Registry Update Flow
After each evaluation cycle, scores are written back to both local state and AWS registry:
This dual-write pattern ensures consistency between the operational registry (AWS) and the analytical registry (local JSON for reporting and CI/CD integration).
V-E Cost-to-Performance Decision Framework
To convert evaluation evidence into model selection decisions, we propose a structured method with three components.
V-E1 Weighted Quality Score (WQS)
where \(s_{i}\) are component scores and \(w_{i}\) are domain-specific weights (\(\sum w_{i}=1\)). For the HR/compliance domain: Task Success (0.25), Faithfulness (0.20), Helpfulness (0.15), Coherence (0.15), Tool Reliability (0.15), Multi-turn Robustness (0.10).
V-E2 Production Eligibility Gates
A model is eligible only if all gates pass: Faithfulness \(\geq 0.80\), Correctness \(\geq 0.90\), Tool Accuracy \(\geq 0.90\), Helpfulness \(\geq 0.70\), Latency \(\leq 15{,}000\)ms, Harm rate \(\leq 5\%\). Without gates, naive cost-optimization would select the cheapest model regardless of quality.
V-E3 Cost-Adjusted Performance (CAP)
CAP quantifies value-for-money but must be interpreted alongside eligibility. A high CAP with failed gates indicates a model that is cheap but unsafe.
Key insight: Nova Pro has the highest CAP (4.48) but the lowest WQS (0.859) and weakest multi-turn performance (0.22). The framework makes this tradeoff explicit and governable. The cost difference between Sonnet ($0.0084) and Nova Pro ($0.0019) is $0.0065 per interaction—at 10,000 interactions/month, this is $65/month, negligible compared to the risk of incorrect compliance advice.
VI Lifecycle Cost Extension
VI-A Beyond Per-Interaction Cost
The cost-to-performance framework (Section V) introduces Cost-Adjusted Performance (CAP) measuring value-for-money at the interaction level. However, the full lifecycle introduces additional cost dimensions invisible to per-interaction analysis:
- • 
Evaluation cost: Each evaluation cycle consumes LLM judge tokens, Lambda invocations, and compute time
- • 
Registry operations: API calls for record creation, updates, searches, and governance workflows
- • 
Version proliferation: Multiple concurrent versions consume runtime resources even when deprecated
- • 
Staleness re-evaluation: Periodic re-evaluation of stable agents adds ongoing cost
- • 
Discovery overhead: MCP search queries against the registry at agent-to-agent invocation time
VI-B Total Cost of Agent Ownership (TCAO)
We extend the per-interaction cost framework with a lifecycle cost model:
where:
with \(n\) = monthly interactions, \(e\) = evaluation cycles per month, \(c_{\text{eval\_cycle}}\) = cost per evaluation cycle, \(r\) = registry operations per month, \(v\) = concurrent versions maintained.
VI-C Empirical Lifecycle Cost
Key finding: Evaluation overhead is negligible relative to interaction cost—$2.10/month for continuous quality assurance vs. $84/month for Sonnet interactions. This validates the EDDOps premise that continuous evaluation is economically viable for enterprise deployments.
VI-D Lifecycle-Adjusted CAP (L-CAP)
The L-CAP values are slightly lower than per-interaction CAP because they incorporate evaluation overhead. The relative ranking is unchanged, confirming that lifecycle governance cost does not alter model selection decisions at enterprise scale.
VI-E Break-Even Analysis
At what interaction volume does evaluation cost become negligible (\(<\)1% of TCAO)?
For Sonnet: \(n=2.10/(0.01\times 0.0084)=25{,}000\) interactions/month. For Nova Pro: \(n=2.10/(0.01\times 0.00192)=109{,}375\) interactions/month.
Implication: For high-volume deployments (\(>\)25K interactions/month), lifecycle governance is essentially free. For lower-volume deployments, evaluation frequency can be reduced (weekly instead of twice-weekly) to maintain the \(<\)1% threshold.
VII Discussion
VII-A Insights from Registry-as-Control-Plane
Insight 1: Registration-first inverts the evaluation relationship. When agents are born into the registry at DRAFT state, evaluation becomes a prerequisite for capability rather than a validation of it. This subtle inversion eliminates the “deploy first, evaluate later” anti-pattern that plagues enterprise agent deployments.
Insight 2: Discovery-evaluation coupling creates self-governing systems. Because only PUBLISHED agents appear in MCP discovery results, the system is self-governing: agents that degrade lose consumers automatically (via deprecation removing discoverability), without requiring manual intervention or consumer notification beyond the grace period.
Insight 3: Staleness detection operationalizes D4 without external schedulers. By embedding staleness policy in the registry itself, adaptive evaluation (D4) becomes an intrinsic property of the system rather than an external cron job. The registry knows when its agents need re-evaluation because it tracks evaluation timestamps as first-class metadata.
Insight 4: Version lineage prevents orphaned agents. The supersedes/superseded_by links in registry records create a directed graph of agent evolution. When a new version is promoted, the old version’s deprecation is automatic—not a separate manual process that might be forgotten.
Insight 5: Lifecycle cost is negligible at enterprise scale. The $2.10/month evaluation overhead per agent (at 4 cycles/month) is 2.5% of Sonnet’s interaction cost and 10.9% of Nova Pro’s. Even for the cheapest model, continuous evaluation adds less than 11% overhead—a trivial cost for production quality assurance.
Insight 6: Dual deployment paths require unified governance. The POC demonstrates that managed (AgentCore Runtime) and BYO (ADOT) agents can coexist in the same registry with identical lifecycle governance. The registry abstracts deployment topology, enabling organizations to migrate between paths without changing governance workflows.
VII-B The Complete EDDOps Loop
With registry-as-control-plane, the full EDDOps loop becomes:
- 1. 
Register: Agent enters registry at DRAFT (born evaluated)
- 2. 
Evaluate: Initial evaluation against gate criteria
- 3. 
Promote: Evidence-gated transition to APPROVED, then PUBLISHED
- 4. 
Discover: MCP-native discovery by orchestrators and consumers
- 5. 
Monitor: Online evaluation with score feedback to registry
- 6. 
Re-evaluate: Staleness policy triggers periodic re-assessment
- 7. 
Evolve: New versions registered, evaluated, promoted; old versions deprecated
- 8. 
Retire: Deprecated agents retired after grace period
Each step is governed by the registry and evidenced by evaluation. No step occurs without the registry’s involvement, and no transition occurs without evaluation evidence.
VII-C Comparison with Conventional Approaches
VII-D Limitations
Scale. The POC operates with 6 agents and 5 prompts. Production registries may contain hundreds of agents requiring efficient batch evaluation and priority scheduling.
Governance latency. The APPROVED \(\rightarrow\) PUBLISHED transition requires human sign-off (D6), introducing latency. Automated fast-track policies for low-risk updates (e.g., prompt-only changes) are not yet formalized.
Cross-registry federation. The architecture assumes a single registry. Multi-team, multi-account deployments require registry federation patterns not addressed here.
Evaluation cost at scale. While negligible per-agent, evaluation cost scales linearly with agent count. Organizations with 100+ agents need evaluation scheduling optimization (priority queues, risk-based frequency).
MCP maturity. MCP-native discovery is demonstrated conceptually but the protocol’s agent-to-agent patterns are still evolving. Production implementations may require additional capability negotiation beyond what the current registry schema supports.
VII-E Generalizability
The lifecycle state machine and registry-as-control-plane pattern are platform-agnostic:
The TCAO framework and lifecycle state machine can be implemented on any platform providing: (1) a registry with status management, (2) an evaluation framework producing scores, and (3) an automation layer connecting scores to status transitions.
VIII Related Work
EDDOps. Xia et al. [1] established the conceptual foundations with a process model and reference architecture. Kang and Wang [3] provided an early implementation-oriented instantiation mapping EDDOps onto AWS AgentCore with a cost-to-performance framework. This paper extends that work by formalizing the registry’s role as lifecycle governor.
Model Registries. MLflow Model Registry [8] provides stage-based lifecycle (Staging, Production, Archived) but without evaluation-gated transitions. Azure Model Catalog offers discovery but not governance workflows. AgentCore Registry provides the most complete feature set for EDDOps hosting.
Agent Lifecycle. Bass et al. [2] discuss agent engineering practices but do not formalize lifecycle governance. The AgentOps paradigm [9] emphasizes observability without connecting it to registry-based lifecycle management.
Agent Evaluation. AgentBench [12] provides benchmark suites for evaluating LLMs as agents but does not address continuous evaluation, feedback loops, cost, or governance. LLM-as-a-Judge [10] established scalable automated evaluation; our framework incorporates this as one evaluator type within a hybrid system mandating calibration and lifecycle coupling.
MCP and Discovery. The Model Context Protocol [7] standardizes tool and agent discovery. Our contribution connects MCP discovery to lifecycle state, making governance operationally enforced through discoverability.
Cost-Aware ML Operations. Prior work on MLOps cost [11] focuses on inference optimization. TCAO extends this to the full lifecycle including evaluation, governance, and version management overhead.
Agent Security. Li et al. [5] demonstrate guardrail limitations. Registry-governed lifecycle adds a structural defense: agents failing security evaluators cannot reach PUBLISHED state and are therefore undiscoverable.
IX Conclusion
This paper presents a complete EDDOps instantiation that formalizes the Agent Registry as the active control plane governing the full agent lifecycle. Through a five-state lifecycle state machine with evaluation-gated transitions, we demonstrate that:
- 1. 
The registry can govern agent lifecycle from birth (DRAFT) through production (PUBLISHED) to retirement (RETIRED), with every transition requiring evaluation evidence.
- 2. 
MCP-native discovery coupled to lifecycle state creates self-governing systems where quality degradation automatically reduces agent discoverability.
- 3. 
Lifecycle cost (evaluation overhead, registry operations) is negligible at enterprise scale—less than 11% overhead even for the cheapest model at moderate volume.
- 4. 
The complete EDDOps loop—register, evaluate, promote, discover, monitor, re-evaluate, evolve, retire—can be operationalized on AWS AgentCore with six agents across two deployment paths.
For practitioners: treat the registry as your agent’s lifecycle governor, not its obituary. Register agents at DRAFT before any evaluation. Encode gate criteria as registry policy. Let staleness detection drive re-evaluation scheduling. Use MCP discovery to make governance operationally enforced. The result is a system where agents are born evaluated, live under continuous evaluation, and retire when evaluation evidence warrants—achieving the full promise of Evaluation-Driven Development and Operations.
IX-A Future Work
Registry federation for multi-team governance; evaluation scheduling optimization for large agent populations; automated fast-track policies for low-risk changes; agent-to-agent evaluation (evaluating composed agent systems); registry-driven A/B testing with traffic splitting based on evaluation confidence; and formal verification of lifecycle state machine properties (liveness, safety).
AI Declaration
This research employed Claude (Anthropic) for literature search assistance, draft structuring, and iterative revision. All claims, analysis, lifecycle state machine formalization, architectural design decisions, evaluation framework design, and cost model calculations were directed and verified by the human authors. Evaluation infrastructure was implemented by the authors using AWS Bedrock AgentCore. The authors take full responsibility for all content.
References
- [1] B. Xia, Q. Lu, L. Zhu, Z. Xing, D. Zhao, and H. Zhang, “Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture,” arXiv:2411.13768v3, 2025.
- [2] L. Bass et al., “Engineering AI Agents,” IEEE Software, 2025.
- [3] R. Kang and V. Wang, “Evaluation-Driven Development for Enterprise LLM Agents: A Cost-to-Performance Framework on AWS AgentCore,” arXiv preprint, 2026.
- [4] Q. Lu et al., “Towards a Reference Architecture for Foundation Model Based Systems,” arXiv:2304.15018, 2024.
- [5] Q. Li et al., “A Comparative Evaluation of AI Agent Security Guardrails,” arXiv:2604.24826v1, 2026.
- [6] Amazon Web Services, “Amazon Bedrock AgentCore Developer Guide,” 2025. [Online]. Available: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/
- [7] Anthropic, “Model Context Protocol Specification,” 2024. [Online]. Available: https://modelcontextprotocol.io/
- [8] Databricks, “MLflow Model Registry,” 2024. [Online]. Available: https://mlflow.org/docs/latest/model-registry.html
- [9] Y. Dong et al., “A Taxonomy of AgentOps for Enabling Observability of Foundation Model Based Agents,” arXiv preprint, 2024.
- [10] L. Zheng et al., “Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena,” in NeurIPS, 2023.
- [11] B. Sarmah et al., “Choosing the Right LLM for the Task: Cost-Performance Analysis,” arXiv preprint, 2024.
- [12] X. Liu et al., “AgentBench: Evaluating LLMs as Agents,” arXiv:2308.03688, 2023.
