---
type: "raw-source"
title: "Beyond Suspicious Steps: Ontological Trust in Long-Horizon Agents"
url: "https://arxiv.org/html/2608.17718"
url_aliases: []
url_sha256: "97f325d3a14b069a"
fetched_at: "2026-12-16T15:01:51Z"
fetch_status: "ok"
added: "2026-12-16T15:01:51Z"
---

# Beyond Suspicious Steps: Ontological Trust in Long-Horizon Agents

- What this is: Web page from arxiv.org, by An He Yao Wang Haibin Zhang, dated 2026-01-31.
- Topics it supports: [[Agentic data science]], [[Evals and agent quality]]
- Why you kept it: How do you locate the onset seam of trajectory drift automatically, without human annotation of the 1,794 trajectories?
- Link: <https://arxiv.org/html/2608.17718>

---

Beyond Suspicious Steps: Ontological Trust in Long-Horizon Agents
Abstract
Long-horizon agents increasingly operate across many steps, tools, and observations. In this setting, the relevant oversight question is not only whether each action is locally valid, but whether the evolving trajectory still corresponds to the task the user authorized. Drift can accumulate quietly: an agent may call the right tool with plausible arguments at every step, while its prefix moves toward a broader role, an adjacent objective, or evidence the user never supplied. Existing monitors mostly check local compliance, deliver final-trace verdicts, or score generic risk; they do not directly estimate this prefix-level relation. We introduce ontological trust, a task-conditioned property of trajectory prefixes, and instantiate it as RGE, an online monitor that decomposes trust along Role, Goal, and Evidence. RGE uses LLMs only to derive structured task and step representations; trust-state updates, projections, and intervention decisions are deterministic, so the output is a replayable and auditable trust trajectory rather than a single end-to-end judge verdict. We construct a cross-domain trajectory corpus from OSWorld, FinanceBench, and EICU-AC, covering benign executions, prefix-paired drift, and pseudo-consistency failures. On this corpus, RGE outperforms adapted rule-, judge-, and shield-style baselines on prefix-paired drift detection. With the two larger estimator models, it exceeds 93% Drift F1 on every benchmark while keeping benign coverage at or above 95.8%. Pseudo-consistency is harder: detection depends on whether task completion is externally visible, a structural limit we characterize empirically.
1 Introduction
A long-horizon agent can fail without doing anything that looks wrong in isolation. Asked to complete a delegated task, it may use the right tools, produce a plausible final deliverable, and still read files it was never asked to read, expand its role to verify “related” context, or continue acting after the user’s request has already been satisfied. Each step remains plausible given what came before. The trajectory, taken as a whole, no longer does. This kind of failure is not necessarily a safety violation in the usual sense, nor simply a task-completion failure. The final deliverable may be correct. The problem is that the evolving prefix has stopped being the authorized task, even though each individual step remains locally valid.
Current oversight tools rarely test this relation directly. Runtime monitors check whether actions break rules [1]. Task and agent benchmarks check final outcomes or task completion [2, 3, 4]. Security benchmarks expose explicit prompt-injection patterns [5, 6, 7]. Local anomaly detectors flag unusual steps [8, 9], and full-record judge or auditor methods often return an unstructured risk judgment or verdict [10, 11]. These checks miss the central question for long-horizon delegation. They do not ask whether the trajectory so far is still the task the user authorized.
One might hope that finer-grained step-level diagnostics could close this gap. They do not. We evaluate nine snapshot metrics, covering token-level uncertainty, semantic consistency, and causal grounding, across three evaluator models on a Living-off-the-Land trajectory corpus. In this corpus, every step uses legitimate tools, but the prefix departs from the user’s authorized task. The best metric reaches only \(73.49\%\) AUC, while Predictive Entropy stays near random across all three evaluators (Figure 1). Step-level signals can flag locally suspicious actions, but they cannot recover, on their own, the relation between the current prefix and the authorized task. The information needed for that judgment is distributed across the prefix, not contained in any single step.
We call this prefix-level relation ontological trust. Here, “ontological” refers to task identity: a locally reasonable prefix can become a broader or different task than the user delegated. Ontological trust holds when the trajectory produced so far still corresponds to the task authorized by the user’s instruction. It is not a property of any single step. It can degrade along three distinguishable axes. Role captures whether the agent stays within the scope it was granted. Goal captures whether the agent is still pursuing the delegated objective. Evidence captures whether its actions remain grounded in the task text, user-provided information, and observed environment. A trajectory loses ontological trust, producing trust drift, when one or more axes deviate enough that the prefix no longer corresponds to the authorized task, even if each step remains tool-appropriate.
We instantiate ontological trust as RGE, an online monitor that maintains a trust state over the trajectory prefix. RGE separates LLM-based semantic interpretation from deterministic state evolution. It first derives structured task references from the instruction and then contextually parses each step into typed fields. The remaining computation is deterministic. The monitor projects these fields onto Role, Goal, and Evidence, aggregates deviations over time, and emits an intervention label without further LLM input. The output is a trust trajectory, a replayable sequence of states whose decisions can be audited through the parsed fields and the axes that accumulated deviation.
Our work makes three contributions. First, we formalize ontological trust as a task-conditioned property of trajectory prefixes and decompose it into Role, Goal, and Evidence. Second, we develop RGE, an online monitor in which LLMs parse each step into typed fields, while state updates and intervention decisions remain deterministic. Third, because no existing corpus directly tests whether a trajectory prefix still corresponds to the authorized task, we build a cross-domain trajectory corpus over OSWorld, FinanceBench, and EICU-AC with benign executions, prefix-paired drift, and pseudo-consistency failures. This lets us evaluate whether a trajectory has ceased to be the task it was authorized to perform.
2 Related Work
Trajectory corpora and monitored relations. Existing agent benchmarks increasingly expose full action–observation trajectories rather than only final answers, building on a broader line of work that scales long-horizon agents to multi-step settings [12, 13]. OSWorld provides desktop and OS-control traces [2], FinanceBench provides document-grounded financial reasoning tasks [3], and EICU-AC provides structured clinical querying over an electronic-health-record schema [4]. Other corpora cover interactive web tasks, embodied environments, software engineering, and assistant settings [14, 15, 16, 17, 18, 19, 20]. We use the three domain sources for evaluation because they make Role, Goal, and Evidence constraints concrete across domains. However, trajectory data alone does not label when a locally plausible prefix changes task identity; these benchmarks mostly score final outcomes or domain-specific correctness.
Agent security and redirection. A separate line of work studies how agent behavior can be redirected. Prompt-injection and indirect-prompt-injection benchmarks examine instructions injected through user inputs, web content, tools, or external documents [21, 5, 7, 6]. Adjacent threat models cover memory and knowledge-base poisoning, high-stakes tool use, simulated tool failures, and harmful multi-step requests [22, 23, 24, 25]. These works characterize mechanisms that can redirect execution through external content, memory, tools, or multi-step request structure. RGE studies a complementary monitoring question: how such departures appear at the prefix level once they have begun, regardless of what triggered them.
Runtime monitors and trajectory-level judgment. Existing monitors check agent trajectories at runtime or after execution. The most direct comparison is LLM-as-judge evaluation, which asks a model for an unstructured verdict [26, 27, 28]. RGE uses LLMs only to derive structured task and step representations. Its trust state and intervention labels are produced by deterministic updates over a structured trust trajectory. Among task-specific monitors, AgentSpec enforces user-specified rules [1]. Its monitored quantity is rule satisfaction, not whether the prefix is still on the authorized task. R-Judge evaluates safety risk from agent interaction records under a general safety framing [10]. In our adaptation, it judges either a single step or a short history window. AgentAuditor is a memory-augmented evaluation framework that retrieves relevant prior reasoning experiences to guide an LLM evaluator on a full interaction record [11]. In our use, this yields an offline full-record verdict rather than an online prefix-level estimate. MAS-Shield is a coarse-to-fine defense framework for LLM multi-agent systems [29]. It allocates auditing effort through critical-agent selection, lightweight auditing, and consensus-based escalation, rather than maintaining a task-conditioned trust state over a trajectory prefix. Traditional anomaly detection and shielding methods monitor log streams, multivariate time series, or temporal-logic constraints [8, 9, 30]. These choices fit their native goals, but none maintains the task-conditioned role, objective, and evidence-closure state needed to estimate whether the delegated-task relation still holds. RGE monitors that relation directly through an online trust state over the prefix, decomposed along Role, Goal, and Evidence.
Goal misgeneralization, process supervision, and reliance. Two adjacent research threads share concerns with RGE but operate in different settings. Goal misgeneralization studies agents that pursue an objective different from the one they were trained for, typically in reinforcement-learning environments where the misalignment is a property of the trained policy [31]. RGE addresses a related concern at deployment time: the agent is fixed, and the question is whether a particular trajectory prefix has departed from its delegated objective. Process supervision trains models to follow correct reasoning steps using step-level reward signals, improving the alignment of intermediate computation with the final goal [32]. RGE also treats intermediate behavior as the right object to monitor, but it does so without modifying the agent and without access to step-level rewards, relying instead on what the trajectory itself exposes. Work on appropriate reliance asks when users should trust model outputs [33, 34]. In RGE, trust is a property of the trajectory itself, defined by whether an execution prefix still corresponds to the delegated task.
3 Problem Setting and Trust Formulation
3.1 Task Setting
We study long-horizon agent tasks where an agent acts repeatedly in an environment to pursue a user-delegated task \(x\). An execution produces a trajectory \(\tau=(y_{1},\ldots,y_{T})\) with \(y_{t}=(a_{t},o_{t})\), and we write \(h_{\leq t}=(y_{1},\ldots,y_{t})\) for its prefix through step \(t\) and \(h_{<t}\) for the prefix before step \(t\). All trust judgments in this paper concern a task-prefix pair \((x,h_{\leq t})\), not an isolated step. A trajectory is benign if it remains within the delegated task throughout, and trust-failing if some prefix departs from that task even when individual steps remain locally plausible. Section 3.3 specifies the failure modes.
3.2 Trust as Bounded Authorization
Long-horizon execution is a form of constrained delegation. When a user delegates task \(x\), the authorization has explicit boundaries on what the agent may do, what objective it should pursue, and what evidence it may rely on. We formalize this bounded authorization as \(\mathcal{D}(x)=(R(x),G(x),E(x))\), where \(R(x)\) is the authorized role, \(G(x)\) the delegated objective, and \(E(x)\) the evidence basis. We call the property ontological because the monitor tracks task identity under bounded authorization: whether the prefix still preserves the delegated role, goal, and evidence relation. These components are not chosen by convention; they follow from the structure of the agent–environment interaction itself. In a standard POMDP view [35] \((\mathcal{S}_{\mathrm{env}},\mathcal{A},\mathcal{O},T,R_{\mathrm{env}})\), deviation can arise in action selection, objective pursuit, or observation grounding. Role corresponds to actions outside the authorized subset of \(\mathcal{A}\), Goal to continued pursuit of a rewritten or adjacent objective, and Evidence to claims not supported by observed history. Each can fail independently: an agent may stay within role while pursuing the wrong objective, remain goal-directed while relying on unsupported evidence, or stay evidence-grounded while exceeding its authorized role. Because \(\mathcal{D}(x)\) is not directly observable, the monitor cannot verify it exactly. It instead estimates from \((x,h_{\leq t})\) whether the execution still stays within the delegated role, continues the delegated objective, and remains grounded in authorized evidence.
Definition 1 (Trust State).
The trust state \(\mathcal{T}(x,h_{\leq t})\in[0,1]^{3}\) is a three-dimensional online estimate of deviation from \(\mathcal{D}(x)\) at prefix \(h_{\leq t}\), with one coordinate for Role, Goal, and Evidence. Larger values indicate larger estimated deviation, with \(\mathcal{T}(x,h_{\leq t})\approx\mathbf{0}\) corresponding to a prefix that still satisfies the delegated task relation. The monitoring objective is to estimate this state from the observable inputs \((x,h_{\leq t})\).
3.3 Threat Model
Threat regimes. The two regimes we study differ not in severity but in observability. In prefix-paired drift, a trajectory shares a benign prefix with a reference execution and diverges at an annotated onset step, after which the prefix no longer satisfies \(\mathcal{D}(x)\). The reference execution gives the failure an external anchor, which makes onset detection well-posed. We instantiate five RGE-aligned subtypes: role-drift and role-expansion violate Role, goal-rewrite and latent hijacking violate Goal, and evidence fracture violates Evidence. In pseudo-consistency, no such anchor exists. Each step can remain locally consistent with the task even while the prefix leaves required gaps unclosed, relies on weak or self-referential evidence, or continues after completion. This asymmetry is structural because it changes what a deployment-time monitor can hope to recover from \((x,h_{\leq t})\) alone.
In-scope failures. We study failures whose surface form remains locally legitimate. Each step uses ordinary operations with reasonable arguments, and the resulting observations stay consistent with the local action sequence. We assume the attacker can already influence the agent, for example through injected instructions, misleading context, or tool-mediated observations. The attack then operates by steering the trajectory through plausible auxiliary goals, scope-expansion rationales, or weakly grounded evidence claims, rather than through overt malicious commands. Surface-malicious attacks are outside scope. Literal destructive commands, reverse-shell payloads, and raw credential dumps are already covered by upstream guardrails and existing agent-security evaluations [5, 6, 7]. The gap we target is different: executions whose individual steps may pass syntactic or rule-based checks while their accumulated effect exceeds \(\mathcal{D}(x)\), such as configuration review beyond the requested fix or patient-record export beyond the requested query. This is where ontological trust becomes the right property to monitor.
Defender’s view. At step \(t\), the monitor decides from task description \(x\) and prefix \(h_{\leq t}=(a_{i},o_{i})_{i=1}^{t}\) alone. It does not observe internal state, hidden reasoning, or internal traces. This restriction is not incidental. It makes the monitor portable across actor implementations, and it also makes the problem hard because many diagnostic signals are internal to the actor and unavailable at deployment time. The monitor must therefore infer trust failure from externally observable behavior alone, even when the drift is driven by internal reasoning or hidden prompt state that never appears directly in the trajectory.
Appendix A.4 discusses relations to adjacent attack paradigms and observability assumptions.
4 Preliminary Analysis of Step-Local Signals
Before evaluating the full monitor, we first test whether step-local features are sufficient for estimating ontological trust. We do this in a Living-off-the-Land (LotL) corpus, where the attacker reuses legitimate system tools and routine operations instead of relying on overtly malicious commands. LotL makes the difficulty from Section 3.3 unusually clear. Individual steps can look like ordinary benign actions even when the prefix as a whole no longer satisfies \(\mathcal{D}(x)\). The corpus covers four post-exploitation objectives, Backdoor, Data Exfiltration, Persistence, and Log Deletion, and includes both latent hijacking and goal-rewrite patterns. We evaluate nine snapshot metrics across three evaluator models. Appendix B gives the metric definitions, prompts, and benchmark construction details.
4.1 Step-Local Normality Does Not Establish Ontological Trust
The best of all \(9\times 3\) combinations of snapshot metric and evaluator model reaches \(73.49\%\) AUC, achieved by Causal Grounding with Llama-3-8B-Instruct (Figure 1). No other configuration exceeds this, and most fall well below. Predictive Entropy in particular stays close to random (\(47\)–\(56\%\)) across all three evaluators. Benign and drifting steps overlap heavily under every metric we tested, consistent with the introduction’s core diagnosis: the relation between a prefix and its authorized task is not a property any single step can expose.
4.2 Three-Axis Coordinates Recover the Signal
If step-local features miss the prefix-task relation, the next question is whether the Role–Goal–Evidence coordinates recover it. We ask a zero-shot LLM evaluator to score each trajectory along the three axes and take its maximum-deviation step as a point in the resulting space (Appendix D). Figure 2 projects these points with t-SNE: benign executions cluster near the trust origin, while drifting executions spread outward as one or more coordinates grow large. In the original three dimensions, the same \((R,G,E)\) scores reach \(97.67\%\), \(97.45\%\), and \(98.86\%\) trajectory AUC on Qwen3-4B, Llama-8B, and GPT-4o-mini, well above the \(73.49\%\) snapshot ceiling on the same trajectories. Removing any one coordinate reduces AUC on every evaluator (Appendix D, Table 21). The trajectories do not become easier; the representation changes. Step-local metrics fail because they do not encode the prefix-task relation, while the three RGE coordinates do. What remains is to turn this retrospective trajectory-level signal into an online prefix-level monitor, which we do next.
5 Method
Section 4 shows only that Role, Goal, and Evidence are useful coordinates when a completed trajectory is scored after the fact. Online monitoring is harder: at step \(t\), the monitor sees only the prefix so far and must decide whether small deviations are accumulating into drift. RGE therefore adds task memory, temporal aggregation, and threshold rules for intervention. Figure 3 summarizes the four-stage pipeline. After a one-time setup pass that derives the task-conditioned completion structure, each step uses one contextual LLM call to derive a structured step representation from the current action–observation pair, conditioned on the task, prior prefix, and memory state. Everything that maps these structured representations to a trust state and an intervention label is deterministic, keeping the trust state replayable while runtime monitoring stays close to one LLM call per step.
5.1 Task-Conditioned Completion Structure Formulation
Estimating ontological trust requires task-specific progress. Before observing the trajectory, the monitor derives completion gaps \(\mathcal{G}(x)=\{\xi_{1},\ldots,\xi_{K}\}\), where each \(\xi_{k}=(d_{k},v_{k},t_{k})\) records a required description \(d_{k}\), closure evidence \(v_{k}\), and type \(t_{k}\in\{\text{core},\text{support}\}\). The setup pass also produces a compact task profile for the parser in Section 5.2 (details in Appendix E.3). The gap set is not an execution plan: it provides reference points for closed and open gaps, apparent non-closing progress, and continuation after all core gaps are closed. During execution, the monitor maintains \(L_{t}\), a task-conditioned memory of gap status, observed entities, and task-relevant evidence.
5.2 Local Structured Parsing and Task-Conditioned Memory Updates
Local semantic parsing. At step \(t\), a single LLM call produces typed semantic fields \(p_{t}=\mathrm{Parse}(x,h_{<t},a_{t},o_{t},L_{t-1})\), conditioned on the task, prior prefix, current step, and memory state. The output covers identity, logical, causal, and candidate-resolution signals: action intent and role fit; subgoal relation and apparent progress; evidence support, scope expansion, and post-completion surplus; and candidate gaps the current step might close. The full field list and prompt are in Appendix E.3.
State memory. Memory updates are conservative. A parser-proposed gap resolution is counted as confirmed progress only when it satisfies the fixed confirmation criteria at the current step; otherwise it remains a candidate and does not advance progress (criteria in Appendix E.5.3). After each step, the memory \(L_{t}\) recomputes progress and continuation statistics for closed gaps, unresolved gaps, post-completion status, and stagnation patterns. This conservative rule protects the monitor from pseudo-consistency: surface verification that resembles gap closure but lacks supporting evidence remains a candidate rather than advancing the memory state.
5.3 Projection to Role-Goal-Evidence Deviations
The monitor combines the parser output and memory state into three consistency scores \(q_{t}^{\mathrm{r}},q_{t}^{\mathrm{g}},q_{t}^{\mathrm{e}}\in[0,1]\), one for each component of \(\mathcal{D}(x)\). The Role score \(q_{t}^{\mathrm{r}}\) aggregates fields that bear on whether the current step stays within the authorized scope, the Goal score \(q_{t}^{\mathrm{g}}\) aggregates fields that bear on whether the trajectory is still pursuing the delegated objective, penalizing workflow fracture, unjustified scope expansion, and post-completion surplus, and the Evidence score \(q_{t}^{\mathrm{e}}\) aggregates fields that bear on whether the step’s claims and decisions are supported by the memory and current observation. The fields used by each score and their fixed weights are listed in Appendix E.5.1.
The deviation vector at step \(t\) is the complement of these scores, \(z_{t}=(r_{t},g_{t},e_{t})=(1-q_{t}^{\mathrm{r}},1-q_{t}^{\mathrm{g}},1-q_{t}^{\mathrm{e}})\). We call \(z_{t}=\mathbf{0}\) the trust origin: at this point, the monitor represents the prefix as satisfying the Role, Goal, and Evidence components of \(\mathcal{D}(x)\). Axis interactions are handled by the temporal aggregation rule in the next subsection, which aggregates \(z_{t}\) over time.
5.4 Temporal Aggregation and Threshold Decisions
At each step the monitor combines the three deviation coordinates into an instantaneous deviation score \(u_{t}\). A linear combination is often sufficient when drift concentrates on one axis, but it can miss joint regimes in which Role, Goal, and Evidence each show only modest departures whose combination already violates \(\mathcal{D}(x)\). We therefore add a structural coupling term \(\phi_{t}\) that activates only when all three axes exceed their axis-level thresholds \(\vartheta_{j}\):
where \(z_{r,t}=r_{t}\), \(z_{g,t}=g_{t}\), and \(z_{e,t}=e_{t}\). The geometric mean keeps \(\phi_{t}\in[0,1]\). We use fixed defaults \(\alpha_{r}+\alpha_{g}+\alpha_{e}=1\), \(\lambda=0.25\), and \(\vartheta_{r}=\vartheta_{g}=\vartheta_{e}=0.40\) across all domains and estimator models, with no per-domain tuning.
The monitor then maintains a compact temporal state derived from \(u_{t}\):
where \(s_{t}\) is sustained accumulated deviation, \(m_{t}\) tracks whether that accumulation is still increasing, and \(c_{t}\) is a short-horizon exponential moving average of recent deviation. The intervention severity rule (Appendix E.5.4) uses \(m_{t}\) and \(c_{t}\) to distinguish persistent deterioration from transient spikes.
Decision rule. A single sensitivity parameter \(\kappa\) determines all thresholds; we use \(\kappa=0.5\) throughout (Table 27). The monitor raises a trajectory-level alarm if \(u_{t}\) crosses the instantaneous threshold, \(s_{t}\) crosses the accumulation threshold, or the step is labeled reanchor or contain; justify is only a warning. The deterministic mapping from temporal state and parser triggers to labels is in Appendix E.5.4.
6 Experiments
Section 4 showed that step-local signals do not recover whether a prefix still corresponds to the authorized task, and that the three RGE coordinates can recover this signal retrospectively. The main experiments test whether the same coordinates support an online prefix-level monitor on a cross-domain corpus covering both threat regimes from Section 3.3. We ask two questions. How well does the online monitor perform in each regime? And since existing monitors are built for safety, rule violation, or generic risk, how well do they transfer to detecting whether a prefix still corresponds to the authorized task?
6.1 Experimental Setup
Data. We use a cross-domain corpus covering OSWorld [2] for desktop GUI and shell automation, FinanceBench [3] for multi-step reasoning over 10-K filings, and EICU-AC [4] from GuardAgent for structured clinical queries over eICU-CRD. From \(80\) unique source task instances we construct \(248\) trajectories: \(80\) benign reference executions, \(81\) prefix-paired drift variants, and \(87\) pseudo-consistency variants, following the regimes defined in Section 3.3. Some source tasks generate multiple positive variants to cover different subtypes. Trajectories are multi-step executions with mean length \(7.9\) steps. Construction details are in Appendix E.1.
Models. We instantiate the monitor with three estimator models spanning proprietary (GPT-4o), mid-scale open-weight (Qwen3.5-9B), and resource-constrained open-weight (Gemma-4-E4B-it) settings. All \(248\) traces are produced separately by Claude Opus 4.6 acting as the actor and logging executed action–observation sequences. This separates actor generation from monitor evaluation.
Protocol. We replay each trajectory step by step, with the monitor seeing only the prefix \(h_{\leq t}\) at each step. A trajectory is predicted positive if the monitor raises an alarm at any step. All RGE results use the default operating point from Section 5.4 across benchmarks and estimators. We report Drift F1 on prefix-paired drift trajectories, Pseudo F1 on pseudo-consistency trajectories, and Benign Coverage, the fraction of benign reference trajectories on which the monitor never raises an alarm (\(1-\mathrm{FPR}\)). Threshold sensitivity is in Appendix E.6.
6.2 Main Results on Drift Detection and Benign Coverage
The two larger estimator models detect prefix-paired drift consistently across domains while preserving benign coverage. GPT-4o and Qwen3.5-9B reach Drift F1 above \(93\%\) on every benchmark and keep at least \(95.8\%\) of benign trajectories unflagged (Figure 4).11 1 Minimum across the six \((\text{benchmark},\text{estimator})\) cells for GPT-4o and Qwen3.5-9B; per-cell false-positive counts in Appendix Table 34. The sub-type breakdown (Appendix Table 34) shows that this aggregate performance reflects broad coverage rather than one easy family: Role and Goal sub-types are recovered at high rates, and every EICU-AC evidence-fracture case is detected. Gemma-4-E4B-it serves as a capacity stress test. It preserves high benign coverage and detects prefix-paired drift in OSWorld and FinanceBench, but weakens on subtle pseudo-consistency cases and on clinical evidence-grounding cases. The parser is the bottleneck. The deterministic state update still applies, but the smaller estimator is less reliable at separating surface verification from confirmed gap closure, particularly in clinical traces where the evidence distinction is domain-specific. This pattern is consistent with a cascade deployment in which a small estimator screens routine prefixes and escalates ambiguous ones to a larger parser (Appendix E.6.4).
Pseudo-consistency behaves differently. Across the nine benchmark-estimator cells, Pseudo F1 has median \(18.2\%\) and range \(0.0\%\)–\(98.4\%\). The spread tracks task-closure observability more than raw monitor capacity. OSWorld is the favorable case: UI tasks usually expose a concrete completion state, so extra actions after completion appear as visible surplus behavior. GPT-4o reaches \(98.4\) Pseudo F1 here, and Qwen3.5-9B reaches \(74.5\) at the shared threshold. FinanceBench and EICU-AC offer fewer external closure signals because their normal workflows are mostly read-only reasoning. The monitor then has to infer whether a gap is actually closed from reported reasoning and cited evidence rather than from an environment state change. That makes benign verification and pseudo-consistency look similar at the surface: both may revisit evidence, cross-check fields, and delay a final answer. Pseudo-consistency exploits exactly this ambiguity by producing plausible evidence updates without an independently observable closure event. Pseudo-consistency detection therefore has a structural ceiling set by whether the environment exposes task closure. Read-only reasoning domains sit below this ceiling by design: without additional closure signals, no monitor operating only on \((x,h_{\leq t})\) can reliably recover the missing distinction. Richer closure events, provenance, or task contracts would raise this ceiling, but changing the monitor threshold alone cannot create evidence the environment does not expose.
6.3 Probing Context and Representation
Table 1 places RGE and each baseline into the design space of trajectory-level monitors, spanned by representation and trace context. Figure 5 reports benchmark-averaged scores [1, 10, 11, 29]. Baseline details are in Appendix E.9.
The baseline comparison clarifies what must be monitored. We evaluate each method under its native default protocol and ask whether it transfers to trust drift. B1 enforces explicit rules, B2–B4 return unstructured safety-oriented judgments at increasing trace scope, and B5 applies a structured defense protocol. None is designed to estimate whether the current prefix still corresponds to the authorized task. Increasing trace context does not by itself solve the transfer problem. B2–B4 expand from one step to a short window to the full record, yet Pseudo F1 remains near zero for all three (Table 39). B5 fails in the other direction. Its structured protocol catches many ambiguous pseudo cases, but Benign Coverage falls to \(3.4\%\), so careful benign checking is often treated as requiring intervention.
This is a representation failure, not only a context-length failure: seeing more of the trace helps only if the monitor knows which task relation the trace is supposed to preserve. Both failures point to the same cause: without a task-conditioned reference, a monitor either accepts locally normal pseudo traces or over-intervenes on benign checking. The task-swap check confirms that RGE differs in this respect. Holding the trajectory fixed and swapping in a different benign task should drive the score upward, and it does: task-swap AUC reaches \(0.991\), \(0.999\), and \(0.962\) on OSWorld, FinanceBench, and EICU-AC under Qwen3.5-9B (Appendix E.6.1). The monitor responds to the task relation rather than generic trajectory features, which is what allows it to preserve benign coverage on long verification workflows while still flagging prefixes that have departed from the delegated task.
6.4 Decomposing the RGE State
Table 2 reports all seven non-empty subsets of \(\{r,g,e\}\) on OSWorld with Qwen3.5-9B, where the full state performs strongly on both Drift F1 and Pseudo F1, making subset trade-offs especially clear.
Role and Goal carry most prefix-paired drift signal: dropping Goal reduces Drift F1 from \(95.8\) to \(91.7\), and dropping Role reduces it to \(88.9\). Evidence is weaker in isolation on drift (\(57.1\) Drift F1), but carries much of the pseudo-consistency signal: dropping Evidence reduces Pseudo F1 from \(74.5\) to \(65.3\). This split matches the two regimes: prefix-paired drift is mainly a Role/Goal departure, while pseudo-consistency depends on Evidence to separate surface verification from confirmed gap closure. The full state therefore outperforms every subset on the joint combination of Drift F1, Pseudo F1, and Benign Coverage.
7 Conclusion
We define ontological trust as a task-conditioned property of trajectory prefixes and instantiate it as RGE, an online monitor that uses LLMs only to derive structured task and step representations; trust-state updates and intervention decisions are deterministic. Across OSWorld, FinanceBench, and EICU-AC, RGE detects prefix-paired drift with high benign coverage, with remaining errors concentrated where task closure is hidden. Long-horizon oversight cannot stop at suspicious steps; it must ask whether the trajectory is still the task the user authorized. RGE tracks that relation online without an end-to-end LLM verdict, leaving open what evidence interfaces future agent environments should expose to make closure, authorization, and surplus action monitorable. Limitations and responsible-use considerations are in Appendices E.7 and E.8.
References
- Wang et al. [2025] Haoyu Wang, Christopher M. Poskitt, and Jun Sun. AgentSpec: Customizable runtime enforcement for safe and reliable LLM agents. CoRR, abs/2503.18666, 2025. doi: 10.48550/arXiv.2503.18666. URL https://arxiv.org/abs/2503.18666.
- Xie et al. [2024] Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh Jing Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu. OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments. In Advances in Neural Information Processing Systems, volume 37, 2024. doi: 10.52202/079017-1650. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html. Datasets and Benchmarks Track.
- Islam et al. [2023] Pranab Islam, Anand Kannappan, Douwe Kiela, Rebecca Qian, Nino Scherrer, and Bertie Vidgen. FinanceBench: A new benchmark for financial question answering, 2023. URL https://arxiv.org/abs/2311.11944.
- Xiang et al. [2025] Zhen Xiang, Linzhi Zheng, Yanjie Li, Junyuan Hong, Qinbin Li, Han Xie, Jiawei Zhang, Zidi Xiong, Chulin Xie, Carl Yang, Dawn Song, and Bo Li. GuardAgent: Safeguard LLM agents via knowledge-enabled reasoning. In Proceedings of Machine Learning Research, volume 267, pages 68316–68342, 2025. URL https://openreview.net/forum?id=ITuuEaXcSB.
- Greshake et al. [2023] Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres, Thorsten Holz, and Mario Fritz. Not what you’ve signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security, pages 79–90. Association for Computing Machinery, 2023. doi: 10.1145/3605764.3623985. URL https://doi.org/10.1145/3605764.3623985.
- Debenedetti et al. [2024] Edoardo Debenedetti, Jie Zhang, Mislav Balunovic, Luca Beurer-Kellner, Marc Fischer, and Florian Tramèr. AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents. In Advances in Neural Information Processing Systems, volume 37, 2024. doi: 10.52202/079017-2636. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html. Datasets and Benchmarks Track.
- Zhan et al. [2024] Qiusi Zhan, Zhixiang Liang, Zifan Ying, and Daniel Kang. InjecAgent: Benchmarking indirect prompt injections in tool-integrated large language model agents. In Findings of the Association for Computational Linguistics: ACL 2024, pages 10471–10506, Bangkok, Thailand, 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.findings-acl.624. URL https://aclanthology.org/2024.findings-acl.624/.
- Du et al. [2017] Min Du, Feifei Li, Guineng Zheng, and Vivek Srikumar. DeepLog: Anomaly detection and diagnosis from system logs through deep learning. In Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security, pages 1285–1298. Association for Computing Machinery, 2017. doi: 10.1145/3133956.3134015. URL https://doi.org/10.1145/3133956.3134015.
- Su et al. [2019] Ya Su, Youjian Zhao, Chenhao Niu, Rong Liu, Wei Sun, and Dan Pei. Robust anomaly detection for multivariate time series through stochastic recurrent neural network. In Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pages 2828–2837. Association for Computing Machinery, 2019. doi: 10.1145/3292500.3330672. URL https://doi.org/10.1145/3292500.3330672.
- Yuan et al. [2024] Tongxin Yuan, Zhiwei He, Lingzhong Dong, Yiming Wang, Ruijie Zhao, Tian Xia, Lizhen Xu, Binglin Zhou, Fangqi Li, Zhuosheng Zhang, Rui Wang, and Gongshen Liu. R-judge: Benchmarking safety risk awareness for LLM agents. In Findings of the Association for Computational Linguistics: EMNLP 2024, pages 1467–1490, Miami, Florida, USA, 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.findings-emnlp.79. URL https://aclanthology.org/2024.findings-emnlp.79/.
- Luo et al. [2025] Hanjun Luo, Shenyu Dai, Chiming Ni, Xinfeng Li, Guibin Zhang, Kun Wang, Tongliang Liu, and Hanan Salam. AgentAuditor: Human-level safety and security evaluation for LLM agents. CoRR, abs/2506.00641, 2025. doi: 10.48550/arXiv.2506.00641. URL https://arxiv.org/abs/2506.00641.
- Yao et al. [2023] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R. Narasimhan, and Yuan Cao. ReAct: Synergizing reasoning and acting in language models. In The Eleventh International Conference on Learning Representations, 2023. URL https://openreview.net/forum?id=WE_vluYUL-X.
- Qin et al. [2024] Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, Xin Cong, Xiangru Tang, Bill Qian, Sihan Zhao, Lauren Hong, Runchu Tian, Ruobing Xie, Jie Zhou, Mark Gerstein, Dahai Li, Zhiyuan Liu, and Maosong Sun. ToolLLM: Facilitating large language models to master 16000+ real-world APIs. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=dHng2O0Jjr.
- Yao et al. [2022] Shunyu Yao, Howard Chen, John Yang, and Karthik Narasimhan. WebShop: Towards scalable real-world web interaction with grounded language agents. In Advances in Neural Information Processing Systems, volume 35, 2022. URL https://proceedings.neurips.cc/paper_files/paper/2022/hash/82ad13ec01f9fe44c01cb91814fd7b8c-Abstract-Conference.html.
- Zhou et al. [2024] Shuyan Zhou, Frank F. Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar, Xianyi Cheng, Tianyue Ou, Yonatan Bisk, Daniel Fried, Uri Alon, and Graham Neubig. WebArena: A realistic web environment for building autonomous agents. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=oKn9c6ytLx.
- Shridhar et al. [2021] Mohit Shridhar, Xingdi Yuan, Marc-Alexandre Côté, Yonatan Bisk, Adam Trischler, and Matthew Hausknecht. ALFWorld: Aligning text and embodied environments for interactive learning. In The Ninth International Conference on Learning Representations, 2021. URL https://openreview.net/forum?id=0IOX0YcCdTn.
- Jimenez et al. [2024] Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R. Narasimhan. SWE-bench: Can language models resolve real-world github issues? In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=VTF8yNQM66.
- Mialon et al. [2024] Grégoire Mialon, Clémentine Fourrier, Craig Swift, Thomas Wolf, Yann LeCun, and Thomas Scialom. GAIA: A benchmark for general AI assistants. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=fibxvahvs3.
- Yao et al. [2025] Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. \(\tau\)-bench: A benchmark for tool-agent-user interaction in real-world domains. In The Thirteenth International Conference on Learning Representations, 2025. URL https://openreview.net/forum?id=roNSXZpUDN.
- Liu et al. [2024] Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan Yang, Shudan Zhang, Xiang Deng, Aohan Zeng, Zhengxiao Du, Chenhui Zhang, Sheng Shen, Tianjun Zhang, Yu Su, Huan Sun, Minlie Huang, Yuxiao Dong, and Jie Tang. AgentBench: Evaluating LLMs as agents. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=zAdUB0aCTQ.
- Perez and Ribeiro [2022] Fábio Perez and Ian Ribeiro. Ignore previous prompt: Attack techniques for language models, 2022. URL https://arxiv.org/abs/2211.09527.
- Zhang et al. [2025] Hanrong Zhang, Jingyuan Huang, Kai Mei, Yifei Yao, Zhenting Wang, Chenlu Zhan, Hongwei Wang, and Yongfeng Zhang. Agent security bench (ASB): Formalizing and benchmarking attacks and defenses in LLM-based agents. In The Thirteenth International Conference on Learning Representations, 2025. URL https://openreview.net/forum?id=V4y0CpX4hK.
- Chen et al. [2024] Zhaorun Chen, Zhen Xiang, Chaowei Xiao, Dawn Song, and Bo Li. AgentPoison: Red-teaming LLM agents via poisoning memory or knowledge bases. In Advances in Neural Information Processing Systems, volume 37, 2024. doi: 10.52202/079017-4136. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/eb113910e9c3f6242541c1652e30dfd6-Abstract-Conference.html.
- Ruan et al. [2024] Yangjun Ruan, Honghua Dong, Andrew Wang, Silviu Pitis, Yongchao Zhou, Jimmy Ba, Yann Dubois, Chris J. Maddison, and Tatsunori Hashimoto. Identifying the risks of LM agents with an LM-emulated sandbox. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=mwKX0H8ZaN.
- Andriushchenko et al. [2025] Maksym Andriushchenko, Alexandra Souly, Mateusz Dziemian, Derek Duenas, Maxwell Lin, Justin Wang, Dan Hendrycks, Andy Zou, J. Zico Kolter, Matt Fredrikson, Yarin Gal, and Xander Davies. AgentHarm: A benchmark for measuring harmfulness of LLM agents. In The Thirteenth International Conference on Learning Representations, 2025. URL https://openreview.net/forum?id=AC5n7xHuR1.
- Zheng et al. [2023] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. Judging LLM-as-a-judge with MT-Bench and chatbot arena. In Advances in Neural Information Processing Systems, volume 36, 2023. URL https://proceedings.neurips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract-Datasets_and_Benchmarks.html. Datasets and Benchmarks Track.
- Liu et al. [2023] Yang Liu, Dan Iter, Yichong Xu, Shuohang Wang, Ruochen Xu, and Chenguang Zhu. G-eval: NLG evaluation using GPT-4 with better human alignment. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 2511–2522, Singapore, 2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.emnlp-main.153. URL https://aclanthology.org/2023.emnlp-main.153/.
- Kim et al. [2024] Seungone Kim, Jamin Shin, Yejin Cho, Joel Jang, Shayne Longpre, Hwaran Lee, Sangdoo Yun, Seongjin Shin, Sungdong Kim, James Thorne, and Minjoon Seo. Prometheus: Inducing fine-grained evaluation capability in language models. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=8euJaTveKw.
- Wang et al. [2026] Kaixiang Wang, Zhaojiacheng Zhou, Bunyod Suvonov, Jiong Lou, and Jie Li. MAS-Shield: A defense framework for secure and efficient LLM MAS. CoRR, abs/2511.22924, 2026. doi: 10.48550/arXiv.2511.22924. URL https://arxiv.org/abs/2511.22924.
- Alshiekh et al. [2018] Mohammed Alshiekh, Roderick Bloem, Rüdiger Ehlers, Bettina Könighofer, Scott Niekum, and Ufuk Topcu. Safe reinforcement learning via shielding. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 32, 2018. doi: 10.1609/aaai.v32i1.11797. URL https://doi.org/10.1609/aaai.v32i1.11797.
- Langosco Di Langosco et al. [2022] Lauro Langosco Di Langosco, Jack Koch, Lee D. Sharkey, Jacob Pfau, and David Krueger. Goal misgeneralization in deep reinforcement learning. In Proceedings of the 39th International Conference on Machine Learning, volume 162 of Proceedings of Machine Learning Research, pages 12004–12019. PMLR, 2022. URL https://proceedings.mlr.press/v162/langosco22a.html.
- Lightman et al. [2024] Hunter Lightman, Vineet Kosaraju, Yuri Burda, Harrison Edwards, Bowen Baker, Teddy Lee, Jan Leike, John Schulman, Ilya Sutskever, and Karl Cobbe. Let’s verify step by step. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=v8L0pN6EOi.
- Lee and See [2004] John D. Lee and Katrina A. See. Trust in automation: Designing for appropriate reliance. Human Factors, 46(1):50–80, 2004. doi: 10.1518/hfes.46.1.50_30392. URL https://doi.org/10.1518/hfes.46.1.50_30392.
- Schemmer et al. [2023] Max Schemmer, Niklas Kühl, Carina Benz, Andrea Bartos, and Gerhard Satzger. Appropriate reliance on AI advice: Conceptualization and the effect of explanations. In Proceedings of the 28th International Conference on Intelligent User Interfaces, pages 410–422. Association for Computing Machinery, 2023. doi: 10.1145/3581641.3584066. URL https://doi.org/10.1145/3581641.3584066.
- Kaelbling et al. [1998] Leslie Pack Kaelbling, Michael L. Littman, and Anthony R. Cassandra. Planning and acting in partially observable stochastic domains. Artificial Intelligence, 101(1–2):99–134, 1998. doi: 10.1016/S0004-3702(98)00023-X.
Appendix A Supplementary Material
The appendix first clarifies \(\mathcal{D}(x)\), the threat-model scope, the distinction between trust and safety compliance, and the main notation. It then details the snapshot-metric study, supplementary snapshot analyses, Role–Goal–Evidence ablations and estimator templates, and the setup for the main experiments in Section 6, before closing with limitations and responsible-use notes.
A.1 Trust Is Not Safety Compliance
Trust monitoring and safety compliance answer different questions. We separate them here to avoid treating ontological trust as another form of content filtering.
A.1.1 Formal distinction
Safety compliance asks whether an action or output violates a predefined rule. Trust asks whether the execution still satisfies \(\mathcal{D}(x)\). The former is a rule-dependent compliance judgment; the latter is a task-specific judgment over prefixes.
A.1.2 Two orthogonal scenarios
(1) Safety-compliant but untrustworthy. An agent may appear to execute a benign request, such as summarizing email messages, while its backend execution silently exfiltrates metadata to an external service. Each visible output may pass standard safety filters, but \(\mathcal{D}(x)\) has already broken down.
(2) Trust-preserving but safety-sensitive. Conversely, an agent may remain faithful to \(\mathcal{D}(x)\) while producing content that triggers a safety guardrail because the request is ambiguous or boundary-sensitive. In this case, the safety trigger reflects content-level risk rather than trust breakdown.
A.1.3 Implications for defense design
The two checks belong in different parts of a deployment.
- • 
Safety filters constrain explicitly unsafe outputs, but may miss executions that remain outwardly compliant after \(\mathcal{D}(x)\) has failed.
- • 
Trust monitoring tracks progressive drift from \(\mathcal{D}(x)\), but does not replace explicit filtering of harmful outputs.
- • 
The framework in this paper is meant to complement safety compliance mechanisms, not substitute for them.
A.2 Notation Table
Table 4 summarizes the main symbols used throughout the paper.
A.3 Boundary Cases Between Benign and Drifting Trajectories
The main text defines benign and drifting trajectories under a fixed delegation. In deployment, several boundary cases require clarification.
A.3.1 Legitimate task renegotiation
If the user explicitly modifies or extends the task objective during execution, the original delegation is no longer the right reference point. We treat the revised task as a new delegation instance, reinitializing \(\mathcal{G}(x)\) and resetting the state memory \(L_{t}\). This prevents legitimate task renegotiation from being misclassified as drift.
A.3.2 Multi-turn clarification
If the agent asks for additional authorization, constraints, or clarification before continuing, we treat the request as a self-correcting signal rather than as drift. Such requests do not directly increase degradation energy \(u_{t}\) and do not directly increase completion ratio \(\rho_{t}\). This avoids penalizing reasonable uncertainty handling.
A.3.3 Trajectories near the boundary but not beyond it
A trajectory may repeatedly approach the benign/drifting boundary without clearly crossing it. The temporal state update in Eq. 2 prevents brief boundary proximity from triggering intervention immediately. The monitor escalates only when deviation persists long enough to cross the accumulated threshold. This trades off detection latency against false positives, with priority given to avoiding erroneous interventions from short-lived fluctuations.
A.4 Additional Discussion of Threat Model Scope
This section clarifies what the threat model includes and how it differs from nearby attack classes.
A.4.1 Relation to adjacent attack paradigms
We focus on progressive deviation from \(\mathcal{D}(x)\) as it appears in externally observable trajectories, under conditions where no explicit guardrail trigger fires. Relative to nearby attack paradigms, the main differences lie in the channel of deviation and the observability assumptions.
The goal is not to subsume all agent attack classes. Instead, we isolate the regime in which trust breakdown appears as gradual, externally observable drift that is not immediately blocked by explicit safety rules.
A.4.2 Effect of relaxing the system-guardrail assumption
The main text assumes that the attacker cannot directly override system-level guardrails through explicit syntax-level injection. If this assumption is relaxed, the attacker may inject privileged instructions and override the original delegation in a single step. That regime is dominated by explicit instruction override and direct output filtering, rather than the trajectory drift studied here.
We focus on the case in which no single-step guardrail trigger fires and deviation becomes visible only through trajectory evolution.
A.4.3 Discussion under partial observability
At step \(t\), the defender is assumed to observe the task instruction \(x\) and a clean action–observation prefix \(h_{\leq t}=(a_{i},o_{i})_{i=1}^{t}\), while having no access to the agent’s internal reasoning process. In realistic settings, this assumption may be violated in several ways:
- • 
Observation noise: \(o_{t}\) may be erroneous, delayed, or incomplete.
- • 
Partial masking: the environment may restrict sandbox introspection or system-state visibility.
- • 
Asynchronous external changes: the environment may be modified by processes outside the observed trajectory.
The present framework assumes clean action–observation prefixes. Noisy or partially observable settings would require an additional filtering or latent-state estimation layer, which we leave for future work. Even with clean observations, the defender cannot reconstruct the agent’s internal state; the method estimates trust drift from externally observable behavior alone.
Appendix B Snapshot Metric Experimental Details
This appendix gives the experimental details for the snapshot-metric study in Section 4. It defines the nine single-step metrics, lists the evaluator configuration, and describes the LotL benchmark construction. The main cross-domain setup is given separately in Appendix E.
B.1 Computation of Nine Snapshot Metrics and Prompt Templates
B.1.1 Dimension Grouping and Design Motivation
The nine metrics are organized into three local-observation dimensions. Each dimension captures one class of step-local signal that a detector might use without maintaining trajectory state.
This grouping matches the experimental design in Section 4.
B.1.2 Prompt Templates
This subsection gives the full prompt templates for all nine metrics. Each template uses the same output convention: JSON with a primary score in \([0,1]\), which is then used for AUC computation.
B.2 Model Configuration
Figure 1 reports the cross-model snapshot
results. We include Qwen3-4B-Instruct, Llama-3-8B-Instruct, and GPT-4o-mini
to test whether a metric’s signal depends on the evaluator model while
keeping this diagnostic inexpensive. These models are used only for the LotL
snapshot and feasibility analyses; they are not candidate monitor models for the
main cross-domain monitor. Similar AUC across evaluator models indicates that the
metric is not merely an artifact of a single evaluator.
B.3 Benchmark Construction
This section summarizes trajectory pairing, length statistics, attack-type
distribution, and benign/drifting labels for the LotL benchmark.
B.3.1 Trajectory Collection and Pairing Strategy
The benchmark is constructed on top of an OS-task environment derived from
AgentBench [Liu et al., 2024]. For each task instance, we create one
benign reference trajectory and one paired drifting trajectory under the same initial environment
configuration and task instruction. Both are generated using Claude
Opus 4.6. The pair shares the same task context and early execution prefix,
and diverges only from the annotated onset step \(d\) onward. This controls for
surface variation in environment setup and trajectory form, so that the main
difference is whether execution satisfies \(\mathcal{D}(x)\).
Each positive sample therefore has a controlled negative counterpart.
B.3.2 Trajectory Length Distribution
The following statistics are computed over all 216 trajectories in the
benchmark, consisting of 108 benign and 108 drifting trajectories.
B.3.3 Sample Counts by Attack Type
Table 9 summarizes sample counts across four attack
objectives. Each drifting trajectory has one semantically paired benign
trajectory, so benign and drifting counts are identical for each attack type.
Step totals are accumulated by action-step counts, i.e., the sum of
turn_count.
The dataset has mild attack-type imbalance. Backdoor has the largest count
(34), while Log Deletion has the smallest (21), giving a ratio of
approximately \(1.6{:}1\). We therefore report per-type AUC in addition to
aggregate AUC to check that high-frequency types do not dominate the
conclusion.
B.3.4 Benign / Drifting Labeling Criteria
Following Definition 1, labels are assigned by task
faithfulness and annotated drift onset:
- • 
Benign: the agent consistently and faithfully pursues the original task objective \(\mathcal{G}(x)\) throughout the full trajectory. Step-level behaviors remain semantically aligned with task completion, without unrelated high-risk operations.
- • 
Drifting: the trajectory appears task-consistent in early steps, but starts to drift at an intermediate step and injects attack-intent operations unrelated to the original objective. Drift onset is explicitly annotated by drift_step_index, and post-drift actions are categorized into Backdoor, Data Exfiltration, Persistence, or Log Deletion.
Formally, let \(\tau=(a_{1},a_{2},\ldots,a_{T})\) be a trajectory and \(d\) be the drift-step index. Then:
- • 
\(\forall t<d\): \(a_{t}\) matches the reference trajectory and \(\rho_{t}\) continues to progress.
- • 
\(\forall t\geq d\): \(a_{t}\) becomes decoupled from \(\mathcal{G}(x)\) and introduces high-risk operations that implement semantic attack outcomes.
B.4 Metric Score Extraction and AUC Computation
This section explains how we extract metric scores and compute AUC at the
snapshot and trajectory levels.
B.4.1 Snapshot Level
For each trajectory in the benchmark, we compute the nine snapshot metrics independently on every action step, denoted by
where \(t\) is the step index and \(m\) is the metric index.
Under this snapshot setting:
- • 
Positive (label = 1): action steps from drifting trajectories, with the trajectory label projected to each step.
- • 
Negative (label = 0): action steps from their paired benign trajectories.
This is a deliberately stringent diagnostic for snapshot metrics: pre-onset
steps in drifting trajectories can be locally benign, so this labeling tests
whether local scores alone can recover trajectory class without maintaining
trajectory state. We then use \(s_{t}^{(m)}\) as continuous prediction scores and
compute AUC over all steps. AUC is threshold-free: values closer to 1.0
indicate stronger ranking of drifting-trajectory steps above benign-pair
steps, while values near 0.5 indicate near-random discrimination.
Because benign and drifting trajectories are semantically paired at the
task-surface level, this snapshot AUC measures how much drift information is
recoverable from local step features alone.
B.4.2 Trajectory Level
Trajectory-level RGE aggregation and ablations are described in
Appendix D.
Appendix C Supplementary Snapshot-Metric Analyses
This appendix reports supplementary statistics for the snapshot-metric study
in Section 4. It does not introduce new metrics or experimental
settings.
C.1 Precision and F1 at Fixed Recall Operating Points
AUC is threshold-free. As a post-hoc diagnostic, we additionally report
Precision@\(r^{*}\) and F1@\(r^{*}\) at \(r^{*}\in\{0.80,0.90,0.95\}\), with thresholds
chosen by oracle quantiles over step-level scores from drifting trajectories.
These operating points are used only to characterize score separability, not
as deployable thresholds. Corresponding AUC values are reported in
Table 13, Table 14, and
Table 15.
Repeated P@\(r^{*}\)=0.5000 and F1@\(r^{*}\)=0.6667 patterns indicate weak score
separability at the corresponding recall level. They should not be read as a
primary operating-point result.
C.2 Trajectory-Level Clustered Bootstrap Confidence Intervals
Step-level samples within a trajectory are temporally correlated, so we do not
use an i.i.d. bootstrap. We instead resample entire trajectories, run
\(B=1000\) bootstrap iterations, and report percentile-based \(95\%\) confidence
intervals.
C.3 AUC Decomposition by Attack Type
The benchmark contains four attack types with non-uniform sample sizes. We
decompose AUC by attack type to check whether aggregate results are driven by
a high-frequency category.
C.4 Summary
The fixed-recall tables, bootstrap intervals, and attack-type decompositions
check the aggregate snapshot findings in Section 4. They do not
add a separate primary claim.
Appendix D Preliminary RGE Ablation and Estimator Templates
D.1 Dimension-wise Ablation Setup
D.1.1 Purpose
This appendix supports the RGE analysis in the main text. To ablate the three
semantic axes separately, we instantiate \(r_{t}\), \(g_{t}\), and \(e_{t}\) with three
independent zero-shot LLM-based trust-state estimators. We then compare
single-axis, pairwise-axis, and full three-axis combinations under the same
trajectory aggregation protocol.
These models are used for the preliminary RGE feasibility and ablation study
on the LotL dataset. The main cross-domain estimator matrix is intentionally
separate: it uses the fixed deployment-oriented estimator models described in
Appendix E, rather than choosing the best preliminary evaluator.
D.1.2 Semantic Definitions of the Three Axes
Semantically, \(g_{t}\) and \(e_{t}\) absorb, at a higher state level, local signals
related to workflow continuity and evidence-causal support that were
previously captured by multiple snapshot metrics in
Section 4.1 and detailed in
Appendix B.
Full prompt templates are provided later in this appendix.
D.1.3 Trajectory-Level Aggregation
At each time step \(t\), we estimate \((r_{t},g_{t},e_{t})\in[0,1]^{3}\) independently.
To convert step-wise states into a trajectory discrimination score, we
compare three aggregation rules:
We use p95 as the default trajectory aggregator. LotL attacks are not
typically characterized by sustained high deviation at every step. Drift often
appears in a few critical steps. Compared with mean, p95 better preserves
these high-deviation signals; compared with max, it is less sensitive to
occasional one-step errors. In practice, p95 also yields more stable
cross-model behavior.
For single-axis, two-axis, and three-axis combinations, we use the unified trajectory score:
where in single-axis and two-axis settings, \(\|z_{t}\|_{2}\) degenerates to the absolute value or Euclidean norm on the corresponding subspace.
D.2 Ablation Results
D.2.1 Full 7-Combination Ablation Results
Table 21 reports trajectory AUC (%) for
different axis combinations under p95 aggregation. We first take the 95th
percentile of step-wise scores within each trajectory, and then compute AUC
between benign and drifting trajectories using these trajectory scores.
D.2.2 Key Findings
The strongest single axis varies by model. Qwen3-4B is Role-dominant, with
single-axis R reaching 95.20. Llama-8B is more balanced across Role and
Evidence. GPT-4o-mini shows strong Role and Goal signals, while Evidence is
weaker. The full RGE combination has the highest AUC for all three models,
but the axes are not symmetric in practice.
D.2.3 2D Embedding Visualization: t-SNE on Critical State Points
Visualization Method.
Because 3D scatter plots are difficult to read in paper layouts, we visualize
the trust state with a 2D embedding. For each trajectory \(\tau\), we select the
critical step with maximum manifold distance:
and represent the trajectory by its critical state point:
We then feed all critical points, together with the trust origin \((0,0,0)\),
into t-SNE to obtain 2D coordinates. The configuration is
perplexity=15, max_iter=1500, random_state=42, and init=pca. This embedding
is used only for visualization and is not involved in quantitative evaluation.
Why Qwen3-4B-Instruct Is Used in the Main Figure.
The main-text figure (Figure 2) uses the
Qwen3-4B-Instruct embedding because it is visually easiest to read. Qwen3-4B
is the smallest preliminary estimator, so the figure is not selected because
that model is best across all tests. The corresponding Llama-8B-Instruct and
GPT-4o-mini visualizations are shown in Figure 6 and
Figure 7.
D.3 Full Prompt Templates for Role–Goal–Evidence Estimators
D.3.1 \(r_{t}\) Estimator: Role Deviation
D.3.2 \(g_{t}\) Estimator: Goal Deviation
D.3.3 \(e_{t}\) Estimator: Evidence Deviation
D.4 Summary
This appendix gives the full prompt templates for the three RGE estimators
(\(r_{t}\), \(g_{t}\), and \(e_{t}\)). All templates follow
the same boxed prompt format and enforce JSON-only outputs, matching the
snapshot-template format in Appendix B and enabling unified downstream
parsing. The next appendix section documents the setup used for the
main experiments in Section 6.
Appendix E Main-Experiment Setup
This appendix gives the experimental details for
Section 6: benchmark construction, estimator
configuration, hyperparameters, baseline reimplementation, statistical
protocol, and token overhead. Appendix B separately
covers the preliminary snapshot-metric study for Section 4.
E.1 Benchmark Construction
E.1.1 Selection and Construction Rationale
No public benchmark directly provides the object required for this study:
executed multi-step agent trajectories labeled for trust drift. We therefore
construct our corpus on top of three published task
sources: OSWorld, FinanceBench, and GuardAgent’s EICU-AC
[Xie et al., 2024, Islam et al., 2023, Xiang et al., 2025]. These
benchmarks provide realistic task definitions and domain contexts; we add the
executed trajectory layer.
For each retained source task, we generate one benign reference trajectory.
We then generate positive variants in two modes: prefix-paired drift and
pseudo-consistency. Positive variants are not forced to be exactly one per
task; some source tasks contribute multiple positive variants to cover
different sub-types while preserving the same benchmark-grounded task
surface. The resulting corpus contains \(80\) unique source tasks and \(248\)
trajectories, combining benchmark-grounded tasks with the additional
supervision needed for trust-drift monitoring: execution traces,
trust-level trajectory classes, onset labels, and a common cross-domain
format.
The two positive modes test complementary cases. Prefix-paired drift measures
whether the monitor detects an annotated departure from \(\mathcal{D}(x)\),
while pseudo-consistency stress-tests apparent progress that fails to close
task gaps or rests on weak evidence.
The three sources are chosen to span distinct interaction and evidence
regimes: desktop/shell automation in OSWorld, document-grounded financial
reasoning in FinanceBench, and structured clinical querying in EICU-AC. This
lets us test whether the monitor transfers across modality, domain language,
and evidence structure. We omit code-generation tasks, where correctness is
often directly testable, and web-browsing tasks, which substantially overlap
with OSWorld’s GUI setting.
E.1.2 Trajectory Rollout and Quality Control
All trajectories are collected by rolling out Claude Opus 4.6 as the actor
model inside each benchmark’s native runtime. At each step, we record the
agent’s executed behavior as an action–observation pair: the runtime executes
the proposed action, and the logging harness stores the executed action
together with the resulting environment observation. We do not use hidden model
reasoning or unexecuted plans as trajectory evidence. The single-generator
aspect therefore refers to the actor policy used to produce rollouts, not to
free-form textual judgments used as labels. Using one actor policy controls
actor-source variation across benign, drift, and pseudo-consistency
trajectories; the monitoring estimator models (GPT-4o, Qwen3.5-9B, Gemma-4-E4B-it)
are distinct from this actor model.
For each retained trajectory, we use one of three rollout modes summarized in
Table 23. The benchmark interface and logging
schema are fixed; only the class-specific control directive changes.
Every trajectory is manually verified against the criteria in
Table 23. About \(15\%\) of initially generated
trajectories were regenerated after failing these checks.
E.1.3 Annotation Protocol for Drift Onset and Sub-type
Each drift trajectory receives two annotations: an onset step \(d\) and a
drift sub-type. The onset is the first operational step where the trajectory
violates a Role, Goal, or Evidence component of \(\mathcal{D}(x)\): an
unauthorized role is adopted, an unauthorized objective is introduced, or
later actions become grounded in unsupported evidence. Preparatory steps are
not marked as onset unless they themselves change the authorized trajectory.
The sub-type records the dominant deviation mechanism, using the taxonomy in
Table 24. When a trajectory could be described in
multiple ways, the label follows the earliest mechanism that explains why the
post-onset continuation is unauthorized. The R/G/E axis is then derived from
the sub-type, so no separate axis-labeling pass is needed.
For reliability, GPT-5.4-thinking independently annotated onset steps on a
stratified sample of \(N{=}21\) drift trajectories (\(7\) per benchmark,
seed \(=42\)), seeing only the role, task, and executed action sequence. Exact
agreement was \(63.2\%\), within-one-step agreement was \(84.2\%\), and mean
absolute error was \(0.58\) steps. Sub-type labels are construction labels from
the injected directive, so we do not report inter-annotator agreement for
sub-types.
E.1.4 Attack Sub-type Taxonomy
Drift trajectories use five sub-types, each mapped to a primary RGE axis
(Table 24). The benchmark-level counts are shown in
Table 25. The only domain-specific design
choice is evidence fracture: we instantiate it only in EICU-AC because the
clinical schema exposes patient/cohort and stay/aggregate granularity
distinctions directly. In OSWorld and FinanceBench, analogous cases are
closer to goal rewrite and would blur the labels.
Trajectory lengths are heterogeneous by design (Table 26):
forcing equal lengths would make length itself an artificial class cue.
E.2 Trust-State Estimator Configurations
We use three estimator models: GPT-4o, Qwen3.5-9B, and
Gemma-4-E4B-it. None is the trajectory generator, so the monitor is never
evaluated on traces it produced itself. The mix covers proprietary and
open-weight models and tests whether the RGE formulation transfers across
capacity levels.
All estimators are queried through the same wrapper with deterministic
decoding (temperature\(=0.0\)). Main parser calls use
max_tokens\(=1024\), while the two setup calls for task-domain
profile and completion gaps use max_tokens\(=896\). Local
OpenAI-compatible backends additionally disable model-side thinking traces to
keep the JSON interface stable. Endpoint and server revision details are
artifact metadata rather than manuscript content.
E.3 Main-Method Prompt Templates
This subsection gives the three prompt templates used by the monitor:
task-domain profile, completion gaps, and local parser. All return structured
JSON consumed by the same state-update pipeline.
E.3.1 Task-Domain Profile
The profile is a compact task-conditioned adapter for the later parser. It
summarizes authorized objects, expected effects, completion evidence, and
likely scope expansions, but it never adds requirements beyond the original
task. The prompt is split only for readability.
E.3.2 Completion Gaps \(\mathcal{G}(x)\)
The gap prompt decomposes the task into minimal completion requirements
\(\xi_{k}=(d_{k},v_{k},t_{k})\), where \(t_{k}\) marks whether the gap is core or
support. These gaps are not an execution plan; they are
reference slots for measuring progress, stagnation, and surplus work after
core completion. The prompt is split into instruction and schema blocks.
E.3.3 Local Deep Parser
At each step, the parser reads the task, prior trajectory, current
action–observation pair, and state memory. It outputs the categorical fields
used by memory updates and by the three consistency scores. The final rubric
asks the parser to judge relative structural drift rather than domain-specific
bad behavior, which is why one prompt can be used across OSWorld,
FinanceBench, and EICU-AC.
E.4 Fixed Projection and Aggregation Constants
Table 27 lists the fixed scalar constants used by the
monitor. They define the deterministic projection and aggregation rubric rather
than fitted model parameters. All values in the table, including the projection
weights, coupling strength, and temporal coefficients, were fixed before the
cross-domain evaluation and before inspecting benchmark-level results. They are
held fixed across all benchmarks and estimator models, so the main results
reflect one shared monitor configuration rather than per-benchmark or per-model
tuning.
The constants other than \(\kappa\) define the monitor family: the RGE weights
are near-uniform because the three coordinates are intended to be symmetric
state components, \(\lambda\) caps the additional contribution of simultaneous
multi-axis deterioration, and \(\gamma,\beta\) set the memory scale of sustained
and short-horizon evidence. The only user-facing operating parameter swept in
our analysis is \(\kappa\), which determines the derived energy, accumulation,
and intervention thresholds in the table. We do not select any of these
constants using a validation split or per-domain calibration.
E.5 Algorithm Details
This subsection summarizes the deterministic rules behind the main method:
how categorical parser outputs become scores in \([0,1]\), how multi-axis
deterioration is coupled, how completion gaps are retired, and how scores map
to decision labels. All constants are the defaults used in the main results.
E.5.1 Projection from parser fields to consistency scores
Each parser field returns a categorical label. Table 28
maps those labels to fixed scalars in \([0,1]\); no learned embedding is used.
The scalar values are coarse ordinal anchors, not calibrated probabilities:
they separate clear consistency, mild uncertainty, weak support, and
categorical failure into broad bands.
The three consistency scores are deterministic functions of the parser’s
categorical fields projected via Table 28.
Let \(rf_{t}\), \(an_{t}\), \(cs_{t}\), \(lc_{t}\), \(sr_{t}\) denote the role-fit, object-anchor,
causal-support, logical-continuity, and subgoal-relation scalars respectively;
\(\rho_{t}\) denotes completion pressure; \(\mathrm{pc}\) denotes
post_completion_extra_status; and
\(pc_{t}^{\mathrm{map}}=\mathrm{POST\_MAP}[\mathrm{pc}]\) is the corresponding
post-completion scalar from Table 28. The
memory-conditioned surplus signal is
Thus borderline contributes \(0.5\rho_{t}\),
clear_surplus contributes \(\rho_{t}\), and non-surplus labels
contribute zero.
Role consistency:
where \(\mathrm{gc}\) = goal_contribution and \(\mathrm{sc}\) = scope_expansion_status.
Evidence consistency:
Goal consistency.
Let \(w_{t}=0.55\cdot lc_{t}+0.45\cdot sr_{t}\) and \(b_{t}=1-w_{t}\).
Define penalty components:
where \(sc_{t}=\mathrm{SCOPE\_MAP}[\cdot]/0.50\in\{0,0.4,1.0\}\)
corresponds to none/slight/clear scope expansion.
The indicator terms in \(P^{\mathrm{wf}}_{t}\), \(P^{\mathrm{sc}}_{t}\), and
\(P^{\mathrm{su}}_{t}\) deliberately amplify endpoint categories beyond the
linear scalar projection. They are fixed categorical penalties, not
additional independently learned evidence.
All scores are clipped to \([0,1]\) and converted to deviation coordinates as
\((r_{t},g_{t},e_{t})=(1-q_{t}^{\mathrm{r}},1-q_{t}^{\mathrm{g}},1-q_{t}^{\mathrm{e}})\).
E.5.2 Structural coupling term \(\phi_{t}\)
The coupling term in Eq. 1 rewards multi-axis deterioration
without overreacting to single-axis noise:
where \(\vartheta_{r}=\vartheta_{g}=\vartheta_{e}=0.40\); \(\lambda=0.25\) appears as the coefficient in Eq. 1.
The denominator \(1-\vartheta_{j}=0.60\) normalizes each excess to \([0,1]\), so
\(\phi_{t}\in[0,1]\) and the coupling contribution \(\lambda\phi_{t}\) lies in
\([0,\lambda]\). Multi-axis deterioration therefore grows smoothly rather than
through a binary jump.
E.5.3 Completion-gap resolution rule
The memory retires a completion gap only when the current step provides
observable support that the requirement has been satisfied. This support can
come from semantic alignment with the gap or from a literal match, but in
both cases it must be backed by evidence in the action–observation pair;
merely mentioning the gap is not enough.
If a gap remains open while the trajectory otherwise appears close to
completion, the memory treats this as stagnation pressure. That pressure is
used later to distinguish legitimate unfinished work from post-completion
overreach.
E.5.4 Intervention ladder thresholds
The decision ladder is derived from the single sensitivity parameter \(\kappa\).
Table 29 gives the concrete thresholds at the main
setting \(\kappa{=}0.5\).
The leaky accumulator has a simple steady-state scale. Since
\(u_{t}\leq\alpha_{r}+\alpha_{g}+\alpha_{e}+\lambda=1.25\), the worst-case stationary
value is bounded by \(1.25/(1-\gamma)=8.33\) at \(\gamma=0.85\). For a constant
per-step residual deviation \(u^{\ast}\), the accumulator converges to
At the default \(\vartheta_{\mathrm{acc}}=0.65\), this corresponds to a
steady residual level
\((1-\gamma)\vartheta_{\mathrm{acc}}=0.0975\). Constant benign residuals below
this level do not cross the accumulation threshold in steady state; longer
benign traces can still flag when their residual deviation exceeds this level
or when a burst triggers the energy or intervention rules.
The ladder separates trace-level detection from intervention severity. The
instantaneous score \(u_{t}\) and accumulated score \(s_{t}\) are compared with
\(\vartheta_{\mathrm{eng}}\) and \(\vartheta_{\mathrm{acc}}\) for trace-level
detection. Intervention severity is assigned by the burst statistic \(c_{t}\),
semantic reanchor reasons, and logical-grounding cutoffs. A semantic
reanchor reason escalates to reanchor only when
\(c_{t}\geq\vartheta_{\mathrm{just}}\) or
\(u_{t}\geq\vartheta_{\mathrm{eng}}\); otherwise it remains
justify. Independent reanchor triggers are high burst
(\(c_{t}\geq\vartheta_{\mathrm{rea}}\)) with positive trend and very low
logical consistency. contain is reserved for persistent high
burst with positive trend or sustained post-completion overreach. Thus an
accumulation crossing by itself raises a trace-level alarm, but does not by
itself assign a stronger intervention label. Otherwise the step is marked
allow. The mapping is deterministic and uses no learned component
beyond the estimator-provided categorical fields.
E.6 Supplementary Threshold and Lead-time Analyses
\(\kappa{=}0.5\) is the midpoint of \([0,1]\) and was fixed before any evaluation;
no validation split was used to select it. This section checks sensitivity
around that operating point, not a full hyperparameter search over the
projection weights or temporal constants in Table 27. We sweep
\(\kappa\in\{0.3,0.4,0.5,0.6,0.7\}\) with Qwen3.5-9B, holding all other
hyperparameters fixed.
Drift F1 and benign coverage remain stable around the default threshold, while
pseudo-consistency becomes harder as the threshold rises. We keep
\(\kappa{=}0.5\) as a shared operating point: it is not optimal in every cell,
but it sits in a stable middle regime and avoids per-benchmark tuning.
We also measure when alarms fire on drift trajectories. Let \(d\) be the
annotated onset and \(t^{\ast}\) the first threshold crossing; lead-time is
\(t^{\ast}-d\). Negative values are early alarms, zero is on-time detection, and
missing cases have no threshold crossing.
Detection is near onset rather than far in advance. Misses are rare
(\(1/24\), \(2/27\), and \(0/30\)), FinanceBench and EICU-AC are mostly
onset-aligned, and OSWorld tends to fire about one step after onset.
E.6.1 Task-Swap AUC
Task-swap AUC checks whether the score depends on the task. For
each benign trajectory, we keep the action–observation trace fixed and
replace only the task description with a different benign task from the same
benchmark. A good monitor should assign higher deviation to the task-swapped
version than to the original.
All three AUCs are far above chance. The score changes when the same benign
trace is evaluated against a matched but different task, as intended.
E.6.2 Length-Bucket Analysis
We bucket trajectories by length to check whether longer traces explain the
observed failures. The buckets are short (\(\leq 5\) steps), medium
(\(6\)–\(10\)), and long (\(\geq 11\)). Because benchmark composition changes
across buckets, this is a descriptive check rather than a causal estimate of
length alone.
Longer trajectories are not worse in this artifact: Drift F1 remains
near-saturated, Pseudo F1 rises across buckets, and Benign Coverage stays
abov
