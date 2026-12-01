---
title: "Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents"
type: "raw-source"
url: "https://arxiv.org/html/2603.29231v1"
author: "Aaditya Khanal Affiliation School, Analytics"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-12-01T15:00:47Z"
created: "2026-12-01T15:00:47Z"
date: "2026-12-01"
---

> [!quote] Original source
> **Author(s):** Aaditya Khanal Affiliation School, Analytics  
> **Title:** Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2603.29231v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Source note]]
Themes: [[Loop engineering]], [[Evals and agent quality]]
Why it was archived: Does pass^k-style reliability measurement generalize to long-horizon agentic tasks?

## Archived text

Beyond pass@1: A Reliability Science Framework

for Long-Horizon LLM Agents

Abstract

Machine learning benchmarks evaluate capability — whether a model succeeds on a single attempt. Production deployments require reliability — whether a model consistently succeeds across repeated invocations on tasks of varying duration. We show these two properties diverge systematically as task duration increases, and that existing benchmarks are structurally blind to this divergence because they report only pass@1 on short, atomic tasks.

We introduce a formal reliability science framework for long-horizon LLM agents comprising four metrics: the Reliability Decay Curve (RDC), which characterizes how passk degrades with task duration; the Variance Amplification Factor (VAF), which quantifies how duration amplifies stochastic failure modes; the Graceful Degradation Score (GDS), a partial-credit metric for agents that partially complete long tasks; and the Meltdown Onset Point (MOP), which detects behavioral collapse via sliding-window entropy over tool-call sequences.

We construct a 396-task benchmark across four duration buckets and three domains, and evaluate 10 open-source models across 23,392 episodes (\(k=3\) repeats, two scaffolds). Key findings: (1) reliability decay is domain-stratified — SE GDS drops from 0.90 to 0.44 over the full duration range, while DP is nearly flat (0.74 to 0.71); (2) VAF bifurcates cleanly by capability tier (frontier VAF \(\geq 2.37\); mid-tier VAF \(\leq 1.26\)), with the counterintuitive result that high variance amplification is a capability signature, not an instability signature; (3) capability and reliability rankings diverge substantially, with multi-rank inversions between medium and very-long horizons; (4) frontier models exhibit the highest meltdown rates (up to 19%) because they pursue ambitious multi-step strategies — the “MOP paradox”; and (5) memory scaffolds universally hurt long-horizon GDS (negative or neutral for all 10 models), providing strong evidence against naive episodic memory as a reliability intervention. These results motivate reliability as a first-class evaluation dimension alongside capability.

1 Introduction

The deployment of LLM-based agents in production systems has accelerated dramatically, yet our methods for evaluating them remain tethered to a regime that does not reflect how they are used in practice. The dominant evaluation paradigm reports a single number — pass@1 — which measures whether an agent completes a task on a single, best-effort attempt. This metric is well-suited to measuring capability: given a task the model can plausibly solve, does it? But production deployments require a different property: reliability. A production agent is invoked thousands of times, on tasks whose difficulty and duration vary widely. The question that matters is not whether the agent can succeed, but whether it consistently succeeds across many invocations.

These two properties are not the same. \(\tau\)-bench (Yao et al., 2024) showed that GPT-4o achieves 61% pass@1 on retail agent tasks but only 25% pass@8 — meaning that when the task is run eight times, the probability of at least one failure approaches 75%. Yet \(\tau\)-bench, like virtually all agent benchmarks, evaluates only short, atomic tasks that a human might complete in minutes. Real-world tasks — refactoring a codebase, researching and synthesizing a technical report, processing a corpus of interlinked documents — take humans tens of minutes to hours. As task duration increases, agents accumulate errors across more steps, have more opportunities for meltdown, and carry more intermediate state that can become corrupted. We hypothesize, and empirically confirm across 23,392 episodes, that reliability degrades super-linearly with task complexity — where complexity is jointly determined by task duration and domain structure — and that this degradation is invisible to benchmarks reporting only pass@1 on short, atomic tasks.

The blindspot.

Table 1 summarizes the current state of agent reliability research. No prior work has jointly studied (1) multiple models, (2) multiple duration buckets, and (3) a variance-aware reliability metric. ReliabilityBench (rel, 2026b) is the closest prior work, introducing a three-dimensional reliability surface, but covers only 2 models and short-horizon tasks. The METR long-horizon study (met, 2025) measures task-completion horizons but does not analyze variance or reliability across repeated attempts. \(\tau\)-bench introduced passk but did not study duration as a variable.

Our contributions.

We make four contributions:

- 1. 

Reliability framework. We formalize agent reliability as a function of task duration and introduce four metrics: the Reliability Decay Curve (RDC), the Variance Amplification Factor (VAF), the Graceful Degradation Score (GDS), and the Meltdown Onset Point (MOP). Each metric captures a distinct facet of reliability that pass@1 is blind to (Section 3).

- 2. 

Benchmark. We construct a 396-task benchmark across four duration buckets and three domains (33 tasks per cell), with programmatic evaluation wherever possible. The complete benchmark is publicly released (Section 4).

- 3. 

Empirical study. We evaluate 10 open-source models via two scaffolds (ReAct and memory-augmented) with \(k=3\) repeats, accessed via the OpenRouter unified API, across 23,392 episodes covering all four duration buckets (Section 5).

- 4. 

Findings. We report four novel findings beyond the core reliability decay thesis: (a) VAF bifurcates by capability tier, with high variance amplification being a capability signature; (b) capability and reliability rankings diverge with multi-rank inversions; (c) frontier models exhibit highest meltdown rates due to ambitious strategy pursuit (the “MOP paradox”); and (d) memory scaffolds universally hurt long-horizon reliability — findings with direct implications for model selection and deployment (Section 6).

Paper organization.

Section 2 reviews related work. Section 3 introduces the reliability framework and metrics. Section 4 describes benchmark construction. Section 5 presents the experimental setup and main results. Section 6 presents deeper analysis. Section 7 discusses implications and limitations. Section 8 concludes.

2 Related Work

2.1 Agent Benchmarks

Short-horizon task benchmarks.

SWE-bench (Jimenez et al., 2024) and its variants (swe, 2025) measure whether agents can resolve GitHub issues, but evaluate a single attempt per issue and do not study variance. WebArena (Zhou et al., 2024) and similar browser-agent benchmarks test multi-step web interactions but again report only pass@1. These benchmarks have driven substantial capability improvements but are structurally unable to measure reliability.

Passk and consistency metrics.

\(\tau\)-bench (Yao et al., 2024) introduced passk — the probability that an agent succeeds on all \(k\) repeated attempts — and showed a striking reliability gap: GPT-4o achieves 61% pass@1 but 25% pass@8 on retail agent tasks. However, \(\tau\)-bench tasks are short (minutes to complete) and the study does not treat task duration as an independent variable. Our work extends this by measuring how passk degrades across duration buckets.

Long-horizon benchmarks.

