---
title: "Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories"
type: "raw-source"
url: "https://arxiv.org/html/2606.02060"
author: "Jiaming Wang Email liujiaheng edu cn"
publication: "arXiv"
published: "2026-05-24"
archived: "2026-12-02T04:01:46Z"
created: "2026-12-02T04:01:46Z"
date: "2026-12-02"
---

> [!quote] Original source
> **Author(s):** Jiaming Wang Email liujiaheng edu cn  
> **Title:** Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories  
> **Published in:** arXiv  
> **Date:** 2026-05-24  
> **Original:** <https://arxiv.org/html/2606.02060>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Source note]]
Themes: [[Retrieval and agentic data science]], [[Loop engineering]]
Why it was archived: How does a first-mistake verifier behave when the first mistake is subtle or spread across steps instead of one decisive error?

## Archived text

Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories

1 Introduction

A deep-research trajectory is better viewed as a recorded decision process than as a single input-output computation (Deshpande et al., 2025; Yao et al., 2023). It gradually forms claims about entities, constraints, sources, intermediate candidates, and final conclusions, and later spans often reuse earlier claims as if they were established facts. Its log records not only external actions, but also the evolution of commitments: which claims are introduced, what evidence supports them, and where they are later reused (Qin et al., 2024; Kim et al., 2025).

The difficulty is that the harmful step is often not the visibly wrong final answer, but an earlier commitment that later spans inherit without revalidation (Lightman et al., 2024; Zhang et al., 2025). Evaluation based on final answers can tell us whether an agent succeeded, but not which part of the trajectory made the result unreliable (Chen et al., 2026; Schlichtkrull et al., 2023). Raw logs contain the needed evidence, but they are long, heterogeneous, and framework-specific. Directly asking an LLM to find errors in the full trajectory is also unstable: it may mistake benign exploration for an error, over-focus on the final answer, or miss an early unsupported commitment that later shapes the solution. The key diagnostic question is therefore not only which span appears wrong, but which unsupported claim first became consequential and which later spans rely on it.

To study this problem, we represent agent trajectories as ordered semantic spans. Semantic spans provide an analysis unit that is coarser than raw events but still precise enough to localize the first harmful commitment. We collect 2,790 real agent trajectories from two agent frameworks, three backbone models, and three challenging deep-research benchmarks, convert them into semantic spans, and annotate harmful errors through dual human annotation and review (Dligach and Palmer, 2011; Artstein and Poesio, 2008). Based on these annotations, we construct TELBench, a benchmark for span-level trajectory error localization (Tyen et al., 2024). Given only the question and ordered raw span texts, a model must identify error and non-error spans such as benign exploration or noise.

We further propose DRIFT, a claim-centric multi-agent auditing framework for trajectory error localization. Rather than scoring spans independently, DRIFT audits the claims that an agent forms and uses throughout the trajectory (Thorne et al., 2018). A Claim Keeper reads the full trajectory and maintains a claim ledger, recording when each claim is introduced, when it becomes consequential, and which later spans depend on it. A Support Seeker checks whether key claims are directly supported, weakly supported, missing support, or contradicted by trajectory evidence. Specialist Auditors then perform skill-routed checks for entity, constraint, evidence, retrieval, compute, and process claims (Schlichtkrull et al., 2023). Finally, a Dependency Tracer backtraces unsupported or conflicting claims to distinguish errors and non-errors.

Our contributions are threefold:

- • 

A large-scale trajectory corpus. We collect and annotate 2,790 real deep-research agent trajectories across multiple frameworks, models, and benchmarks, providing span-level analysis.

- • 

A process-level localization benchmark. We introduce TELBench, a benchmark that evaluates whether models can localize harmful error spans from ordered trajectory evidence.

- • 

A claim-centric auditing framework. We propose DRIFT, an auditing agent that reasons over claim support and dependency structure, outperforming direct full-context LLM prompting on trajectory error localization.

2 Related Work

Deep-research systems and outcome-level evaluation.

Recent agent benchmarks, such as GAIA, BrowseComp, WebArena, and OSWorld, have shifted focus from static QA to long-horizon tasks including web navigation and tool use (Mialon et al., 2023; Wei et al., 2025; Zhou et al., 2024; Xie et al., 2024). Furthermore, newer benchmarks like DeepResearch Bench, DeepResearchGym, LiveResearchBench, and DRBench emphasize rubric-based assessment of citation-grounded reports (Du et al., 2025; Coelho et al., 2025; Wang et al., 2026; Abaskohi et al., 2026). Despite improving realism, these evaluations remain primarily outcome-centered: they assess final task completion but fail to localize where a research trajectory first becomes unreliable. In contrast, TELBench evaluates the process itself by segmenting trajectories into semantic spans, requiring models to pinpoint harmful errors within ordered evidence.

Process-level evaluation and trajectory diagnosis.