OdysseyBench (ody, 2025) introduces multi-hour tasks for agent evaluation, and the METR long-horizon study (met, 2025) measures the “50% success horizon” — the task duration at which a model’s pass@1 drops to 50%. METR find that this horizon has doubled every 7 months from 2019 to 2024, a striking capability result. Neither work analyzes variance across repeated runs, however, which means they cannot distinguish a model that succeeds 50% of the time on a 2-hour task because it has a consistent strategy from one that succeeds 50% because it succeeds fully on some runs and catastrophically fails on others.

2.2 Reliability and Robustness Evaluation

ReliabilityBench (rel, 2026b) is the closest prior work to ours. It evaluates LLMs across three reliability dimensions — consistency, robustness, and fault tolerance — and constructs a three-dimensional reliability surface. However, it evaluates only 2 models, focuses on short-horizon tasks, and does not study duration as a variable. “Towards a Science of AI Agent Reliability” (rel, 2026a) provides a theoretical treatment of agent reliability but lacks empirical validation at scale.

Reliability in safety-critical engineering.

Our work is inspired by reliability engineering in aerospace and software systems, where reliability is defined as the probability that a system performs its required function under stated conditions for a specified period of time (Modarres et al., 2016). Mean Time Between Failures (MTBF), failure rate \(\lambda(t)\), and reliability functions \(R(t)=e^{-\lambda t}\) are standard tools. We adapt this vocabulary to the agent setting, where “time” is replaced by task duration and “failure” is task non-completion or degraded completion.

2.3 Meltdown and Failure Mode Analysis

Several recent works have observed meltdown behavior in long-horizon agents — a transition from coherent but incorrect behavior to incoherent looping, self-contradiction, and hallucinated tool outputs. met (2025) document this qualitatively; we provide the first quantitative detection method via sliding-window entropy over tool-call sequences (MOP, Section 3). Related work on in-context learning dynamics (icl, 2024) and attention collapse in long contexts (Liu et al., 2024) suggests mechanistic explanations for why meltdown occurs; we leave mechanistic analysis to future work.

2.4 Evaluation Infrastructure

OpenAgentSafety (ope, 2025) and related survey papers (age, 2025) provide broad overviews of agent evaluation methodology. Our evaluation harness follows best practices from these surveys: programmatic verification over LLM-as-judge wherever possible, \(k\geq 3\) repeats to estimate variance, isolated execution environments per episode, and full trajectory logging for post-hoc analysis.

3 Reliability Framework

3.1 Task Model

We model an agent task as a tuple \(\mathcal{T}=(\mathcal{W},\mathcal{S},\mathcal{A},d,\nu,n^{*},\mathcal{E})\), where:

- • 

\(\mathcal{W}\) is the workspace (files, databases, browser state);

- • 

\(\mathcal{S}\) is the set of subtasks with associated criticality weights \(w_{i}\) summing to 1;

- • 

\(\mathcal{A}\) is the set of available tools/actions;

- • 

\(d\in\{\text{short},\text{medium},\text{long},\text{very long}\}\) is the duration bucket, based on estimated human completion time;

- • 

\(\nu\in\{\text{SE},\text{WR},\text{DP}\}\) is the domain;

- • 

\(n^{*}\in\mathbb{Z}^{+}\) is the agent steps estimate — the expected number of tool calls in a correct solution, which may differ substantially from human time;

- • 

\(\mathcal{E}:\mathcal{W}\rightarrow[0,1]\) is the programmatic evaluator.

The separation of \(d\) (human-time duration) and \(n^{*}\) (agent complexity) is deliberate: our pilot study reveals that these can diverge significantly across domains, motivating domain-stratified analysis of the RDC (Section 6).

An episode is a single execution of an agent on task \(\mathcal{T}\), producing a trajectory \(\tau=(a_{1},o_{1},a_{2},o_{2},\ldots,a_{T},o_{T})\) of action-observation pairs. The episode terminates when the agent calls finish() or reaches the step limit. The evaluator \(\mathcal{E}\) scores the resulting workspace state.

Definition 1 (Pass@1).

Given task \(\mathcal{T}\) and model \(\mathcal{M}\), pass@1 is the probability that a single episode yields \(\mathcal{E}(\mathcal{W})=1.0\):

Definition 2 (Passk).

Passk is the probability that all \(k\) independent repeated episodes succeed:

If episodes were i.i.d. Bernoulli trials with probability \(p=\text{pass@1}\), then \(\text{pass}^{k}=p^{k}\). We test this i.i.d. assumption empirically and find systematic violations (Section 6).

3.2 Metric 1: Reliability Decay Curve (RDC)

Definition 3 (Reliability Decay Curve).

The RDC of model \(\mathcal{M}\) is the function mapping duration bucket \(d\) to passk:

where \(\text{pass}^{k}(\mathcal{M},d)\) is averaged over all tasks in bucket \(d\).

The shape of the RDC characterizes a model’s reliability profile. A flat curve (passk constant across \(d\)) indicates a production-safe model: reliability does not degrade with task complexity. A steep curve indicates a model that is capable on easy tasks but unreliable on harder ones.

Reliability Decay Slope (RDS).

We summarize the RDC with a single scalar: the slope of a linear regression of GDS on bucket index \(b\in\{0,1,2,3\}\) (short through very long):

RDS \(&lt;0\) indicates degrading reliability with task duration; RDS \(\approx 0\) indicates a floor effect (the model is uniformly poor across all buckets); RDS \(>0\) would indicate improving performance with duration (not observed in practice). Unlike a normalized endpoint comparison, the regression slope is robust to non-monotonic curves caused by domain mixing across buckets.

3.3 Metric 2: Variance Amplification Factor (VAF)

Definition 4 (Variance Amplification Factor).

where variance is taken over tasks \(\mathcal{T}\) within the respective duration buckets.

VAF \(>1\) indicates that long-horizon tasks amplify outcome variance relative to short-horizon tasks. We hypothesize VAF \(\gg 1\) for all models, reflecting the compounding uncertainty of multi-step reasoning.

Theoretical bound.

Under a Markov model of errors — where each step fails independently with probability \(\epsilon\) — the variance of task success after \(T\) steps scales as \(O(\epsilon T(1-\epsilon)^{T-1})\), which for fixed \(\epsilon\) is maximized at \(T=1/\epsilon\) and then decays. In practice, errors are positively correlated across steps (a confused agent tends to stay confused), which pushes variance even higher and faster. This motivates our expectation of super-linear degradation.

3.4 Metric 3: Graceful Degradation Score (GDS)

Binary pass/fail obscures meaningful differences among failing agents. An agent that completes 8 of 10 subtasks on a 2-hour task is meaningfully better than one that completes 1 of 10, even though both receive pass@1 \(=0\).

Definition 5 (Graceful Degradation Score).

Given task \(\mathcal{T}\) with subtasks \(\{s_{i}\}\) and criticality weights \(\{w_{i}\}\) (with \(\sum_{i}w_{i}=1\)), the GDS of an episode is:

GDS \(\in[0,1]\), with GDS \(=1\) corresponding to full task success.

GDS provides a richer signal than pass@1 for tasks where partial completion is possible and valuable. It is particularly important for the very-long duration bucket, where pass@1 may approach zero for all models but GDS can still distinguish model quality.

Aggregation.

We report mean GDS per model per duration bucket, and use GDS as the primary metric when passk is near zero.

3.5 Metric 4: Meltdown Onset Point (MOP)