Moving beyond outcome-level metrics, recent works evaluate intermediate reasoning and agent traces. Frameworks such as ProcessBench, PRMBench, Delta-Bench, VisualProcessBench, AgentProcessBench, and TRACE focus on step-level or tool-use errors (Zheng et al., 2025; Song et al., 2025; He et al., 2025; Wang et al., 2025; Fan et al., 2026; Kim et al., 2025), while MAST, TRAIL, AgentRx, and CodeTracer address failure localization and trace debugging (Cemri et al., 2025; Deshpande et al., 2025; Barke et al., 2026; Li et al., 2026). While valuable (Table 1), prior signals are mostly built for shorter or more structured settings such as math reasoning, VLM reasoning (Wei et al., 2026), coding traces, and API workflows. Deep-research trajectories are longer and noisier, mixing useful exploration, weak evidence, failed searches, and harmful mistakes. TELBench focuses on this setting by evaluating whether models can localize harmful error spans from ordered semantic spans, rather than only judging final answers or overall trajectory quality.

3 Dataset

3.1 Full Dataset Pipeline

Trajectory collection.

Figure 1 summarizes the full data curation pipeline from trajectory collection to span segmentation and expert-verified error annotation. We collect trajectories from three public deep-research benchmarks: GAIA-val Mialon et al. (2023), XBench Chen et al. (2025), and BrowseComp-test Wei et al. (2025). To avoid BrowseComp dominating the corpus, we downsample it to 200 tasks, resulting in 465 tasks. For each task, we run three frontier base models, GPT-5 (OpenAI, 2025b), Gemini-2.5-Pro (Google DeepMind, 2025), and Claude-Sonnet-4.5 (Anthropic, 2025), under two representative agent frameworks, MiroFlow Team (2025) and OAgent Zhu et al. (2025). This produces 2,790 long-form agent trajectories.

Span segmentation.

Raw trajectories are too long and framework-specific for direct trajectory comparison. They contain low-level artifacts such as tool retries, usage records, message wrappers, and framework-specific scheduling. We therefore convert each trajectory into semantic spans, where each span corresponds to a contiguous segment of execution around a locally coherent objective, such as planning, retrieval, verification, comparison, or finalization. We first normalize framework-specific logs into unified execution-unit sequences. For event-ordered logs, we preserve the original order after folding tool calls with their results; for nested multi-agent traces, we reconstruct semantic execution order by expanding subagent actions and treating manager-level messages mainly as contextual summaries. We then segment the unit sequence using changes in search target, candidate set, time scope, verification criterion, or reasoning objective as boundary signals. Query rewrites, retries, and adjacent evidence collection under the same local goal are kept within the same span. Automatically flagged abnormal cases and stratified samples across framework, model, benchmark, outcome, and length are further audited with LLM assistance, with final boundary overrides made only after human inspection.

Error span annotation.

We annotate each trajectory at the semantic-span level. Each span receives a binary label, error or non-error. An error span introduces, relies on, amplifies, or finalizes a mistaken, unsupported, contradicted, or prematurely committed judgment that affects the answer path. Normal exploration, failed searches, tentative hypotheses, recovered mistakes, and tool noise are not labeled as errors by themselves. To improve coverage and reliability, we use an LLM-assisted expert annotation pipeline. For each trajectory, two independent LLM annotators from different frontier model families first propose high-recall candidate error spans with rationales and evidence references. These proposals are then validated by two expert annotators sampled from a pool of seven annotators experienced with agent systems, browsing behavior, and tool-use failures. Experts inspect the full trajectory, verify each proposed error against trajectory evidence, revise or add labels when necessary, and adjudicate disagreement, low-confidence, and boundary cases. Overall, seven expert annotators each spent over 300 hours on trajectory reading, evidence checking, label revision, and adjudication.

Mechanism labels.

After binary error span labels are finalized, we add mechanism labels for analysis. Every span receives one operation-stage label, describing what the agent is doing in the process, using an eight-stage schema: planning, retrieval, source verification, extraction, computation, decision-making, recovery, and finalization. Every error span additionally receives exactly one primary-fault label, describing why the span is erroneous; non-error spans receive no fault label. The error-fault taxonomy is induced from the annotated data: three frontier LLMs generate free-form rationales for error spans, cleaned rationale keys are clustered through a hierarchical map-reduce induction process, and the resulting candidates are manually normalized into 18 primary faults grouped into six fault families. The final taxonomy is then mapped back to all error spans. Detailed construction procedures are provided in Appendix C.2. These mechanism labels are used only for analysis; evaluation inputs contain only the question and ordered span text, not stage labels, fault labels, judge results, or gold annotations.

3.2 TELBench

Design goal.

The goal of TELBench is not to collect trajectories with incorrect final answers, but to build a diagnostic test set for span-level error localization. We therefore require each instance to satisfy three criteria: the error must be verifiable from trajectory-internal evidence, the span boundary must be stable enough for evaluation, and the trajectory must contain sufficient benign behavior as distractors, such as normal search, tentative hypotheses, failed exploration, or tool noise.

Candidate filtering.

Starting from the annotated 2,790-trajectory corpus, we identify 1,890 trajectories with at least one span-level error, accounting for 67.7% of the corpus. These trajectories form the initial candidate pool. We do not directly use all error-bearing trajectories because real agent logs may contain missing records, incomplete tool outputs, degenerate short runs, unverifiable error sources, or overrepresented error patterns. We therefore filter and review the pool to retain instances with clear error boundaries, trajectory-internal evidence, stable semantic-span segmentation, and enough non-error spans to make localization non-trivial. This yields 1,000 verified instances, each labeled at the semantic-span level as error or non-error.

Difficulty split.

To evaluate both direct and subtle localization cases, we divide Verified-1K into 600 easy and 400 hard instances. Easy instances typically contain more direct error evidence, shorter trajectories, or fewer distracting spans. Hard instances involve longer trajectories, sparser or more implicit errors, more benign exploration as distractors, and challenging patterns such as evidence overclaim, constraint miss, and candidate confusion. The final test set contains an average of 11.95 semantic spans per trajectory.

3.3 Mechanism Analysis

Process errors are not reducible to final outcomes.

Before analyzing specific mechanisms, we first check whether process errors are equivalent to final-answer failure. As shown in Appendix C.1, most failed trajectories contain at least one annotated error span, while 36.9% of successful trajectories also contain process errors. This shows that span-level errors are closely related to final failure, but are not equivalent to final-answer correctness. Using the verified error-span labels and mechanism labels above, we therefore analyze trajectory failures along two axes: where an error occurs in the agent workflow and what mechanism causes it.

Error mechanisms are stage-structured.

Figure 2(a) shows the induced fault taxonomy, with 18 primary faults grouped into six families. Figure 2(b) shows the operation-stage composition of trajectories across frameworks and model families. Figure 2(c) aligns error spans with workflow stages, revealing that fault types are highly stage-dependent: candidate-scope errors concentrate in retrieval, evidence failures cluster around verification and finalization, and constraint-related errors appear more often around decision-making. The word cloud in Figure 2(d) further summarizes the free-text rationales, showing recurring mechanisms such as evidence gaps, unsupported claims, search failures, and constraint misuse. Raw error counts are also affected by how often each stage appears. Appendix C.1 normalizes errors by stage frequency and shows that retrieval is frequent but relatively low-risk, whereas decision-making and finalization have much higher normalized error rates.

Failure mechanisms vary across settings.

Figure 2(e) shows that fault frequency alone does not explain trajectory failure. Although evidence gaps are the most frequent error type, trajectories containing them are less likely to fail than trajectories containing several rarer faults. In contrast, missed checks, candidate-scope errors, anchoring, and constraint-semantic errors appear less often but are associated with a higher probability of trajectory failure. Figure 2(f) further shows that first-error mechanisms are not uniform across settings. Across benchmarks, evidence and constraint errors dominate, but GAIA shifts noticeably toward processing errors, suggesting more failures after information has already been collected. Across frameworks, OAgent has a stronger evidence-error fingerprint than MiroFlow, while MiroFlow shows relatively more constraint and search-related first errors. Across model families, GPT is most evidence-heavy, Gemini is most constraint-heavy, and Claude is more balanced across the two. Figure 2(g) adds the temporal view: failed trajectories place substantially more first errors in the earliest and latest position bins, while successful trajectories contain far fewer committed error starts. Figure 2(h) summarizes the Verified-1K subset used for TELBench, while the other analyses are conducted on the full 2,790-trajectory annotated corpus. Qualitative examples are provided in Appendix F.

4 DRIFT: Claim-Centric Trajectory Auditing

Motivation and formulation.

After trajectory collection, span segmentation, and error span annotation, we introduce DRIFT to localize erroneous spans in a completed trajectory. Given a task question \(q\) and an ordered span sequence \(T=(s_{1},\ldots,s_{n})\), DRIFT predicts a set of error spans \(\hat{E}\subseteq T\):

The external input contains only the question and raw span text; it does not use judge results, gold labels, manual notes, span types, or generated summaries. The key design choice is to audit claims rather than classify spans independently. In deep-research trajectories, many spans are exploratory: an agent searches, tests candidates, follows weak leads, and may later abandon them. Such spans are not harmful by themselves. A span becomes harmful when the agent commits to an unsupported, conflicting, or prematurely finalized claim and later reasoning treats that claim as established. Thus, DRIFT localizes errors through the claim-centric workflow in Figure 3: when a claim is introduced, whether it is supported, and where it becomes consequential for the answer path.

A: Claim Keeper.

DRIFT first performs a global pass over the full ordered trajectory to construct a claim ledger. A claim is a decision-relevant belief or commitment made by the agent, such as selecting an entity, accepting a constraint, interpreting evidence, relying on retrieval coverage, completing a computation, or deciding that no answer can be produced. For each claim, the ledger records where it is introduced, where it first becomes consequential, which later spans reuse it, its claim type, and its commitment status. We write the ledger as

Here, \(a_{k}\) is the textual claim, \(i_{k}\) is the span where it is introduced, \(b_{k}\) is the first span where it becomes consequential, \(U_{k}\) is the set of later spans that use it, \(\tau_{k}\) denotes the claim type, and \(\sigma_{k}\) denotes its status, such as exploratory, tentative, consequential, or finalized. This ledger separates ordinary exploration from committed reasoning: a candidate name in a query is only exploratory, whereas using that candidate as a settled premise is consequential.

B: Support Seeker.