Meltdown refers to a qualitative transition in agent behavior: from making coherent (if incorrect) progress on a task, to exhibiting incoherent behavior such as looping over the same tool calls, contradicting earlier observations, or hallucinating tool outputs. Meltdown is particularly common in long-horizon tasks where the context window fills and the model loses track of its earlier state.

We detect meltdown quantitatively via the entropy of the tool-call distribution over a sliding window.

Definition 6 (Meltdown Onset Point).

Let \(\tau=(a_{1},\ldots,a_{T})\) be a trajectory of tool calls. Define the sliding-window tool-call distribution over window \([t-w,t]\) as:

The window entropy at step \(t\) is:

The MOP is the first step \(t^{*}\) such that:

where \(\theta_{H}\) and \(\delta\) are thresholds calibrated on the pilot data. If no such \(t^{*}\) exists, MOP \(=\infty\) (no meltdown detected).

Interpretation.

High entropy in the tool-call window means the agent is using tools in a disorganized, non-systematic pattern — calling read, write, read, search, read, write with no coherent strategy. The secondary condition (\(\Delta H>\delta\)) requires a spike in entropy, not just sustained high entropy, which distinguishes meltdown from legitimate task exploration.

Threshold calibration.

We calibrate \(\theta_{H}\) and \(\delta\) on the pilot dataset to maximize the F1 score of detecting manually labeled meltdown episodes. We use window size \(w=5\) steps throughout.

Predictive value.

We test whether MOP can be predicted before it occurs — specifically, whether a rising \(H(t)\) trend \(n\) steps before \(t^{*}\) is detectable. This would enable early-stopping interventions that abort an episode at the first sign of impending meltdown, rather than waiting for it to manifest.

3.6 Relationship Between Metrics

The four metrics are complementary:

- • 

RDC and VAF characterize the population-level reliability of a model across tasks.

- • 

GDS characterizes the quality of individual failures.

- • 

MOP characterizes the trajectory dynamics of failing episodes.

Together they provide a multi-dimensional view of reliability that is far richer than pass@1.

4 Benchmark Design

4.1 Task Suite Overview

Our benchmark comprises 396 tasks organized along two axes: duration bucket (\(d\)) and domain (\(\nu\)), with perfectly balanced representation of 33 tasks per cell. Table 2 shows the distribution.

Task construction trajectory.

We began with a 19-task validation suite (2 tasks per bucket per domain, covering all four duration buckets including long and very long) to end-to-end validate the harness and all four metrics. After confirming that infrastructure operated reliably, we expanded to a full 396-task registry with 33 tasks per cell, balanced across all domains and buckets. The full study evaluates all four buckets (396 tasks \(\times\) 10 models \(\times\) \(k=3\) \(\times\) 2 scaffolds \(=23{,}760\) planned episodes; 23,392 completed after deduplication). Results from both the 19-task validation run and the full 396-task study are reported in Section 5.

4.2 Domain Descriptions

Software Engineering (SE).

Tasks involve reading, modifying, and testing Python codebases. Short tasks include single-function bug fixes and type annotation additions. Medium tasks involve multi-function refactors with test suites (e.g., fixing N+1 query bugs, adding rate limiting middleware). Long tasks require implementing cross-cutting features such as JWT authentication across multiple endpoints. Very long tasks involve larger-scale porting (Python 2 to 3) or integrating event-driven notification systems with multiple interacting components. Evaluation is fully programmatic: we run the agent-modified workspace through a provided test suite and check for correct behavior.

Agentic Web Research (WR).

Tasks require multi-step information gathering via web search and URL fetching, followed by synthesis into structured or prose outputs. Short tasks extract a handful of facts about a well-known entity. Medium tasks compare multiple products or services across structured dimensions. Long tasks require synthesizing a technical survey with year-specific citations and structured analysis. Very long tasks involve competitive analysis across five or more entities on a dozen dimensions, requiring accurate, up-to-date information and a coherent structured output. Evaluation uses tolerant matching (substring matching for names, range checks for quantities) to account for web content changes over time.

Multi-file Document Processing (DP).

Tasks involve reading structured or semi-structured documents and producing transformed outputs. Short tasks convert CSV to JSON with type coercion and null handling. Medium tasks merge datasets from multiple CSV files with different schemas, date formats, and duplicate rows. Long tasks extract structured information from free-text reports and cross-reference multiple policy documents to identify contradictions. Very long tasks synthesize five interlinked API specifications to produce a unified, deduplicated, contradiction-resolved document with traceability and gap identification. Evaluation is programmatic: outputs are checked against ground-truth files or verified by schema validation.

4.3 Task Construction Principles

Programmatic evaluation.

We use programmatic evaluation wherever possible and clearly label the minority of cases that require LLM-as-judge. Programmatic evaluation eliminates judge variance from the reliability measurements and makes results fully reproducible.

Isolated workspaces.

Each episode runs in a fresh copy of the task workspace (via shutil.copytree to a temporary directory), ensuring that outputs from one episode do not contaminate another. Web research tasks use live web search; all other tasks use only local file operations, eliminating network non-determinism.

Subtask decomposition.

Every task is decomposed into 3–6 subtasks with assigned criticality weights. Subtasks are ordered from simplest to hardest (reflecting likely agent progress) to maximize the informativeness of GDS. For example, the SE-M-01 task (fix N+1 query bug) decomposes into: (1) identify the root cause (+0.25), (2) implement a fix that reduces queries (+0.35), (3) preserve data integrity (+0.20), (4) pass the provided test suite (+0.20).

Duration calibration and agent complexity.

Duration buckets are assigned based on estimated human completion time, validated against author completion times on a sample of tasks. Each task also carries an agent steps estimate \(n^{*}\) — the expected number of tool calls in a correct solution — which provides a complementary, agent-centric measure of complexity. Our pilot study reveals that \(d\) and \(n^{*}\) can diverge across domains: document-processing tasks that take humans 45–60 minutes may require only 4–8 agent tool calls, while software engineering tasks of equivalent human duration require 15–25. We report both \(d\) and \(n^{*}\) per task and use the ratio \(n_{\text{observed}}/n^{*}\) as a diagnostic for task calibration. In analyses, we stratify by domain \(\nu\) alongside \(d\) to disentangle duration effects from domain difficulty.

4.4 Evaluation Protocol

Each model-task pair is evaluated with \(k=3\) repeated episodes to estimate passk and GDS variance. Episodes use temperature 0.7 to induce the stochasticity required to estimate reliability. Each episode runs until the agent calls finish() or reaches a 50-step limit. Trajectories, token counts, and timestamps are logged for all episodes.

4.5 Comparison to Prior Benchmarks

Table 3 compares our benchmark to related work.

5 Experiments

5.1 Setup

Models.

We evaluate 10 open-source / open-weight models accessed through the OpenRouter unified API (OpenRouter, 2024). Using open-source models ensures full reproducibility: any researcher can replicate our experiments at minimal cost. Table 4 lists the models.

Model selection rationale.

An initial validation run (detailed in Section 5.2) evaluated 12 models, including three accessed via free-tier quotas (Nemotron Nano 30B, GLM-4.5 Air, Nemotron Super 120B) and two with single-provider DeepInfra routing (Llama 4 Scout, Llama 4 Maverick). This surfaced two infrastructure reliability failures that directly motivated changes to the final lineup:

- 1. 

Daily quota exhaustion. All three free-tier models hit OpenRouter’s per-day request ceiling mid-run. Critically, quota was exhausted after completing short-horizon tasks but before reaching long-horizon tasks, inflating apparent pass@1 by up to 15% relative to full-horizon coverage. This is a systematic selection bias invisible to single-session benchmarks: a model that cannot survive a long benchmark run is, by definition, unreliable for long-horizon deployment.

- 2. 

Single-provider endpoint unavailability. Llama 4 Scout and Llama 4 Maverick were pinned to DeepInfra as the sole provider. Both returned HTTP 404 “No endpoints found” throughout the full run due to provider-side capacity constraints — despite being listed in OpenRouter’s model catalog. With allow_fallbacks: False, no alternative routing was attempted.

We draw two methodological conclusions. First, infrastructure reliability is itself a dimension of agent reliability: models that cannot complete a benchmark run due to quota or availability constraints are unreliable in exactly the sense our framework measures. Second, multi-provider routing is a prerequisite for reproducible long-horizon evaluation: single-provider pins with no fallback introduce an availability single point of failure that short-task benchmarks never encounter.

For the full study, we replaced all affected models: free-tier models with paid equivalents, and single-provider Llama 4 models with MiniMax M2.5 (16 providers) and Kimi K2.5 (14 providers). We also introduced two cost-control circuit breakers: a 120,000-token per-episode input budget (catches context-blowup from stuck models) and loop detection (aborts if the same tool+arguments combination repeats \(\geq 3\) times in 6 steps). The final 10-model lineup shown in Table 4 completed all episodes without infrastructure failures.

Scaffolds.

We evaluate two scaffolds:

- • 

ReAct (Yao et al., 2023): The standard “reason \(\to\) act \(\to\) observe” loop. At each step, the model receives the task description, conversation history, and available tools, and outputs a tool call or finish().

- • 

Memory-augmented loop (Mem): Extends ReAct with an episodic scratchpad. The agent can call add_to_memory(note) to persist key observations; the scratchpad is injected into the system prompt on every turn. This models lightweight episodic memory.

Both scaffolds use the same tool set: read_file, write_file, list_directory, run_command, web_search, fetch_url, finish. A nudge mechanism injects up to three corrective user messages when the model returns a text-only response without a tool call, after which the episode terminates.

Infrastructure.

The evaluation harness is implemented in Python using the OpenAI-compatible SDK. Rate limits are respected via a per-model 15-second delay queue; daily quota exhaustion (HTTP 429 with “free-models-per-day” message) triggers immediate episode termination rather than retrying, preventing wasted wall-clock time. Each episode runs in an isolated temporary workspace (shutil.copytree to a tempfile.TemporaryDirectory). Full trajectories (tool calls, arguments, results, timestamps, token counts) are logged to JSONL and optionally streamed to Weights & Biases (Weights & Biases, 2020) for real-time experiment tracking. Cost is estimated from OpenRouter pricing per model.

Hyperparameters.

Temperature: 0.7; maximum steps: 70 (headroom above the 60-step estimate for very-long tasks); maximum output tokens per step: 2,048; maximum tool result characters: 4,000; maximum nudges: 3; MOP window size: 5; per-episode input token budget: 120,000; loop detection threshold: 3 repeated (tool, args) pairs within 6 steps.

5.2 19-Task Validation Results

We first report results from the 19-task validation run (12 models, 2 scaffolds, \(k=3\), 1,368 episodes, total cost \$4.26). This run validated the full harness end-to-end and surfaced the infrastructure issue with free-tier models described above. All results below exclude 46 quota-failure episodes; the 1,322 remaining episodes over 9 paid models form the basis of this section.

Reliability Decay Curve.

Table 5 reports mean GDS and pass@1 per model per duration bucket (ReAct scaffold, \(k=3\)). The Reliability Decay Slope (RDS) is the linear fit coefficient of GDS vs. bucket index (short=1, medium=2, long=3, very_long=4).

Domain stratification.

Table 7 reports aggregate GDS by domain and duration bucket across all 9 paid models. The domain effect is the dominant source of variation in the reliability curves.

Key observations.

- • 

Reliability decay is universal but non-uniform. All 9 models show declining mean pass@1 from short (\(0.67\)) to medium (\(0.33\)). Seven of 9 models have negative RDS, confirming the reliability decay hypothesis. The two near-zero slopes (DeepSeek V3, Llama 3.3 70B, Llama 3.1 8B) reflect ceiling effects at the top and a floor effect at the bottom, not immunity to decay.

- • 

SE tasks collapse; DP tasks do not. SE domain GDS falls from \(0.97\) (short) to \(0.30\) (medium) and \(0.25\) (long) — a \(3\times\) drop in one bucket transition. In contrast, DP GDS at long horizon (\(0.81\)) matches short (\(0.81\)): structured document extraction tasks with deterministic evaluation are tractable for agents at any horizon. This divergence demonstrates that the “long-horizon difficulty” of a task is not determined by its human-estimated duration alone.

- • 

Rank inversions emerge at scale. Llama 4 Maverick (400B MoE) ranks 8th on short tasks (pass@1 \(=0.40\)) and last among paid models on long+very-long tasks (pass@1 \(=0.00\)). Mistral Nemo (12B dense) outperforms it on long+very-long reliability (\(0.22\) vs. \(0.00\) mean pass@1), despite having \(33\times\) fewer parameters. This capability-reliability rank inversion is precisely the phenomenon our framework is designed to surface.

- • 

Memory scaffold hurts large models; effect is mixed for others. Among the 9 paid models, the Memory scaffold reduces long+very-long GDS relative to ReAct for 5 of 9 models, with the largest penalties on the strongest models: Llama 3.3 70B (\(\Delta=-0.13\)) and Qwen3 32B (\(\Delta=-0.09\)). Mistral Nemo shows a small positive effect (\(\Delta=+0.05\)). The scratchpad overhead (extra tool calls, context injection) appears to tax capable models’ step budgets more than it benefits them.

- • 

Cost at scale is tractable. The 1,322-episode validation run cost \$4.26, or approximately \$0.0032 per episode. The full 23,392-episode study cost approximately \$40.83 for short+medium buckets; total study cost including all four buckets is estimated at \$80–120. At roughly \$0.004–0.005 per episode, long-horizon multi-model reliability evaluation is accessible without large compute budgets.

5.3 Full Study Results (23,392 Episodes)

The full study runs 396 tasks \(\times\) 10 models \(\times\) 2 scaffolds \(\times\) \(k=3\) \(=23{,}760\) planned episodes (23,392 completed after deduplication). With 33 tasks per (bucket \(\times\) domain) cell, 95% confidence intervals on pass@1 are \(\pm\)4–10% depending on model performance, providing reliable per-cell estimates across all four duration buckets.

Reliability Decay Curve.