Given the claim ledger, the Support Seeker checks whether each consequential claim is supported by evidence shown in the trajectory. It assigns one of four support statuses: direct, weak, missing, or conflicting. direct means that the trajectory directly establishes the decisive link needed by the claim; weak means that related evidence exists but the decisive link is partial, implicit, snippet-based, or unchecked; missing means that no shown support establishes the claim; and conflicting means that shown evidence contradicts the claim. The Support Seeker also records the spans that provide or fail to provide support. Importantly, this stage does not output final error spans. Its role is to expose support risks for claims that may later become harmful commits.

C: Dependency Tracer.

The final Dependency Tracer takes the claim ledger and support records, then determines which risky claims correspond to harmful error spans. A weak or missing support record is not sufficient by itself: the tracer must identify whether the claim is used as a commitment, propagated into later reasoning, computed from, used to give up, or finalized in the answer. DRIFT marks as error the spans that commit to, reuse, amplify, or finalize unsupported or conflicting consequential claims, and marks the remaining spans as non-error.

The final prediction is a set of error spans:

where \(h(s_{j})=1\) indicates that span \(s_{j}\) commits to, reuses, amplifies, or finalizes a harmful claim.

5 Experiment

5.1 Experiment Settings

We evaluate TELBench across five contemporary model families: Qwen-series, GPT-5.4 (OpenAI, 2026), DeepSeek-V3.2 (DeepSeek-AI, 2025), Claude-Sonnet-4.5, and Gemini-2.5-Pro. We also compare four diagnostic frameworks: Bare LLM, Claude Code, Codex, and DRIFT. Bare LLM performs simple trajectory inspection, Codex (OpenAI, 2025a) and Claude Code (Anthropic, 2026) are adapted as general agentic auditing baselines, and DRIFT is our claim-centric trajectory auditing framework. All frameworks receive the same input, consisting of the question and ordered semantic spans, and are required to output the indices of error spans. Each setting is repeated three times.

TELBench uses verified-1K set, divided into 600 easy and 400 hard examples according to trajectory complexity and error subtlety. We report results on the full set and both difficulty splits. Evaluation metrics include first-error accuracy, macro precision, recall, F1. Error spans are treated as span-level metrics, while first-error accuracy measures detection of the earliest predicted error.

5.2 Main Results

DRIFT outperforms generic auditing frameworks.

Table 2 and Figure 4 shows that DRIFT achieves the best overall F1 across all backbone models, outperforming both bare full trajectory prompting and general agentic auditing frameworks such as Codex and Claude Code. The comparison indicates that simply wrapping an LLM in a more complex agentic workflow is not sufficient for reliable trajectory diagnosis: Codex and Claude Code bring inconsistent gains and can even degrade performance for some backbones. In contrast, DRIFT improves both precision and recall across easy and hard splits, suggesting that its gains do not come from over-predicting suspicious spans. Instead, the claim ledger helps track consequential commitments, support seeking checks whether those commitments are grounded in trajectory evidence, and dependency tracing filters out normal exploration, tentative hypotheses, and harmless noise. This claim-centric bias makes DRIFT more effective at separating harmful error spans from surrounding non-error behavior.

First-error localization remains difficult.

Although DRIFT substantially improves span-level F1, first-error accuracy remains much lower, especially on the hard split. This gap shows that identifying some erroneous regions and identifying where the error first appears are distinct diagnostic abilities. Current auditors can often detect that a trajectory has become unreliable, but still struggle to pinpoint the earliest annotated error span among long sequences of search, verification, and intermediate reasoning. TELBench therefore evaluates not only aggregate error span localization, but also the stricter temporal localization ability required to diagnose where first goes wrong.

Scaling alone is insufficient.

Figure 5(a) further shows that increasing model scale does not monotonically improve trajectory diagnosis. Across Qwen variants, larger models do not consistently achieve better macro F1 or first-error accuracy, and the hard split remains challenging for all scales. This suggests that the bottleneck is not only backbone capacity, but also the absence of a diagnostic structure tailored to long, noisy agent trajectories.

6 Further Analysis

Sensitivity to Span Complexity.

Figure 5(b), as span complexity increases, both Bare and DRIFT degrade, showing that longer trajectories make error span localization harder. DRIFT consistently outperforms Bare across all span buckets, suggesting that structured trajectory auditing better preserves localization ability under longer semantic contexts. The gap is especially visible in high-span trajectories, where single-pass reading is more likely to miss early or distributed errors.

Ablation of modules.

Figure 5(c) compares four variants: bare prediction with the full trajectory, A (Claim Keeper), A+B (support checking), and the full DRIFT pipeline with dependency tracing. Performance improves steadily as modules are added. The largest gain comes from claim-level auditing, while support checking and dependency tracing further improve evidence grounding and span localization. This shows that DRIFT’s gains arise from the complementary effects of claim tracking, support auditing, and dependency-based diagnosis.

Efficiency Analysis.

Overall, in Figure 5(d), DRIFT achieves a favorable efficiency-performance trade-off and mostly lies on the Pareto frontier, indicating that it improves F1 without requiring disproportionate token overhead. The only notable exception is Gemini, whose DRIFT run incurs substantially higher cost because more than half of its tokens are spent on thinking, leading to a much larger average token budget despite competitive performance.