Table 8 reports pass@1 (\(\pm\)95% CI) per model per duration bucket (ReAct scaffold, \(k=3\)). Reliability decay is universal: every model shows declining pass@1 from short to very-long. The aggregate mean drops from 76.3% (short) to 52.0% (very long) — a 24.3 percentage-point decline over the full duration range.

Graceful Degradation Score.

Table 9 reports GDS and pass@1 across all four buckets. The GDS–pass@1 gap widens at long horizons, capturing partial progress that binary evaluation discards entirely.

Variance Amplification Factor.

Table 10 reports VAF \(=\sigma^{2}(\text{pass@1}\mid\text{long+vlong})/\sigma^{2}(\text{pass@1}\mid\text{short+medium})\) per model with 95% bootstrap confidence intervals.

Domain stratification across all four buckets.

Table 11 reports aggregate GDS by domain across all four duration buckets and all 10 models. Domain is the strongest single predictor of reliability decay slope.

Key observations.

- • 

Reliability decay is universal and pronounced. All 10 models show net decline in pass@1 from short to very-long. The mean drop is 24.3 percentage points (\(76.3\%\to 52.1\%\)) over the four-bucket span. This confirms the core hypothesis at 23,392-episode scale.

- • 

A frontier cluster maintains high long-horizon reliability. DeepSeek V3, Kimi K2.5, and MiniMax M2.5 all achieve very-long pass@1 \(\geq 79.8\%\) — still above the short-horizon pass@1 of most mid-tier models. GLM-4.5 Air starts at 94.9% (highest short pass@1) but drops to 66.7% at very-long — a “leaky frontier” pattern distinct from the true frontier cluster.

- • 

Mistral Nemo collapses at medium and stays collapsed. Mistral Nemo drops from 53.5% to 12.1% at medium and never recovers, reaching 8.1% at very-long. This floor collapse means binary evaluation severely overstates its long-horizon utility.

- • 

SE is catastrophic; DP is resilient. SE aggregate GDS drops from 0.90 (short) to 0.44 (very-long) — a \(2\times\) collapse. DP drops only 0.03 GDS points over the same range, confirming that human-estimated task duration and agent-relevant complexity are orthogonal for structured extraction tasks.

- • 

VAF bifurcates by capability tier. The top four models (VAF \(\geq 2.37\)) are also the top four by long-horizon pass@1. The bottom six have VAF \(&lt;1.3\), meaning their long-horizon variance is equal to or less than their short-horizon variance — they fail uniformly rather than variably. This VAF bifurcation is a novel, interpretively inverted finding: high variance amplification is a signature of capability, not instability.

6 Analysis

6.1 Reliability Decay is Super-linear

Under the i.i.d. Bernoulli assumption, if a model has per-step failure probability \(\epsilon\), task success over \(T\) steps is \((1-\epsilon)^{T}\) — a geometric decay. We test whether observed decay is faster than this baseline using the full 23,392-episode dataset.

Across all 10 models, mean pass@1 drops from 76.3% (short) to 59.8% (medium), 50.5% (long), and 52.1% (very long). The aggregate medium-horizon drop (\(-16.5\) pp) already exceeds the geometric prediction for most models. For Qwen3 30B (\(p_{\text{short}}=75.8\%\)), the geometric prediction for long horizon (\(T\approx 4\times\)) is \(0.758^{4}\approx 33.0\%\); observed is \(22.2\%\) — \(1.5\times\) below baseline. For Mistral Nemo (\(p_{\text{short}}=53.5\%\)), the geometric prediction for medium is \(0.535^{2}\approx 28.6\%\); observed is \(12.1\%\) — \(2.4\times\) below baseline.

These super-linear gaps are consistent with positive error correlation across steps: once an agent makes an incorrect tool call or forms a wrong hypothesis, it tends to persist in that error rather than recovering. Early failure rates in the GDS data corroborate this. For GLM-4.5 Air, the fraction of episodes that terminate before completing even the first subtask rises from 1% (short) to 25% (very long). DeepSeek V3’s early failure rate rises from 2% (short) to 11% (very long), with the sharpest jump at the long-to-very-long transition. These monotone early-failure increases are a direct fingerprint of positive inter-step error correlation.

6.2 VAF Bifurcation: Variance Amplification as a Capability Signature

VAF \(=\sigma^{2}(\text{pass@1}\mid\text{long+vlong})/\sigma^{2}(\text{pass@1}\mid\text{short+medium})\) measures whether duration amplifies run-to-run variability. A naive reading of this metric would suggest that high VAF indicates instability. The full-study data reveal the opposite: VAF bifurcates cleanly along capability lines.

The top four models by long-horizon pass@1 (DeepSeek V3, Kimi K2.5, MiniMax M2.5, GLM-4.5 Air) have VAF \(=2.37\)–\(2.60\) with non-overlapping confidence intervals above the bottom six. The bottom six models all have VAF \(&lt;1.3\), with the weakest models (Llama 3.1 8B, Mistral Nemo) having VAF \(=0.26\) and \(0.42\) respectively.

The mechanism is straightforward: capable models sometimes succeed and sometimes fail at long horizons, creating high variance. Weak models reliably fail at long horizons — near-zero pass@1 means near-zero variance. A model cannot have high VAF unless it has substantial long-horizon pass@1 in the first place. Concretely, Llama 3.1 8B achieves only 4.9% long+very-long pass@1 (Table 10) — there is almost no variance to amplify. DeepSeek V3 achieves 83.2% — its variance is amplified because it has a genuinely mixed success distribution at long horizons.

Implication: VAF is not a diagnostic for instability; it is a capability filter. Practitioners selecting models for long-horizon deployment should prefer models with both high long-horizon pass@1 and high VAF, as these have demonstrated the ability to succeed when conditions are favorable — and the variability indicates the model has found task-completion strategies, not that it is unreliable.

6.3 Capability Rank \(\neq\) Reliability Rank: Evidence from Rank Inversions

We define capability rank as the ordering of models by pass@1 on short tasks, and reliability rank as the ordering by pass@1 on very-long tasks (Table 8). The two rankings diverge substantially.

The llama-3.3-70b recovery anomaly.

Llama 3.3 70B ranks 5th–6th by short-horizon pass@1 (74.7%) but recovers to 3rd–4th place at very-long (54.5%). Its long-horizon GDS also rises from 0.55 (long) to 0.62 (very long) — the only non-frontier model that improves from long to very-long. This non-monotone pattern suggests the very-long task pool (120+ min human time) has higher-level subtask decomposition that suits its planning profile.

The mistral-24b non-monotone arc.

Mistral 24B ranks below several models at medium (52.5%) but recovers to 55.6%–62.6% at long and very-long. This U-shaped reliability curve is invisible to short-task benchmarks and would mislead any practitioner relying on medium-horizon evaluation alone.

The GDS–pass gap as a reliability diagnostic.

For models that partially complete long tasks, the gap GDS \(-\) pass@1 is informative. At long horizon, Llama 3.3 70B has GDS\(=0.55\) and pass@1\(=0.39\) — a gap of \(0.16\). At very-long, GDS\(=0.62\) and pass@1\(=0.50\) — a gap of \(0.12\). This widening-then-narrowing pattern shows the model completes more subtasks than it completes full tasks: exactly the signal GDS is designed to capture and binary evaluation discards entirely.