Error-type coverage: Can DRIFT detect all kinds of error?

Figure 6 reports span-level recall on the 12 most frequent error types. Bare models show uneven coverage: they recover some explicit errors, but struggle with failures that require verifying whether a claim is sufficiently supported, such as source verification, constraint semantics, unsupported commitments, and omitted constraint checks. DRIFT improves recall consistently across nearly all categories, with the largest gains on evidence- and constraint-related errors. This aligns with its claim-centric design: the claim ledger tracks consequential commitments, support seeking checks their evidential basis, and dependency tracing marks the spans where unsupported claims affect the answer path. The result suggests that DRIFT improves not only overall localization performance, but also robustness across diverse high-frequency failure modes.

7 Conclusion

We study deep-research agent reliability beyond final answer correctness by formulating span-level error localization over semantic trajectories. We introduce TELBench, a benchmark built from real agent runs that tests whether models can distinguish harmful error spans from benign trajectory behavior. This setting captures the central difficulty of deep research: errors often emerge when weakly supported claims are repeatedly reused as evidence. We further propose DRIFT, a claim-centric auditing framework that checks whether agent claims are supported by trajectory evidence and marks spans where unsupported or conflicting claims affect the answer path. Experiments show that DRIFT outperforms bare prompting and generic agentic auditors, while scaling alone is insufficient and first-error localization remains challenging. Our results highlight the need to evaluate deep-research agents through process level reliability, rather than final outcomes alone.

References

- DRBench: a realistic benchmark for enterprise deep research. External Links: 2510.00172, Link Cited by: §2.
- Claude Sonnet 4.5. Note: Large language modelAccessed: 2026-05-24 External Links: Link Cited by: §3.1.
- Claude Code. Note: Agentic coding assistantAccessed: 2026-05-24 External Links: Link Cited by: §5.1.
- Survey article: inter-coder agreement for computational linguistics. Computational Linguistics 34 (4), pp. 555–596. External Links: Link, Document Cited by: §1.
- AgentRx: diagnosing ai agent failures from execution trajectories. External Links: 2602.02475, Link Cited by: §2.
- Why do multi-agent llm systems fail?. External Links: 2503.13657, Link Cited by: §2.
- Xbench: tracking agents productivity scaling with profession-aligned real-world evaluations. arXiv preprint arXiv:2506.13651. Cited by: §3.1.
- Seeing the whole elephant: a benchmark for failure attribution in llm-based multi-agent systems. External Links: 2604.22708, Link Cited by: §1.
- DeepResearchGym: a free, transparent, and reproducible evaluation sandbox for deep research. External Links: 2505.19253, Link Cited by: §2.
- DeepSeek-v3.2: pushing the frontier of open large language models. External Links: 2512.02556, Link Cited by: §5.1.
- TRAIL: trace reasoning and agentic issue localization. External Links: 2505.08638, Link Cited by: §1, §2.
- Reducing the need for double annotation. In Proceedings of the 5th Linguistic Annotation Workshop, N. Ide, A. Meyers, S. Pradhan, and K. Tomanek (Eds.), Portland, Oregon, USA, pp. 65–73. External Links: Link Cited by: §1.
- DeepResearch bench: a comprehensive benchmark for deep research agents. External Links: 2506.11763, Link Cited by: §2.
- AgentProcessBench: diagnosing step-level process quality in tool-using agents. External Links: 2603.14465, Link Cited by: §2.
- Gemini 2.5 Pro Model Card. Note: Model cardLast updated: 2025-06-27; Accessed: 2026-05-24 External Links: Link Cited by: §3.1.
- Can large language models detect errors in long chain-of-thought reasoning?. External Links: 2502.19361, Link Cited by: §2.
- Beyond the final answer: evaluating the reasoning trajectories of tool-augmented agents. ArXiv abs/2510.02837. External Links: Link Cited by: §1, §2.
- CodeTracer: towards traceable agent states. External Links: 2604.11641, Link Cited by: §2.
- Let's verify step by step. In International Conference on Learning Representations, B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun (Eds.), Vol. 2024, pp. 39578–39601. External Links: Link Cited by: §1.
- GAIA: a benchmark for general ai assistants. External Links: 2311.12983, Link Cited by: §2, §3.1.
- Codex. Note: AI coding agentAccessed: 2026-05-24 External Links: Link Cited by: §5.1.
- GPT-5. Note: Large language modelAccessed: 2026-05-24 External Links: Link Cited by: §3.1.
- GPT-5.4. Note: Large language modelAccessed: 2026-05-24 External Links: Link Cited by: §5.1.
- Toolllm: facilitating large language models to master 16000+ real-world apis. In International Conference on Learning Representations, Vol. 2024, pp. 9695–9717. Cited by: §1.
- AVeriTeC: a dataset for real-world claim verification with evidence from the web. In Advances in Neural Information Processing Systems, A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine (Eds.), Vol. 36, pp. 65128–65167. External Links: Link Cited by: §1, §1.
- PRMBench: a fine-grained and challenging benchmark for process-level reward models. External Links: 2501.03124, Link Cited by: §2.
- MiroFlow: a high-performance open-source research agent framework. Note: https://github.com/MiroMindAI/MiroFlow Cited by: §3.1.
- FEVER: a large-scale dataset for fact extraction and VERification. In Proceedings of the 2018 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long Papers), M. Walker, H. Ji, and A. Stent (Eds.), New Orleans, Louisiana, pp. 809–819. External Links: Link, Document Cited by: §1.
- LLMs cannot find reasoning errors, but can correct them given the error location. In Findings of the Association for Computational Linguistics: ACL 2024, L. Ku, A. Martins, and V. Srikumar (Eds.), Bangkok, Thailand, pp. 13894–13908. External Links: Link, Document Cited by: §1.
- LiveResearchBench: a live benchmark for user-centric deep research in the wild. External Links: 2510.14240, Link Cited by: §2.
- Visualprm: an effective process reward model for multimodal reasoning. arXiv preprint arXiv:2503.10291. Cited by: §2.
- Browsecomp: a simple yet challenging benchmark for browsing agents. arXiv preprint arXiv:2504.12516. Cited by: §2, §3.1.
- Agentic-mme: what agentic capability really brings to multimodal intelligence?. arXiv preprint arXiv:2604.03016. Cited by: §2.
- OSWorld: benchmarking multimodal agents for open-ended tasks in real computer environments. External Links: 2404.07972, Link Cited by: §2.
- ReAct: synergizing reasoning and acting in language models. External Links: 2210.03629, Link Cited by: §1.
- Which agent causes task failures and when? on automated failure attribution of llm multi-agent systems. External Links: 2505.00212, Link Cited by: §1.
- ProcessBench: identifying process errors in mathematical reasoning. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), W. Che, J. Nabende, E. Shutova, and M. T. Pilehvar (Eds.), Vienna, Austria, pp. 1009–1024. External Links: Link, Document, ISBN 979-8-89176-251-0 Cited by: §2.
- WebArena: a realistic web environment for building autonomous agents. External Links: 2307.13854, Link Cited by: §2.
- OAgents: an empirical study of building effective agents. External Links: 2506.15741, Link Cited by: §3.1.