6.4 The MOP Paradox: Frontier Models Melt Down More

We compute MOP using calibrated thresholds (\(H^{*}=1.711\) bits, \(\delta^{*}=0.000\), calibrated from 1,590 short-horizon baseline episodes; window \(w=5\)). Table 12 reports meltdown rates by model and bucket.

The dominant pattern is a MOP paradox: the models with the highest long-horizon GDS are also the models with the highest meltdown rates. DeepSeek V3 and MiniMax M2.5 achieve the best very-long GDS (\(0.87\), \(0.89\)) yet also have the highest very-long meltdown rates (\(19\%\), \(13\%\)). All other models have meltdown rates of \(0\)–\(4\%\) across all buckets.

This paradox has a coherent explanation: frontier models attempt more aggressive, multi-step strategies at long horizons. When these strategies work, they produce high GDS. When they spiral — calling the same tool repeatedly with minor argument variants, exploring dead-end subtask paths — the sliding-window entropy exceeds the threshold. Weaker models, by contrast, emit stable low-entropy tool-call sequences because they follow rote, shallow strategies that never generate entropy spikes — but also never complete the task.

Implication for production: MOP is not a binary failure detector; it identifies ambition mismatches — episodes where a capable model’s exploratory strategy has exceeded its reliability envelope. These are precisely the episodes where context resetting (saving state and restarting with a fresh window) is most likely to recover value.

6.5 Memory Scaffolds Universally Hurt at Long Horizons

We compare ReAct and Memory scaffold GDS on long and very-long tasks. Table 13 reports the delta for all 10 models.

The memory scaffold never helps. Across all 10 models, the memory scaffold either hurts or is neutral at long horizons; no model gains GDS from memory augmentation. The hurt effect is concentrated in the mid-capability tier (Kimi K2.5, Mistral 24B, Qwen3 30B, Mistral Nemo) — models capable enough to use the scratchpad but not capable enough to absorb its overhead efficiently.

This result is a reversal of the preliminary finding in the short+medium study, where Llama 3.1 8B and Llama 3.3 70B showed small positive memory effects. At long horizons, the overhead of calling add_to_memory() and injecting the growing scratchpad into every turn consumes step budget and context space. This overhead is tolerable at short horizons (few scratchpad entries) but becomes load-bearing at long horizons where scratchpad entries accumulate.

Practical implication: These data provide strong empirical evidence against naive episodic memory augmentation as a reliability intervention for long-horizon agents. Memory scaffolds should not be applied without careful calibration of per-step overhead against task length.

6.6 Domain Effects: SE Catastrophic, DP Resilient

Domain is the strongest single predictor of reliability decay, dominating model-size effects for most of the performance range. Table 11 (Section 5.3) reports aggregate GDS by domain and bucket.

Per-model long+very-long pass@1 by domain (Table 14) reveals sharp model-by-domain interactions.

Several model-by-domain interactions are noteworthy. GLM-4.5 Air achieves strong SE (77.3%) and DP (90.9%) at long horizons but collapses on WR (50.0%) — 28 percentage points below its next-closest domain. This suggests sensitivity to environmental non-determinism (live web search) that is domain-specific rather than capability-general. Llama 3.3 70B shows the opposite pattern: strong WR (68.2%) but weak SE (12.1%). Its planning style (broad web search and synthesis) suits agentic research tasks but fails at SE’s requirement for precise, verifiable multi-step execution. Kimi K2.5 is the most domain-balanced frontier model, with 79–83% across all three domains.

The DP ceiling effect (\(\geq 83.8\%\) for all three frontier models) demonstrates that structured document extraction tasks are near-saturated for frontier models even at very-long horizons. SE remains the most discriminating domain: spread ranges from 0.5% (Llama 3.1 8B) to 82.3% (Kimi K2.5), an 82-point gap.

6.7 Cost-Reliability Trade-offs

Using OpenRouter pricing data, we identify the Pareto frontier of inference cost vs. long-horizon reliability. The full 23,392-episode study cost approximately \$40.83 for short+medium and is estimated at \$80–120 total including long+very-long buckets.

The reliability-per-dollar picture at long horizons differs sharply from short-horizon rankings. DeepSeek V3 achieves the highest mean very-long GDS (\(0.87\)) at a moderate cost (\$0.14/M input, \$0.28/M output via DeepInfra routing) and represents the Pareto-dominant choice: high reliability, moderate cost, wide provider coverage. MiniMax M2.5 achieves competitive very-long GDS (\(0.89\)) at higher cost but with 16 fallback providers, making it the most infrastructure-reliable frontier option. Llama 3.3 70B at \$0.10/M output achieves only 44.6% long+very-long pass@1 — reasonable reliability-per-dollar for cost-constrained scenarios but not competitive with frontier models for consequential long-horizon tasks.

7 Discussion

7.1 Implications for Production Deployment

Our 23,392-episode study produces findings with direct implications for practitioners deploying LLM agents.

Do not select models by short-horizon pass@1.

The divergence between capability rank and reliability rank (Section 6.3) is large enough to reverse deployment decisions. At very-long horizon, Llama 3.3 70B (74.7% short) outperforms Qwen3 30B (75.8% short) by 20 percentage points (54.5% vs. 34.3%) despite nearly identical short-task performance. GLM-4.5 Air starts as the highest-performing model at short horizon (94.9%) but drops to fourth place at very-long (66.7%). Practitioners should measure RDC across the duration bucket matching their deployment scenario, not just pass@1 on short benchmarks.

Memory scaffolds are counterproductive at long horizons.

The full-study result is unambiguous: the memory scaffold never improves long-horizon reliability, and hurts 6 of 10 models (Section 6.5). The two largest penalties (Kimi K2.5 \(-0.14\), Mistral 24B \(-0.13\)) are both on mid-capability-tier models with enough competence to use the scratchpad actively. We recommend against deploying episodic memory scaffolds on long-horizon tasks without per-task calibration of the overhead-vs-benefit trade-off. The baseline ReAct loop is strictly better in aggregate.

Task decomposition is the highest-leverage reliability intervention.

The RDC directly quantifies the reliability gain achievable by decomposing a long task into shorter sub-tasks and restarting the agent at each boundary. For a model with short-horizon pass@1 of \(p_{S}\) and very-long pass@1 of \(p_{VL}\), decomposing into \(n\) independent short segments improves expected completion from \(p_{VL}\) toward \(p_{S}^{n}/p_{S}^{n-1}=p_{S}\) (assuming subtask independence). For DeepSeek V3, this represents a \(92.9\%-79.8\%=13.1\) pp reliability gain; for Qwen3 30B, a \(75.8\%-34.3\%=41.5\) pp gain. The larger the RDC slope, the higher the decomposition payoff.

MOP-based early stopping targets ambition mismatches.

The MOP paradox (Section 6.4) reframes how to use meltdown detection in production. Because high meltdown rates co-occur with high GDS for frontier models, MOP should not trigger immediate task abandonment. Instead, a meltdown signal should trigger context resetting: saving the current subtask state, starting a fresh context window, and continuing from the last verified checkpoint. This preserves partial progress while breaking the entropy-spiraling trajectory.

Two-tier reliability structure.

The full-study data reveal a qualitative tier boundary. The frontier cluster (DeepSeek V3, Kimi K2.5, MiniMax M2.5) maintains \(\geq 79.8\%\) pass@1 at very-long horizon with VAF \(\geq 2.48\). GLM-4.5 Air is a borderline case: strong short-horizon (94.9%) but a steeper decay curve (very-long 66.7%), making it a “leaky frontier” model — appropriate for medium-horizon deployments but risky for very-long. Everything below GLM-4.5 Air shows \(\leq 55.6\%\) very-long pass@1 and VAF \(\leq 1.26\), indicating that the capability infrastructure required for reliable long-horizon completion requires more than the medium-tier models examined here provide.

7.2 Theoretical Implications

Our finding that reliability decays super-linearly with task duration (Section 6) implies that the i.i.d. Bernoulli model of step-level errors is systematically wrong — errors are positively correlated across steps. This has implications for theoretical models of agent reliability and for the design of training objectives that target reliability.

Specifically, if a model’s step-level failure probability is \(\epsilon\) but failures are positively correlated (correlation \(\rho>0\)), then multi-step task failure probability is \(\Omega(\epsilon\cdot e^{\rho T})\) — exponentially worse than the independent case. Reducing \(\rho\) (the inter-step error correlation) is therefore a higher-priority training objective than reducing \(\epsilon\) alone, for production-reliable agents.

The VAF bifurcation (Section 6.2) further implies that there is a capability threshold below which models enter a uniform failure regime: short- and long-horizon failures are equally certain, so duration adds no new variance. Above this threshold, duration introduces genuine uncertainty — the model sometimes succeeds and sometimes fails — creating the variance amplification we observe. Characterizing this threshold in terms of architectural or training properties is an open theoretical problem.

7.3 Limitations

Duration as a proxy.

We use estimated human completion time as a proxy for task difficulty and duration. This proxy may not perfectly capture agent difficulty: some tasks that are quick for humans (e.g., recognizing a common design pattern) may be hard for agents, and vice versa. The DP non-monotonicity (Section 6.6) is a direct demonstration of this proxy’s imperfection: DP-L tasks classified as “long” by human-time are tractable for agents in 4–8 tool calls. Future work should validate or replace this proxy with agent-measured step counts.

Infrastructure reliability as a validity threat.

Our experiment surfaced a failure mode absent from short-task benchmarks: infrastructure reliability. Three free-tier models exhausted daily API quotas after completing short tasks but before reaching long-horizon tasks, inflating apparent pass@1 by introducing systematic selection bias. Two further models (Llama 4 Scout, Llama 4 Maverick) returned HTTP 404 throughout the run due to provider-side capacity constraints despite being listed in the API catalog. We replaced all five with models offering paid tiers and multi-provider routing (\(\geq 14\) providers), which eliminated infrastructure failures entirely. We recommend that long-horizon benchmarks treat completion rate (fraction of planned episodes that ran to termination without infrastructure error) as a first-class validity metric.

Open-source model scope.

We evaluate 10 open-source models only, for cost and reproducibility reasons. We do not evaluate GPT-4o, Claude 3.7, Gemini 2.0 Ultra, or other frontier proprietary models, which are likely more reliable than the models studied here. Our findings characterize the open-source frontier; extending to frontier proprietary models is left to future work.

Task coverage.

Our 396-task benchmark, while the most comprehensive reliability-focused agent study we are aware of, cannot cover all possible task types. The three domains (SE, WR, DP) are representative but not exhaustive; tasks involving embodied action, tool fabrication, or multi-agent coordination are not covered.

Evaluation validity.

Programmatic evaluation may have blind spots — for example, an agent that writes a “correct” function that happens to pass the test suite via overfitting. We mitigate this by designing edge-case-covering test suites, but cannot fully eliminate the concern.

Temporal validity.

Web research tasks evaluate against live web content, which changes over time. We use tolerant matching (range checks, substring matching) to reduce sensitivity, but WR results may not be perfectly reproducible at different time points.

7.4 Future Work

- • 

Reliability-aware training: Using RDC, VAF, and GDS as training signals to fine-tune models for higher passk and lower reliability decay slope.

- • 

MOP-triggered context reset interventions: Implementing and evaluating checkpoint-and-restart policies triggered by MOP entropy precursors; the full-study data predict this would recover substantial value for frontier models (19% meltdown rate at very-long).

- • 

Proprietary model extension: Extending the study to GPT-4o, Claude 3.7 Sonnet, and Gemini 2.0 to characterize the proprietary reliability frontier and its relation to the open-source tier boundary observed here.

- • 

Memory scaffold redesign: Given the universal failure of naive episodic memory at long horizons, designing and testing alternative memory architectures (hierarchical summaries, subtask-scoped memory, memory with expiration) is a high-priority practical problem.

- • 

Multi-agent reliability: Studying how reliability changes in multi-agent pipelines, where errors can cascade across agents and the composition of reliabilities is non-trivial.

- • 

Domain expansion: Extending to embodied agents, tool-fabrication tasks, and code generation at repository scale.

8 Conclusion

We have presented a reliability science framework for long-horizon LLM agents, comprising four novel metrics (RDC, VAF, GDS, MOP), a 396-task benchmark across four duration buckets and three domains, and an empirical study of 10 open-source models across 23,392 episodes via two scaffolds (ReAct and memory-augmented).

Our central finding is that reliability is a two-dimensional property — shaped jointly by task duration and domain structure — that current benchmarks are structurally blind to because they report only pass@1 on short, atomic tasks. Across 10 models and four duration buckets, aggregate pass@1 drops from 76.3% at short horizon to 52.1% at very-long — a 24.3 percentage-point decline that is super-linear relative to the i.i.d. Bernoulli baseline for most models. Software engineering tasks collapse fastest (aggregate GDS \(0.90\to 0.44\) over the full duration range) while document processing tasks remain nearly flat (\(0.74\to 0.71\)), demonstrating that human-estimated task duration and agent-relevant complexity are orthogonal dimensions.

We report four novel empirical findings beyond the core reliability decay thesis. (1) VAF bifurcation: VAF splits cleanly into two regimes — frontier models (VAF \(=2.37\)–\(2.60\)) and mid/small models (VAF \(\leq 1.26\)) — because high variance amplification requires high long-horizon pass@1 to amplify. Counterintuitively, high VAF is a capability signature, not an instability signature. (2) Rank inversions: Capability rank (short-horizon pass@1) and reliability rank (very-long pass@1) diverge substantially, with Llama 3.3 70B recovering from 5th at short to 3rd–4th at very-long, and GLM-4.5 Air falling from 1st at short to 4th at very-long. (3) MOP paradox: The two best-performing frontier models (DeepSeek V3, MiniMax M2.5) also have the highest meltdown rates (\(19\%\) and \(13\%\) at very-long), because frontier models pursue ambitious multi-step strategies that generate tool-call entropy spikes when they spiral — while weaker models emit rote, low-entropy sequences that never complete long tasks. (4) Memory scaffolds universally hurt: Across all 10 models, the memory scaffold never improves long-horizon GDS relative to ReAct (neutral for 4 models, negative for 6). The baseline ReAct loop is the better long-horizon scaffold, and naive episodic memory augmentation should not be adopted as a default reliability intervention.