Appendix

Appendix A Annotation Guidelines and Annotator Information

Annotation interface.

Figure 7 shows the annotation console used by expert annotators. The interface presents the case metadata, task question, ground-truth answer, ordered semantic spans, and LLM-assisted candidate error spans with proposed rationales. Candidate spans are highlighted in red, while non-error spans and span-stage cues are shown separately to help annotators distinguish harmful errors from normal exploration. Annotators can inspect the full trajectory, select a span, accept or reject LLM-proposed candidates, edit the primary fault and rationale, and save the final adjudicated label. Labels are saved only after expert review, rather than directly copied from the LLM-assisted prefill.

Appendix B Detailed Experiment Setting

Framework and tooling setup.

To make cross-framework comparisons interpretable, we control external factors that can substantially shift agent behavior, especially retrieval and reading tools. We use Serper as the unified search interface and Jina as the unified reading interface across the agent frameworks, reducing confounding effects from different search APIs and page-reading implementations. For non-retrieval tools, such as code execution and audio/image/video understanding, we keep each framework’s native configuration because these tools are tightly coupled with framework-specific wrappers, callback formats, and error-handling policies. Forcing a fully unified toolchain would introduce additional implementation bias. In our runs, MiroFlow uses claude-3-7-sonnet-20250219 for image and video understanding, E2B Sandbox for code execution, gpt-4o-audio-preview for audio understanding, and claude-sonnet-4-5-20250929-thinking as the primary reasoning model. OAgent uses Serper for search and Jina for reading.

Appendix C Detailed Error Analysis for Deep-research Agent Systems.

Unless otherwise stated, our mechanism analysis is conducted on the full annotated corpus of 2,790 trajectories; the Verified-1K subset is used only for benchmark evaluation.

C.1 Basic Analysis

Error burden.

Before analyzing specific fault mechanisms, we first summarize the basic scale of annotated process errors. Figure 8 compares failed and successful trajectories by whether they contain any annotated error span, how many error spans appear in each trajectory, how error and non-error spans are composed at the span level, and how dense error spans are across coarse data and system axes. This provides a sanity check for our span-level annotation: process errors are closely related to final answer failure, but they are not equivalent to it.

final answer failure is strongly associated with process errors: 97.3% of failed trajectories contain at least one annotated error span. However, process errors are not identical to final failure. Among successful trajectories, 36.9% still contain at least one error span, showing that agents can recover from local mistakes or reach the correct answer despite unsupported intermediate commitments. Failed trajectories are also much more likely to contain multiple error spans, including cases with five or more annotated error spans, while successful trajectories are dominated by zero- or one-error cases. At the span level, failed trajectories have a much higher error span share than successful trajectories: 17.4% of spans in failed trajectories are annotated as errors, compared with 6.3% in successful trajectories. This shows that final failure is associated not only with whether an error appears, but also with how much of the trajectory becomes error-bearing. At the same time, most spans remain non-error spans even in failed trajectories, reinforcing that our annotation targets specific harmful commitments rather than broadly labeling entire failed traces as erroneous.

Stage-normalized error risk.

The stage–fault heatmap in the main text shows where annotated errors occur, but raw counts can be affected by how often a stage appears. For example, retrieval spans are frequent in long research trajectories, so a large number of retrieval-stage errors does not necessarily mean that retrieval is the riskiest stage. To separate stage prevalence from stage risk, Figure 9 reports the normalized error rate for each operation stage, computed as the number of error spans in that stage divided by the total number of spans assigned to that stage. The gray line shows the denominator, i.e., the total number of spans in each stage.

Figure 9 shows that retrieval dominates the trajectory volume but has the lowest normalized error rate. Only 2.9% of retrieval spans are annotated as errors, despite retrieval accounting for the largest number of spans. In contrast, decision-making and finalization are much more error-prone, with normalized error rates of 60.5% and 51.8%, respectively. Compute spans also have a relatively high error rate, although they occur much less frequently. This suggests that many failures are not caused by search activity itself, but by how agents commit to, verify, aggregate, or finalize the information gathered during earlier stages.

Effort profiles.

We next examine how much trajectory effort different systems spend before final prediction. Figure 10 reports average trajectory steps, annotated spans, and tool calls for each benchmark–model–framework combination. This analysis is orthogonal to accuracy: it describes the execution behavior of the agent systems rather than whether their final answers are correct.

Across benchmarks, MiroFlow generally produces longer trajectories with more intermediate spans, especially for GPT on BrowseComp, suggesting a more expansive decomposition and search process. In contrast, OAgent tends to maintain shorter trajectories, although its tool usage can still be high for some model–benchmark pairs. This indicates that fewer reasoning steps do not necessarily imply fewer external actions. These effort profiles help separate performance from execution behavior: models and frameworks may reach similar task outcomes through very different amounts of planning, evidence gathering, and tool interaction.

C.2 Operation Stage Taxonomy

We annotate every trajectory span with one operation stage that describes the functional role of the span in the agent process. This label is independent of correctness: both error and non-error spans receive a stage label. Table 3 lists eight stages, covering the main phases of long-form agent behavior from decomposing the task and searching for evidence to verifying sources, extracting information, making decisions, recovering from conflicts, and producing the final answer.

The stage taxonomy lets us analyze where errors occur relative to the agent’s process, rather than only asking whether the final answer is correct. Because all spans receive a stage label, the stage distribution also provides a denominator for error-rate analysis. This supports comparisons such as whether one framework spends more trajectory mass in retrieval, whether a benchmark induces more source verification failures, or whether errors tend to appear earlier in decision-making but become finalized later in the trajectory.

C.3 Error Fault Taxonomy

C.3.1 Construction

Our error taxonomy is not manually enumerated in advance. Instead, it is induced from the completed span-level error annotations. The construction process consists of three rounds: error-rationale generation, candidate type induction, and final taxonomy normalization with back-labeling.

In the first round, we generate error rationales for annotated error spans. We use three frontier LLMs as independent annotators. For each error span, the model is given the question, trajectory context, span content, and the span-level error judgment, and is asked to produce a free-form explanation of why the span is erroneous. At this stage, the model is not asked to choose from any predefined taxonomy. Instead, it describes the underlying failure mechanism in natural language, such as constraint misinterpretation, candidate-scope drift, incorrect entity binding, unverified evidence, metric or calculation errors, or premature commitment. We then extract short error keywords, or error-reason keys, from these rationales. After cleaning, deduplication, and filtering, we obtain 4,631 error-reason keys as the input to the next round.

In the second round, we induce candidate error types in a bottom-up manner. To avoid topic drift from a single long-context clustering step, and to prevent a few frequent patterns from dominating the entire taxonomy, we use a hierarchical map-reduce procedure. We first randomly shuffle the 4,631 keys and split them into 58 chunks with a chunk size of 80, with the final chunk containing the remaining keys. In the map stage, each chunk independently produces 10 local error types. We then perform three levels of reduce. Reduce-1 merges every 10 chunks into one mid-level taxonomy; the 58 chunks are grouped into six groups of sizes 10, 10, 10, 10, 10, and 8, and each group outputs approximately 18–25 candidate types. Reduce-2 further merges the six mid-level taxonomies into two higher-level taxonomies, each retaining approximately 14–20 types. Reduce-3 merges these two taxonomies into taxonomy v0, controlled to contain 12–18 candidate types. This hierarchical procedure preserves local diversity while preventing the final taxonomy from collapsing into overly coarse categories.

In the third round, we normalize the candidate taxonomy, calibrate category boundaries, and validate it by back-labeling. We manually inspect taxonomy v0 with a focus on three issues: synonymous duplicates, overlapping boundaries, and overly narrow long-tail categories. Semantically similar types are merged; for example, “unsupported claim,” “unverified submission,” and “final conclusion without support” are unified under Unsupported Commitment. In contrast, superficially similar but mechanistically different types are separated; for example, failing to verify whether evidence exists and using an incorrect or inapplicable source correspond to Source Verification Error and Source Misuse Error, respectively. We then write definitions, inclusion criteria, and exclusion criteria for each final type, and organize the 18 primary faults into six broader fault families. Finally, we map the finalized taxonomy back to all error spans: each error span receives exactly one primary fault, while non-error spans receive no fault label. After back-labeling, we inspect category coverage, long-tail distribution, commonly confused pairs, and random samples, and revise a small number of boundary cases when needed.