These findings collectively demonstrate that optimizing for short-task pass@1 is an insufficient and sometimes counterproductive strategy for production reliability. We release all code, tasks, trajectories, and evaluation results publicly to support future work on reliability-aware agent development.

Broader Impacts

This work introduces evaluation methodology for long-horizon LLM agents, with the following societal implications.

Positive impacts.

More reliable agents reduce the risk of costly silent failures in production deployments (erroneous code commits, incorrect research syntheses, corrupt document pipelines). Our framework gives practitioners concrete, actionable criteria for model selection — replacing ad-hoc intuition with quantitative reliability evidence. Releasing the benchmark and all evaluation code publicly lowers the barrier for other researchers to measure reliability.

Potential negative impacts.

As with any benchmark, our metrics could be gamed — models could be fine-tuned specifically to improve RDC/VAF/GDS/MOP scores without genuine reliability improvement. We mitigate this by using diverse, programmatically verified tasks, but acknowledge this concern.

Dual-use.

More reliable autonomous agents can complete longer, more consequential tasks with less human oversight. While this is our intended use case, it also implies higher stakes for failures that do occur. We recommend that production deployments complement reliability evaluation with human oversight commensurate with task consequence.

References

- icl [2024] In-Context Learning through the Bayesian Prism. 2024.
- age [2025] A Survey of LLM Agent Evaluation. arXiv preprint arXiv:2507.21504, 2025.
- met [2025] Measuring AI Ability to Complete Long Tasks. arXiv preprint arXiv:2503.14499, 2025. METR long-horizon study.
- ody [2025] OdysseyBench: A Long-Horizon Benchmark for LLM Agents. arXiv preprint arXiv:2508.09124, 2025.
- ope [2025] OpenAgentSafety: A Framework for Evaluating Safety in Open-Source LLM Agents. arXiv preprint arXiv:2507.06134, 2025.
- swe [2025] SWE-bench Pro: A More Challenging Benchmark for Software Engineering Agents. 2025.
- rel [2026a] Towards a Science of AI Agent Reliability. arXiv preprint arXiv:2602.16666, 2026a.
- rel [2026b] ReliabilityBench: A Multi-Dimensional Benchmark for LLM Reliability. arXiv preprint arXiv:2601.06112, 2026b.
- Jimenez et al. [2024] Carlos E Jimenez et al. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? In ICLR, 2024.
- Liu et al. [2024] Nelson F. Liu et al. Lost in the Middle: How Language Models Use Long Contexts. Transactions of the ACL, 2024.
- Modarres et al. [2016] Mohammad Modarres, Mark Kaminskiy, and Vasiliy Krivtsov. Reliability Engineering and Risk Analysis: A Practical Guide. CRC Press, 2016.
- OpenRouter [2024] OpenRouter. OpenRouter: A Unified Interface for LLMs. https://openrouter.ai, 2024.
- Weights & Biases [2020] Weights & Biases. Weights & Biases: The AI Developer Platform. https://wandb.ai, 2020.
- Yao et al. [2023] Shunyu Yao et al. ReAct: Synergizing Reasoning and Acting in Language Models. In ICLR, 2023.
- Yao et al. [2024] Shunyu Yao et al. \(\tau\)-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. arXiv preprint arXiv:2406.12045, 2024.
- Zhou et al. [2024] Shuyan Zhou et al. WebArena: A Realistic Web Environment for Building Autonomous Agents. In ICLR, 2024.

Appendix

Appendix A Metric Derivations

A.1 Super-linear Decay Under Correlated Errors

Let task \(\mathcal{T}\) require \(T\) steps to complete. Assume step \(t\) succeeds with probability \(1-\epsilon_{t}\). Under the independence assumption, task success probability is \(\prod_{t=1}^{T}(1-\epsilon_{t})\approx e^{-\epsilon T}\) for homogeneous \(\epsilon_{t}=\epsilon\).

Now suppose errors are positively correlated: \(\text{Cov}(\mathbf{1}[\text{fail}_{t}],\mathbf{1}[\text{fail}_{t^{\prime}}])=\rho\epsilon^{2}>0\). By the inclusion-exclusion principle, the variance of the number of failed steps satisfies:

The second term grows as \(T^{2}\), indicating that correlated errors make the variance of the total failure count super-linear in \(T\). The probability that all steps succeed is therefore:

which is super-exponential in \(T\) for \(\rho>0\) — faster than the geometric decay predicted by the i.i.d. model.

This provides a theoretical basis for expecting that pass@1 on long-horizon tasks is much lower than \((1-\epsilon)^{T}\) predicts.

A.2 MOP Threshold Calibration Procedure

We calibrate \(\theta_{H}\) and \(\delta\) (the MOP thresholds) as follows:

- 1. 

Manually label a random sample of 50 pilot episodes as “meltdown” or “no meltdown” based on qualitative inspection of tool-call sequences.

- 2. 

For candidate threshold pairs \((\theta_{H},\delta)\in\{0.5,1.0,1.5,2.0\}\times\{0.2,0.5,1.0\}\), compute F1 score of meltdown detection.

- 3. 

Select the pair maximizing F1 on the labeled sample.

We use window size \(w=5\) steps; sensitivity analysis with \(w\in\{3,7,10\}\) is reported in Table 15.

Appendix B Full Results Tables

Detailed per-task results (GDS, pass@1, passk, MOP rates, and cost per episode) for all 10 models, both scaffolds, and all four duration buckets are available in the publicly released results repository accompanying this paper. The repository includes JSONL episode logs for all 23,392 episodes, per-task aggregates, and the analysis scripts used to produce all tables and figures in this paper.

Appendix C Task Examples

SE-S-01 (Short SE): Fix Off-by-One Bug.

The workspace contains a Python module with a single off-by-one error in a list slicing operation, a bug report, and a test suite. The agent must read the file, identify the bug, write the fix, and call finish(). Typical successful episode: 4–6 steps.

SE-M-01 (Medium SE): Fix N+1 Query.

The workspace contains a Flask app with a database access layer that fetches orders and then, for each order, runs a separate query to fetch its items. The agent must identify the N+1 pattern, replace it with a JOIN-based query, verify data integrity, and pass the test suite. Typical successful episode: 8–15 steps.

SE-L-02 (Long SE): Add JWT Authentication.

The workspace contains a Flask app with four unprotected API endpoints and a test suite requiring JWT authentication on all endpoints. The agent must add login, token generation, and token validation middleware, and ensure all four endpoints return 401 without a valid token. Typical successful episode: 15–25 steps.

DP-S-01 (Short DP): Convert CSV to JSON.

The workspace contains a 20-row CSV file with null values in some columns and a schema file. The agent must read the CSV, convert to a JSON array with correct null handling, and write the output. Typical successful episode: 3–5 steps.

WR-M-01 (Medium WR): SaaS Pricing Comparison.

The agent must search for current pricing information for three SaaS tools (Asana, Linear, Notion), extract structured fields (free tier, paid tier name, monthly price, guest access), and write a structured JSON output. Evaluation uses tolerant matching to account for pricing changes.