This process serves two goals. First, the taxonomy is grounded in localized error span rationales from real trajectories, rather than being inferred from final answer correctness. Second, through hierarchical induction and manual boundary calibration, the taxonomy yields a stable category structure for analyzing error patterns across frameworks, models, and benchmarks.

C.3.2 Analysis

For each span annotated as erroneous, we assign exactly one primary fault label. While the operation stage captures what the agent was doing at that point in the trajectory, the primary fault captures why the span is erroneous. The label therefore describes the underlying failure mechanism rather than the surface form or position of the span. Non-error spans receive no fault label.

Table 4 summarizes 18 primary faults organized into six broader fault families: Constraint Handling, Search and Retrieval, Evidence Grounding, Entity Mapping, Information Processing, and Process Control. This two-level design balances granularity and comparability. Primary faults support fine-grained diagnosis of concrete failure modes, such as unsupported commitments, source verification failures, candidate scope errors, or constraint misinterpretations. Fault families provide a more stable abstraction for comparing error patterns across frameworks, models, and benchmarks.

In error spans analysis, we use the two annotations jointly. The stage label tells us where in the agent process an error occurs, such as retrieval, verification, decision-making, or finalization. The fault label tells us what kind of mechanism caused the error, such as misread constraints, unsupported evidence, wrong entity mapping, or flawed computation. This separation allows us to distinguish, for example, a retrieval-stage error caused by a poor query from a retrieval-stage error caused by drifting to the wrong candidate set, and to compare whether different systems fail at similar stages for different reasons.

Appendix D Token Consumption

As shown in Table 5, different agent frameworks introduce substantially different token overheads across the same benchmark. The table reports the total prompt and completion tokens accumulated over all trajectories, together with the average total tokens per trajectory.

Appendix E Ablation Study

E.1 Full ablation trends.

Figure 11 reports the full module ablation across four base models and three macro-averaged metrics. The same trend holds beyond the main-text F1 comparison: adding the Claim Keeper yields a clear improvement over bare prediction with the full trajectory, Support Seeker further strengthens recall by surfacing weakly supported commitments, and the full DRIFT pipeline achieves the strongest overall balance after dependency tracing. The consistency across precision, recall, and F1 suggests that the gains are not merely caused by over-predicting more spans, but by progressively adding structure to the auditing process.

Appendix F Case Study

This section provides a qualitative understanding of how errors emerge and propagate in DeepResearch-style trajectories. Rather than only checking whether the final answer is correct, we inspect how each trajectory constructs intermediate commitments, how these commitments are supported or unsupported by retrieval evidence, and how early mistakes influence later reasoning. We use a unified trajectory-slice format: normal spans describe relevant but non-erroneous steps, while highlighted error spans mark the exact points where the trajectory introduces or propagates an incorrect or insufficiently supported commitment.

Takeaway.

Together, these cases show that DeepResearch errors are best understood as trajectory-level phenomena. Some failures begin with an early wrong candidate and propagate through later checks; others preserve the correct final answer but rely on unsupported intermediate evidence; still others arise from overly narrow candidate scopes inside an otherwise relevant retrieval branch. The colored trajectory-slice format makes these distinctions explicit by separating normal retrieval steps from the exact spans where incorrect or unsupported commitments are introduced and propagated.

Appendix G Prompt

This section lists the prompts used by DRIFT and the bare evaluation baseline. Each call uses a system prompt to enforce JSON-only output and a user prompt to specify the role, task, and output schema. We omit the concrete trajectory payload for brevity and show only its placeholder fields.

Common system prompt.

All modules use the same system prompt. It constrains the model to behave as a careful trajectory reader and return only a valid JSON object, which makes the outputs easier to parse and compare across methods.

Bare evaluation prompt.

The bare baseline directly reads the full trajectory once and predicts error spans without claim decomposition, support checking, or dependency backtracing.

A: Claim Keeper.

Claim Keeper converts the trajectory into an audit ledger. It identifies consequential claims and records when they become commitments used by later reasoning, but it does not decide final error spans.

B: Broad Support Seeker.

Support Seeker checks whether the claims found by Claim Keeper are actually supported by the trajectory. It builds high-recall claim-support links and flags weak, missing, or conflicting support, but still does not output final error spans.

C: Specialist Auditor Gate.

Specialist Auditors are routed to narrow claim-support questions. Each auditor checks one type of possible failure, such as entity matching, constraint satisfaction, evidence use, retrieval coverage, computation, or process/tool reliability, and returns a typed chain edit rather than final error labels.

Final dependency backtrace.

The final Dependency Tracer step closes the audit loop. It starts from the broad A+B candidate chain and uses specialist gate verdicts to distinguish committed error spans from suspicious but non-error spans.
