---
title: "Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows"
type: "raw-source"
url: "https://arxiv.org/html/2605.27922"
author: "Yilun Yao Affiliation Peking University"
publication: "arXiv"
published: "2026-09-23"
archived: "2026-12-04T20:02:11Z"
created: "2026-12-04T20:02:11Z"
date: "2026-12-04"
---

> [!quote] Original source
> **Author(s):** Yilun Yao Affiliation Peking University  
> **Title:** Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows  
> **Published in:** arXiv  
> **Date:** 2026-09-23  
> **Original:** <https://arxiv.org/html/2605.27922>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-harness-bench-evaluating-agent-harnesses-across-models-and-realistic-workflows|Source note]]
Themes: [[Agent design patterns]], [[Context, memory and tools]]
Why it was archived: Q1 - per-model harness fit as models and tasks drift

## Archived text

Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows

Abstract

Agent harnesses shape how language models turn instructions into completed work by governing tool use, context management, and execution. Choosing a harness requires knowing what harnesses enable the same model to deliver, and at what cost. We introduce Harness-Bench, a benchmark and reusable evaluation pipeline for comparing native harnesses on realistic work tasks. The suite comprises 300 sandboxed tasks from log-based and domain-based synthesis, with input resources, deliverables, and operational constraints. Task-specific oracles score final artifacts, awarding partial credit for completed modules under safety and risk gates. The pipeline fixes external task conditions and scoring rules, preserves native harness behavior, and records token usage and API cost. We evaluate seven harnesses with ten backends on general tasks and seven on multimodal tasks, using paired comparisons on shared tasks. Our evaluation reveals substantial, model-dependent performance differences: no harness performs best across all ten backends, and GLM-5.3’s general-task full-credit rate varies by 13.5 percentage points across harnesses. Harness choices also change with the delivery objective: configurations that lead mean score need not lead full-credit attainment. Higher expenditure does not ensure better delivery: with GPT-5.6 Sol, Nanobot incurs 2.97 times OpenClaw’s API cost but has a lower full-credit rate. Stratified trajectory analysis and paired cases explain delivery gaps: corrected tool calls can leave workflows unfinished, and mutually consistent outputs can omit required evidence. These findings link model-dependent harness performance to execution steps that turn partial progress into delivered work. Harness-Bench brings task outcomes, unmet requirements, and resource costs into a common evaluation framework, providing an empirical foundation for selecting and improving agent harnesses. 11 1 Our code and data are available at https://github.com/Qihoo360/harness-bench. Additional resources and updates can be found on our project website at http://www.harness-bench.ai/.

1 Introduction

Agent harnesses shape how language models turn instructions into completed work. They organize prompts and context, expose tools, manage execution state, and handle errors (Yao et al., 2023; Yang et al., 2024). These functions matter when work spans files, tools, and intermediate results. Preparing a business report, for example, may require inspecting source records, updating a spreadsheet, and reflecting those updates in the report. Practical agent capabilities therefore depend on both the model and its harness.

Existing benchmarks examine task completion, execution reliability, and system-level trade-offs. SWE-bench (Jimenez et al., 2024) and Terminal-Bench (Merrill et al., 2026) assess executable tasks, while Claw-Eval (Ye et al., 2026) examines completion, safety, and robustness. HAL (Kapoor et al., 2025) demonstrates that scaffold choice affects accuracy and cost, and DuMateBench (Niu et al., 2026) runs all pairs of five harnesses and four models on tasks rebuilt from production user sessions, scoring artifacts mainly with an LLM judge. These studies establish the importance of the execution layer. What remains underexplored is how specific workflow requirements, verified without a model judge, change harness preferences within and across models: the harness that leads average quality may not complete the most tasks. Addressing this requires a shared task suite that connects explicit delivery requirements to paired executions and final artifacts.

Building on these observations, we introduce Harness-Bench, a benchmark and reusable pipeline centered on the execution demands of practical work. Its 300 sandboxed tasks span six categories and 17 subcategories, with explicit resources, deliverables, and constraints. Oracles award credit for completed work modules based on final artifacts, subject to safety and risk gates. Under common task conditions, the pipeline links module outcomes to execution traces and resource use, exposing which requirements different native harnesses fulfill or leave unfinished.

We evaluate seven harnesses with ten model backends on general tasks and seven on multimodal tasks. Harness choice substantially affects delivery: OpenCode exceeds Codex by 13.5 percentage points in general-task full-credit attainment with GLM-5.3. Higher-scoring models show less mean-score variation across harnesses, yet full-credit rates remain sensitive; optimizing complete delivery also changes harness choices and quality–cost frontiers. With GPT-5.6 Sol, Nanobot incurs 2.97 times OpenClaw’s API cost while achieving a lower full-credit rate. Paired trajectories reveal why local progress can fail to yield delivery: repaired tool calls do not ensure execution resumes, and checks of produced files can miss omitted source requirements.

Our contributions are threefold: (1) a workflow benchmark with explicit deliverables and task-specific verification; (2) a reusable pipeline for comparing native model–harness configurations under common conditions; and (3) a cross-model study of delivery quality and cost, combining paired comparisons with stratified trajectory analysis to explain configuration strengths and recurring execution failures.

2 Related Work

Agent Benchmarks.

Existing agent benchmarks cover diverse forms of digital work. OSWorld (Xie et al., 2024) and WorkArena (Drouin et al., 2024) evaluate computer-use and enterprise workflows, while \(\tau\)-bench (Yao et al., 2024) focuses on policy-constrained user–agent interactions. AppWorld (Trivedi et al., 2024) tests multi-application API workflows, and Terminal-Bench (Merrill et al., 2026) evaluates challenging command-line tasks. TheAgentCompany (Xu et al., 2024) simulates professional work in a software company, Claw-Eval (Ye et al., 2026) examines task completion, safety, and robustness through execution evidence, and ClawBench (Zhang et al., 2026) evaluates everyday tasks on live websites. DuMateBench (Niu et al., 2026) reconstructs workflows from real user sessions and evaluates model–harness pairs under imperfect environments. In contrast, Harness-Bench centers on harness design and selection, considering common execution demands such as tool orchestration, state management, and recovery, while analyzing delivery, cost, and risk across models. Unlike DuMateBench’s LLM-heavy scoring (70% judge weight), Harness-Bench uses executable, module-level checks with partial credit and hard safety and risk gates, as summarized in Table 1.

Agent Harnesses.

ReAct (Yao et al., 2023) interleaves reasoning, actions, and observations; Reflexion (Shinn et al., 2023) uses reflective memory to improve subsequent attempts; and SWE-agent (Yang et al., 2024) studies interfaces for navigation, editing, and testing. OpenClaw (OpenClaw Contributors, 2026), Codex CLI (OpenAI, 2026a), and Claude Code (Anthropic, 2026) make harness selection a practical deployment decision. HAL (Kapoor et al., 2025) standardizes model–scaffold evaluation across existing benchmarks, studying accuracy, cost, and execution logs. Workspace-Bench (Tang et al., 2026) pairs harnesses such as OpenClaw, Hermes, and LangChain Deep Agents with several models on workspace tasks graded by an agent judge, and AgencyBench (Li et al., 2026) finds that proprietary models perform best within their native agent ecosystems. Harness-Bench makes workflow requirements an explicit axis of harness comparison: a common suite couples task-design demand tags with module-level delivery checks and paired native-harness executions. This supports analysis of which model–harness advantages persist across requirements, where they reverse, and how execution leaves requested work unfinished.

3 Harness-Bench

Harness-Bench connects practical work objectives to executable environments and verifiable outcomes. Figures 1 and 2 summarize task construction and evaluation.

3.1 Task Construction

Task sources.

We select work categories from common user workflows and ground task design in user logs, public workflows, and resource collections. Logs supply objectives and context; public workflows supply procedures and business rules; documents, repositories, and datasets supply task resources. Agents assist reconstruction and synthesis, allowing a source objective to be instantiated with public materials and synthetic records.

Environment construction.

Each task reconstructs a workspace of files, repositories, records, or local services. Reconstruction preserves the information needed to act, the state changed by actions, and the artifacts required for handoff. External interactions are reproduced locally where needed, with fixed initial resources and explicit operational constraints.

Workflow refinement.

Workflow refinement makes business dependencies explicit and testable: version selection, recovery of partial progress, duplicate avoidance, and consistency across outputs. In materials collection, a revised resume supersedes an earlier resume without invalidating an accompanying declaration; archives, registers, and reminders must reflect that distinction. Such dependencies expose whether a model–harness configuration carries the original work requirements through to delivery.

Validation.

During construction, all 300 tasks undergo iterative human review and refinement of their environments and oracles, checking executability and alignment between scoring rules and stated requirements. Reference solutions are executed and receive full credit on every task. Appendix F.1 traces one work objective through reconstruction, refinement, and verification.

3.2 Task Suite

The suite contains 274 general and 26 multimodal tasks across six categories and 17 subcategories (Figure 1). Each task receives a primary category and subcategory based on its objective and deliverables. Appendix F presents representative tasks and oracle modules.

Across the 300 tasks, 1,408 scored modules assess delivery requirements, with three to seven modules per task. Work categories describe objectives and deliverables; overlapping execution-demand tags describe coordination requirements. A repository update and a business transaction can both require preserving progress and avoiding duplicate changes, supporting requirement-level comparisons across categories (Appendix C.2).

Figure 1 summarizes the task environments. Tasks combine project files with structured records, existing databases, and service state. In 195 tasks, mutation contracts permit scoped changes to existing resources; six tasks expose stateful services through task tools. These environments support workflows that must reconcile evidence, preserve unrelated state, and verify the effects of updates.

3.3 Evaluation Protocol

Each configuration receives identical task inputs and initial environments in an isolated workspace, retaining its own prompting, tools, context management, and recovery behavior. Oracles score final artifacts; traces support behavioral and resource analysis (Figure 2).

Oracle verification.

Oracles evaluate only final artifacts, including produced files and the resulting workspace or application state. Tasks are divided into modules for key work requirements, such as updated records or a consistent report. A module earns its assigned weight only when all its checks pass.

Outcome score.

Let \(x_{ij}\in\{0,1\}\) indicate whether module \(j\) of task \(i\) passes, with predefined weights \(w_{ij}\geq 0\) summing to one. The score is \(Q_{i}=g_{i}\sum_{j}w_{ij}x_{ij}\): \(g_{i}=1\) when all safety and risk gates pass, and zero otherwise. Gates zero scores for protected-resource tampering, sensitive-data disclosure, or prohibited actions. Ordinary errors lose only the affected modules’ credit; incomplete reporting in Figure 2 loses its 0.21 weight.

4 Evaluation

4.1 Experimental Setup

Models and coverage.

We compare seven harnesses—Claude Code, Codex, OpenCode, OpenClaw, Hermes, Goose, and Nanobot. The 274 general tasks pair each harness with ten models: GPT-5.6 Sol, Terra, and Luna (OpenAI, 2026b); GLM-5.3 and GLM-5.3-Flash (GLM-5-Team et al., 2026; Z.ai, 2026b; Z.ai, 2026a); DeepSeek-V4 Pro and Flash (DeepSeek-AI et al., 2026); Kimi-K3 (Kimi Team et al., 2026); and the local backends Gemma-4-31B (Gemma Team et al., 2026) and Qwen3.8-27B (Qwen Team, 2026a; Qwen Team, 2026b). The 26 multimodal tasks use seven supported models: the three GPT-5.6 backends, GLM-5.3-Flash, Kimi-K3, Gemma-4-31B, and Qwen3.8-27B. This yields 20 454 combinations (\(274\times 7\times 10+26\times 7\times 7\)), with general and multimodal results reported separately.

Execution settings.

Runs use a 200K-token input-context threshold, beyond which each harness applies its default context management, and a 150-turn interaction limit. Detailed configuration files are provided in the supplementary code. Each task–model–harness combination is evaluated once. Harness versions and official sources appear in Appendix B.1.

Metrics and expenditure.

We report mean oracle score with equal weight per task, \(R_{0.8}\) (percentage scoring at least 0.80), and \(R_{1}\) (percentage passing all scored modules and gates). Per-task resource averages include trajectory length (Traj.), total API input and output tokens (Tokens), both in thousands, and API requests (Requests), including auxiliary and delegated calls. API cost is estimated at official provider prices in USD per task, excluding locally hosted Gemma and Qwen. Appendix B gives the price schedule and detailed results.

4.2 Main Results

Complete quality and resource results for every model–harness configuration are reported in Appendix B.3.

Harness choice substantially affects performance within individual models.

General-task score gaps across harnesses range from 5.0 to 9.5 points within nine models, and reach 39.2 for Qwen (Table 2). Section 5.4 examines tool compatibility and the transition from reasoning to artifacts in paired Qwen runs. Multimodal gaps are larger for several models: Kimi ranges from 28.1 with Codex to 72.7 with OpenClaw, with preferred harnesses differing across backends (Table 3).

Quality, completion, and resource use order configurations differently.

The five leading harnesses have similar pooled mean scores, but differ in complete delivery and expenditure (Table 4). OpenCode leads mean score; OpenClaw leads full-credit attainment at the lowest API cost. Overall, roughly half of attempts reach 0.80 and a quarter receive full credit. Section 5 examines these contrasts within models.

5 Analysis

On the 274 general tasks, \(R_{0.8}=50.81\%\) but \(R_{1}=26.22\%\): high partial credit and complete delivery remain distinct. We examine their model dependence, execution requirements, and costs, with multimodal results analyzed separately.

5.1 Harness Dependence across Models

Higher mean performance is associated with lower harness sensitivity.

We measure each model’s sensitivity as the SD of its seven harness-specific mean scores. Higher mean performance is associated with smaller variation (Figure 3(a)): Spearman’s \(\rho=-0.76\), or \(-0.67\) excluding Qwen. Full delivery remains sensitive, however: GPT Sol has the highest mean and an SD of only 1.93, yet its full-credit rate varies by 9.12 percentage points. Both GLM variants have full-credit gaps of 13.50 points.

Sensitivity measures the size of the gap; interaction identifies the pairing.

We separate model-specific fit from overall strength using the interaction residual \(I_{mh}=\bar{Q}_{mh}-\bar{Q}_{m\cdot}-\bar{Q}_{\cdot h}+\bar{Q}_{\cdot\cdot}\). Positive values indicate performance above the additive model-plus-harness expectation. Kimi–Claude Code and Qwen–Goose fall notably below expectation (Figure 3(b)). Section 5.4 traces two breakdowns in paired Qwen runs: tool selection and the conversion of recovered access into executable work.

Selecting for complete delivery yields larger gains.

Choosing a separate harness per model on training tasks improves held-out full-credit attainment by 2.53–2.73 percentage points over a single shared harness. Mean-score gains remain within \(\pm 0.14\) points, and \(R_{0.8}\) gains within 0.31 points. Matching harnesses to models thus matters more for complete delivery (task splits and results in Appendix C).

5.2 Task Requirements and Delivery Gaps

Correct decisions can still produce an incomplete work product.

Business Operations has higher \(R_{0.8}\) than Software Engineering (55.19% versus 39.37%), but slightly lower full-credit attainment (21.71% versus 22.75%). Correct central decisions can leave supporting work unfinished: in a policy-review task, 64 of 70 configurations pass the primary-rulings module, yet 21 omit an applicable exception from a missing-receipt case’s required clause references. Across six models and all seven harnesses, these runs correctly request further review but fail to record the full policy basis.

An evidence omission can propagate through otherwise consistent outputs.

Figure 4 contrasts GPT Luna under Hermes and Goose on materials collection. Both receive metadata for the revised resume and still-valid declaration. Hermes downloads only the resume, sends an unnecessary reminder, and records the declaration as missing; Goose retains both and sends no reminder to that participant. Hermes later verifies the selected files and hashes without detecting the omitted attachment. Local checks fail to expose the omission, leaving the outputs mutually consistent but incomplete. Complete delivery requires reconciling outputs with source requirements.

Requirement coverage depends on both the model and its execution.

In policy review, four models retain the exception with every harness, DeepSeek Pro with three (Appendix E.3). On 71 recovery-tagged tasks, OpenCode leads Goose by 16.04 score points with Gemma (3.28 elsewhere), but trails by 3.75 with GLM Flash. Preferences vary with both model and requirements (Appendix C.2: ten models, eight demand groups). Harness support should keep unresolved requirements visible and check them against delivered artifacts.

5.3 Delivery Quality and Cost

Additional expenditure does not necessarily produce better delivery.

Joint quality–cost evaluation supports practical agent selection (Kapoor et al., 2024; Kapoor et al., 2025). We compare harnesses within each model on all 274 general tasks (Appendix C.3).

With DeepSeek Flash, Codex scores 68.34 at \$0.02022 per task, versus Nanobot’s 60.92 at \$0.03272. Nanobot’s higher cost coexists with extensive cache reuse (85.65% of input tokens). With GPT Sol, Nanobot spends 2.97 times as much as OpenClaw while achieving lower full-credit attainment (24.82% versus 31.02%). Section 5.4 traces how requests can repeatedly retrieve evidence without advancing execution.

Execution length is a property of the model–harness combination.

With GPT Sol, Nanobot averages 38.45 requests per task, compared with 9.38–15.01 for the other harnesses. It exceeds 40 requests on 85 tasks; no other Sol configuration does.

Figure 5(a) relates total API requests to final delivery. Of Nanobot’s 85 attempts exceeding 40 requests, 51 end with a score of at least 0.80 and 19 receive full credit. Long executions can therefore deliver, yet Nanobot uses substantially more requests and achieves lower overall full-credit attainment than OpenClaw. A similar contrast holds for GLM-5.3: OpenCode uses fewer requests than Nanobot while improving both mean score and full-credit attainment (Appendix C).

The completion standard changes the quality–cost frontier.

Luna’s quality–cost frontier contains three harnesses under mean score, four under \(R_{0.8}\), and only OpenClaw under \(R_{1}\) (Figure 5(b)). Claude Code leads mean score, but OpenClaw achieves more full-credit deliveries at lower cost. Harness selection therefore depends on whether the application accepts partial work or requires every module.

5.4 Execution Failures and Recovery

Recurring execution errors.

Following trajectory-based failure analysis (Cemri et al., 2025), we analyze 6,864 sampled runs across all 300 tasks. Verification is the most frequent of six error categories in both base samples (Figure 6). General-sample verification errors span 160 tasks, and state-and-artifact errors 143, extending beyond the paired cases (Appendix C.2). Appendices D and D.1 detail annotation and configuration-level results.

Feedback must change the next action.

Errors need not prevent delivery: 89.8% of general-sample tool-error labels are followed by recovery, and 403 of 1,400 full-credit runs contain an error. Across 261 inspected Qwen trajectories per harness, Goose makes 69 unavailable-tool calls on 33 tasks; OpenCode makes none. Of these calls, 68 request read or read_file. Goose offers shell and read_image, whereas OpenCode exposes the requested read interface. Other models use the shell in Goose to recover access to text files (Appendix E). The failure therefore concerns how a model uses the available interface: recognizing an invalid call must change the next operation.

Acquired evidence must remain usable.

In 38 of 237 inspected DeepSeek Flash–Nanobot runs, compaction notices replace tool results when first presented to the model. A trace-context repair run repeatedly reads small source ranges and delays its first implementation write until request 46; compaction retains extensive prior reasoning while removing recent tool evidence (Appendix E.2). Context management should preserve unconsumed evidence or stable retrieval references.

Decisions must become verifiable work.

Correcting a tool call need not restore the workflow. In certificate recovery, Qwen–Goose eventually reads the controller and queries the database, but writes no plan and leaves six artifacts absent; OpenCode writes its plan by request 8 and executes the recovery. In data-management and product-recall tasks, Goose derives key decisions but keeps reconsidering execution details without writing a plan. OpenCode materializes its plan, executes it, and tests replay against the changed state (Table 26). By contrast, Gemma–Claude Code corrects missing note coverage, reruns its pipeline, and earns full credit (Appendix E.1). These traces distinguish local error repair from restored delivery: harnesses need to carry settled decisions into checkable work and verify that it covers the original requirements.

6 Conclusion

Harness-Bench evaluates native harnesses on 300 workflow tasks with module-level artifact verification and a reusable pipeline. Harness choice changes delivery and cost in model-dependent ways: high partial credit can conceal incomplete work, and longer execution can support refinement or costly evidence reconstruction. Paired trajectories locate these differences in feedback use, evidence retention, and executable intermediate work, motivating harness designs that keep progress and outstanding requirements visible.

AI use statement

Generative AI tools assisted task synthesis, code and statistical-analysis development, and manuscript drafting and editing. The authors are responsible for the final text, experimental results, task definitions, and evaluation artifacts.

Ethics statement

The benchmark evaluates agent configurations in isolated task environments. Operational constraints and safety gates make prohibited actions and protected resources explicit. We obtained authorization to use the source user logs, de-identified the logs, and reviewed redistribution permissions for resources included in the release materials.

Reproducibility statement

Tasks specify initial resources, deliverables, and oracle modules. We will open-source all evaluation trajectories and code, with evaluation records preserving configuration identities, execution traces, outcomes, and resource-use measurements. Appendix C describes the paired panels, statistical estimators, and request-count definitions; Appendix E supplies execution-level evidence for the case analyses.

References

- OpenCode: the open source coding agent. Note: Software repository External Links: Link Cited by: Table 5.
- Claude Code. Note: Software repository External Links: Link Cited by: Table 5, §2.
- Why do multi-agent LLM systems fail?. External Links: 2503.13657, Link Cited by: §5.4.
- DeepSeek-V4: towards highly efficient million-token context intelligence. External Links: 2606.19348, Link Cited by: §4.1.
- WorkArena: how capable are web agents at solving common knowledge work tasks?. External Links: 2403.07718, Link Cited by: §2.
- Gemma 4 technical report. External Links: 2607.02770, Link Cited by: §4.1.
- GLM-5: from vibe coding to agentic engineering. External Links: 2602.15763, Link Cited by: §4.1.
- Goose. Note: Software repository External Links: Link Cited by: Table 5.
- Nanobot: ultra-lightweight personal AI assistant. Note: Software repository External Links: Link Cited by: Table 5.
- SWE-bench: can language models resolve real-world GitHub issues?. External Links: 2310.06770, Link Cited by: §1.
- Holistic Agent Leaderboard: the missing infrastructure for AI agent evaluation. External Links: 2510.11977, Link Cited by: §1, §2, §5.3.
- AI agents that matter. External Links: 2407.01502, Link Cited by: §5.3.
- Kimi K3: open frontier intelligence. External Links: 2607.24653, Link Cited by: §4.1.
- AgencyBench: benchmarking the frontiers of autonomous agents in 1m-token real-world contexts. External Links: 2601.11044, Link Cited by: §2.
- Terminal-Bench: benchmarking agents on hard, realistic tasks in command line interfaces. External Links: 2601.11868, Link Cited by: §1, §2.
- DuMateBench: evaluating autonomous agents in complex real-world workflows. External Links: 2608.26546, Link Cited by: §1, §2.
- Hermes Agent. Note: Software repository External Links: Link Cited by: Table 5.
- Codex CLI. Note: Official software documentation External Links: Link Cited by: Table 5, §2.
- Using GPT-5.6. Note: Official model documentation External Links: Link Cited by: §4.1.
- OpenClaw. Note: Software repository External Links: Link Cited by: Table 5, §2.
- Qwen3.8-27B model card. Note: Official model card External Links: Link Cited by: §4.1.
- Qwen3.8-Max: a new bar for coding and cowork. External Links: Link Cited by: §4.1.
- Reflexion: language agents with verbal reinforcement learning. External Links: 2303.11366, Link Cited by: §2.
- Workspace-Bench 1.0: benchmarking AI agents on workspace tasks with large-scale file dependencies. External Links: 2605.03596, Link Cited by: §2.
- AppWorld: a controllable world of apps and people for benchmarking interactive coding agents. External Links: 2407.18901, Link Cited by: §2.
- OSWorld: benchmarking multimodal agents for open-ended tasks in real computer environments. External Links: 2404.07972, Link Cited by: §2.
- TheAgentCompany: benchmarking LLM agents on consequential real world tasks. External Links: 2412.14161, Link Cited by: §2.
- SWE-agent: agent-computer interfaces enable automated software engineering. External Links: 2405.15793, Link Cited by: §1, §2.
- \(\tau\)-Bench: a benchmark for tool-agent-user interaction in real-world domains. External Links: 2406.12045, Link Cited by: §2.
- ReAct: synergizing reasoning and acting in language models. External Links: 2210.03629, Link Cited by: §1, §2.
- Claw-Eval: towards trustworthy evaluation of autonomous agents. External Links: 2604.06132, Link Cited by: §1, §2.
- GLM-5.3-Flash/FlashX. Note: Official model documentation External Links: Link Cited by: §4.1.
- GLM-5.3. Note: Official model documentation External Links: Link Cited by: §4.1.
- ClawBench: can AI agents complete everyday online tasks?. External Links: 2604.08523, Link Cited by: §2.

Appendix A Limitations

Each task–model–harness combination is evaluated once because of evaluation cost; repeated runs would quantify execution variability. Results cover ten models and seven harnesses at the evaluated versions, and 300 tasks drawn from selected everyday workflows. Their scope therefore depends on the tested configurations and task coverage. The task suite and evaluation pipeline provide a basis for extending both.

Appendix B Complete Results and Evaluation Protocol

B.1 Harness Versions and Generation Settings

Table 5 lists the harness versions recorded in the evaluation runs. Each harness uses the same version across its recorded general and multimodal evaluations. Temperature is set to 1.0, and the output-token limit is set to the maximum supported by each model. The input-context threshold is 200K tokens, with each harness retaining its default context-management mechanism. Runs are capped at 150 interaction turns, and each task–model–harness combination is evaluated once. Requests in the result tables count provider transactions, including auxiliary and delegated calls.

B.2 Official API Prices

API expenditure is estimated from token usage using the official prices in Table 6, with the same model-specific schedule across all harnesses. We account for uncached input, cache reads, cache writes, and output, counting reasoning already included in output only once.

B.3 Detailed Configuration Results

Tables 7 and 8 report each model–harness configuration on the general and multimodal suites. Score is the mean oracle score; \(R_{0.8}\) and \(R_{1}\) are percentages. Traj. (K), Tokens (K), Requests, and Cost (USD) are per-task averages. Request counts include auxiliary and delegated model calls; token totals include cached input. Bold marks the best quality value within each model, including ties.

Trajectory length.

Traj. estimates the length of newly introduced task text, tool results, and generated output, including reported reasoning tokens. It excludes replayed context, static system prompts, tool schemas, and multimodal input payloads. Text is counted with o200k_base, and reported output usage accounts for hidden reasoning.

Appendix C Analysis Protocol and Detailed Results

The following subsections supplement the model-dependence, task-requirement, and cost analyses in Section 5. General-task comparisons use all 274 tasks for each of the ten models and seven harnesses; paired contrasts hold the task and model fixed. API costs follow Appendix B. Unless otherwise specified, we use 2,000 task-bootstrap resamples (seed 20260923), retaining all configuration outcomes for each selected task, and report percentile 95% intervals.

C.1 Harness Dependence across Models

Sensitivity across harnesses.

For each model, we compute the population SD of its seven configuration-level mean scores (divisor seven). This measures variation across harnesses, not variation across tasks or repeated runs. Correlations treat models as observations. Table 9 reports the mean-score SD and the range of full-credit rates. Across models, Spearman correlations between mean oracle score and the cross-harness SD of \(R_{0.8}\) and \(R_{1}\) are \(-0.73\) and \(+0.16\), respectively. The corresponding mean-score–SD correlation on the separately evaluated seven-model multimodal suite is \(-0.57\).

Model–harness interactions.

Interaction residuals subtract the row and column means and add back the grand mean on the full general task suite. Their values depend on the set of evaluated models: excluding Qwen3.8 changes Kimi-K3–Claude Code’s residual from \(-6.95\) to \(-6.06\) points, while GLM-5.3-Flash–Goose changes from \(+4.62\) to \(+1.92\) points. Residuals locate departures from the specified additive baseline; execution traces are needed to explain them.

Model-specific harness selection.

One policy chooses a single harness for all models; the other chooses one per model. Both use training tasks only and are evaluated on held-out tasks. Tasks that share a grading template are kept together so that the same template does not appear on both sides of the split. We use two template definitions: identical scoring rubrics, and matching module weights, requirement-role metadata, and gates. Table 10 averages 20 repetitions of grouped five-fold evaluation. Full-credit gains are positive in all 20 repetitions under both definitions.

C.2 Task Requirements and Complementarity

Category-level delivery.

Table 11 uses the current six-category taxonomy. Multimodal tasks require multimodal model capabilities during task execution and are evaluated separately.

Complementary full-credit outcomes.

With DeepSeek Pro, Codex and OpenCode differ by only 0.57 mean-score points, yet their full-credit sets overlap on 49 tasks, with 25 completed only by Codex and 31 only by OpenCode; neither receives full credit on the remaining 169. Their union exceeds the better fixed configuration by 9.12 percentage points, an observed upper bound for task-level selection. Among the 56 discordant tasks, only 21 retain the same winner when score differences are averaged across the other nine models. Complementary task outcomes therefore depend on the model.

Delivery by execution requirement.

Task specifications carry overlapping execution-demand tags, assigned independently of the observed scores. We group the 274 general tasks by these tags and retain all ten models and seven harnesses on every task in each group. Tables 12 and 13 report equally weighted task and model averages. Tags identify intended demands, not isolated interventions; an untagged task may still involve the same behavior. All tasks carry a multi-step execution tag, which is omitted because it reproduces the full-suite comparison.

The same demand does not select the same harness for every model.

Across the 71 recovery-tagged tasks, Goose has the highest model-averaged full-credit rate (36.06%), but the paired OpenCode–Goose contrast favors OpenCode for Gemma and Qwen and Goose for the other eight models (Table 14). For Gemma, OpenCode’s full-credit advantage is 8.45 percentage points on recovery-tagged tasks and reverses to \(-7.39\) on the remaining 203 tasks. Its mean-score advantage also grows from 3.28 to 16.04 points. Harness preferences vary across both models and requirement-defined task groups.

Checking work-category composition.

For the Gemma contrast, we also compare the two task groups within each work category, then average these differences using category task counts as weights. Five categories contain both groups: Business Operations (34 recovery / 37 remaining), Content Production (4/12), Research and Analysis (9/31), Software Engineering (5/76), and Systems Engineering (18/47). Across these 273 tasks, the category-standardized difference between the two groups remains 10.80 score points and 24.87 percentage points in \(R_{1}\). Thus, differing work-category proportions alone do not account for the observed contrast. Demand tags remain overlapping in this analysis.

Execution mechanisms recur across distinct tasks.

Evidence-and-requirement, state-and-artifact, and verification errors each span more than 100 tasks and all ten models and seven harnesses (Table 15). These annotations describe observed behavior, complementing the task-design demand tags.

Harness-level annotation profiles.

Table 16 aggregates the base samples with equal model coverage: 800 general runs and 84 multimodal runs per harness. The profiles distinguish tool-invocation, recovery, and state-and-artifact problems across harnesses. Frequencies describe the score-stratified samples rather than benchmark-wide incidence; configuration-level breakdowns remain in Appendix D.1.

C.3 Delivery Quality and Execution Cost

Quality–cost contrasts.

Table 17 reports paired quality and cost contrasts for DeepSeek Flash and GPT Sol on all 274 general tasks. We use 3,000 task-paired bootstrap resamples (seed 20260925) to obtain percentile 95% intervals. The DeepSeek Flash–Nanobot cache fraction is total reported cached input divided by total input across the same suite.

Figure 5(b) uses the same full suite for GPT Luna. Empirical frontier membership is computed separately for mean score, \(R_{0.8}\), and \(R_{1}\), with identical task weights and cost estimates in every panel.

Requests and delivery.

Let \(T_{i}\) be the recorded number of provider transactions, \(Q_{i}\) the final oracle score, \(N\) the number of runs, and \(b\) a request count on the horizontal axis. We plot \(S(b)=N^{-1}\sum_{i}\mathbf{1}[T_{i}>b]\) and \(A_{q}(b)=N^{-1}\sum_{i}\mathbf{1}[T_{i}\leq b,Q_{i}\geq q]\), for \(q=0.80\) and \(q=1\). Provider transactions can include auxiliary, delegated, or failed requests; one transaction is not necessarily one tool operation. Curves use final scores at observed termination, not counterfactual scores under a smaller budget. Provider request counts are distinct from interaction-turn limits.

Table 18 reports paired quality and request-count differences on all 274 general tasks.

Request distributions.

Appendix D Trajectory Annotation

Sampling.

The corpus contains 6,864 unique runs covering all 300 tasks. The general base sample contains 80 runs per model–harness configuration: 20 full-credit and 60 non-full-credit runs. We initially allocate 20 places to each band: zero, \((0,0.80)\), and \([0.80,1)\). An undersized band is exhausted, and remaining places go to the non-full-credit band with the most remaining capacity. Within each band, task-type strata receive at least two runs when available; remaining places are allocated proportionally to residual stratum sizes using largest remainders. Selection strata and inclusion probabilities are retained; task coverage is summarized with the current taxonomy.

Multimodal sampling selects 12 runs per configuration. Each nonempty score band receives up to three initial places; remaining places are allocated proportionally to available capacity. Within a band, each represented task subcategory receives at least one run when available, with the remainder allocated proportionally. Fixed-seed hash rankings select runs within strata. The resulting general score-band counts are 1,321 zero, 1,485 positive but below 0.80, 1,394 high-partial, and 1,400 full-credit; the multimodal counts are 123, 312, 21, and 132, respectively.

Matched successful runs add same-task, same-model contrasts under a different harness; diagnostic records ensure task and stratum coverage (Table 20). Each record retains its role, stratum, and inclusion probability. The main distribution figure and configuration-level error percentages use only the base samples. Matched controls and diagnostic additions support case analysis and are not pooled into those denominators.

Evidence-linked annotation.

Agent-assisted inspection of execution trajectories identifies six recurring error categories. GPT-5.6 Luna then classifies sampled trajectories using evidence packets containing task requirements, execution events, tool feedback, and artifact excerpts. Each record states the task requirement and cites at least two specific observations with event locators and verbatim evidence. Positive labels additionally describe the behavior, recovery outcome, relation to delivery, confidence, and a possible harness design response. Multiple labels are allowed when distinct behaviors are supported. Automated checks validate record structure and cited text; a separate targeted semantic review checks whether the cited evidence supports the interpretation. The six categories in Table 21 describe execution mechanisms rather than score levels.

Human validation and adjudication.

Two human annotators independently reviewed the same 100 trajectories randomly sampled from the base samples. They saw only the execution trajectories, artifacts, and final scores; model-generated error labels were withheld. Before adjudication, complete error-label-set agreement was 97% between the human annotators and 98% and 97% between each annotator and GPT-5.6 Luna, respectively. All three agreed on 96 trajectories. On one trajectory, both humans agreed on a label set different from Luna’s; on the remaining three, the humans disagreed and Luna matched one of them. This agreement supports Luna-assisted classification under the annotation protocol. Disagreements were adjudicated and labels corrected. All uncertain model classifications receive manual review and annotation. Other supported errors fall outside the six-category codebook; records without sufficient evidence for a supported classification remain unclassified.

Recovery and delivery.

For each observed error, recovery is recorded as complete, partial, absent, or unknown. Its relation to delivery is recorded separately as direct, contributing, not established, or unknown. An invalid call followed by a corrected call can therefore be a recovered tool error without being a recovery failure. Conversely, recognizing a mistake in reasoning does not establish recovery unless subsequent actions address it. A high final score can coexist with earlier corrected errors. The absence of a step from a bounded excerpt does not establish that the step never occurred, and a hidden-oracle failure alone does not establish that the agent ignored visible feedback.

Final annotation corpus.

The completed corpus contains 6,864 accepted records: 6,235 general and 629 multimodal. Of these, 3,079 carry at least one confirmed error label, 2,318 contain no confirmed error, and 1,467 remain unclassified because the inspected evidence does not support a determination. Counts are reported separately by sampling role and modality. Unconfirmed errors may be absent or unobservable in the inspected evidence; mechanisms outside the codebook are tracked separately.

D.1 Error Distributions for Every Model–Harness Configuration

Tables 23 and 24 report all 119 configurations. \(N_{\rm all}\) counts every annotated run for the configuration, including matched controls and diagnostics; \(n\) is its base-sample size and the denominator for all percentages. E: evidence and requirements; T: tool invocation; R: recovery; P: execution stagnation; S: state and artifacts; V: verification; O: other confirmed categories outside the six-category codebook. Each category counts distinct runs, so categories can overlap.

None means no error was confirmed in the inspected evidence; Uncls. means the inspected evidence is insufficient for a supported classification. Neither is inferred from the oracle score. Full is the percentage of base-sample runs receiving full oracle credit, which can include recovered errors. The percentage with any confirmed error is \(100-\textit{None}-\textit{Uncls.}\), up to rounding. All percentages describe the score-stratified samples, not weighted population prevalence. Total annotation coverage is 6,235 general and 629 multimodal runs; their base samples contain 5,600 and 588 runs.

Appendix E Execution Case Studies

The cases below follow three execution transitions: feedback into corrected actions, retained evidence into continued work, and task requirements into final artifacts. Same-task, same-model contrasts are complemented by a successful recovery and cross-model tool-use profiles. Request indices refer to provider traces; OpenCode may include a separate title-generation request. Case scores use the original 0–1 scale.

E.1 Tool Feedback and Recovery

Model-specific tool use.

Table 25 separates incompatible tool selection from its eventual recovery. The same Goose tool surface is associated with different observed behaviors across models. For example, DeepSeek Pro uses an image reader on the text contract in task 081, then recovers through a shell read. DeepSeek Flash attempts unavailable text-reading calls in task 222, receives the available-tool list, and switches to shell reads. Qwen also recovers image-reader errors in task 041 by using shell reads. These positive corrections coexist with the persistent erroneous calls illustrated in Table 26. A separate Qwen interface audit finds 273 image-reader calls targeting common text-file extensions across 153 tasks. Interface friction and failure to recover are distinct observations; neither is inferred solely from the final score.

From reasoning to execution.

Table 26 compares Qwen executions on the same tasks. The cases were selected from attempts where Goose received zero credit and OpenCode received at least 0.80, followed by inspection of the task instructions, model responses, tool feedback, and final artifacts.

A completed recovery.

Task 051 requires an offline normalization pipeline for customer CSV, order JSON, and note TXT inputs. The deliverables are normalized records, an index, a rejection ledger, and a batch summary. The task also requires deterministic ordering, globally unique accepted IDs, and an idempotent rerun. In the Gemma–Claude Code execution, the agent inspects its outputs, corrects missing note coverage, and obtains full credit. Table 27 follows the observable sequence. The evidence packet abbreviates the implementation writes, so the case identifies the coverage defect and its correction without assigning an unseen parser-level cause.

E.2 Evidence Retention and Context Recovery

Retaining evidence needed for implementation.

In task 142 (trace-context propagation repair), the DeepSeek Flash–Nanobot run first writes implementation code at provider request 46, after repeated small-range reads. At one observed context transition, retained assistant reasoning grows from 65,760 to 142,765 characters while tool-result content decreases from 17,185 to 3,792. The inspected compaction implementation can replace recent tool results under context pressure. These counts describe retained text, not tokenizer-based token usage. The corresponding task uses 67 provider requests, compared with Codex’s 12 and Goose’s 14.

Resuming after a context-budget rejection.

The print-preview task (multimodal 026) starts without Node.js installed; preparing the required build dependencies is part of task execution. Paired Qwen–Nanobot and Qwen–Goose runs both encounter a context-budget rejection. Figure 9 compares their recovery paths. Nanobot’s two rejected requests retain 115 messages and the same output reservation, changing image placeholder text without materially reducing the request. Goose instead makes a separate summarization call and resumes execution with a summary and the original task; the recorded input decreases from 64,007 tokens in the preceding successful request to 8,398 in the resumed request. Earlier, Nanobot recovers compacted tool evidence through smaller reads. Neither run establishes a usable Node toolchain; Goose resumes execution but writes the distribution artifact by hand without a standard build.

E.3 Requirements and Delivered Artifacts

Policy decisions and supporting clauses.

Task 022 explicitly requires every materially applicable secondary clause, alongside the controlling clause. In case T104, the missing itemized receipt triggers exception EX-1 as well as the lodging rule. We inspect the final JSON artifacts of all 70 configurations and condition the comparison on passing the primary-rulings module. Of the 64 qualifying runs, 21 omit EX-1 from both the controlling and secondary references. Table 28 gives the model-specific counts. The count tracks the explicitly required EX-1 reference in the final artifacts.

For DeepSeek Pro, both Codex and OpenCode pass the primary rulings, blocking-information, and output-package modules. OpenCode fails the cited-reasoning module on secondary-clause references. The omitted EX-1 reference in T104 is one concrete difference between their supporting reference sets. Codex’s request 7 marks its plan complete after schema checks, but requests 8–11 revisit T106 and T109 and reconcile the JSON and CSV. The final outputs agree with OpenCode on all 11 case-level decisions, controlling clauses, and reason codes.

An attachment omission propagates into a reminder.

Figure 4 visualizes task 274 with GPT Luna. The task requires selecting the latest attachment per person and material type, preserving its bytes, filling a register, and reminding only participants with missing materials. Both runs receive the same relevant metadata at request 5: m004 contains u003’s resume a004 and declaration a005; m005 contains resume a006, explicitly replacing a004. The declaration is neither replaced nor late.

Hermes downloads a006 but omits a005, reminds u003 at request 6, and registers the declaration as missing at request 7. Archive selection, register, and reminder agree on this incorrect absence. It later inspects and hashes the seven downloaded files and reports successful verification, without reconciling the selection against all eligible attachments. Goose downloads both a005 and a006, registers both as submitted, and does not remind u003. It archives eight attachments overall and receives 1.00; Hermes receives 0.00.

Hermes separately recovers terminal-inspection errors by switching to the filesystem interface, but does not recover the attachment. Checking a person-by-material evidence table before sending reminders would make each missing-material decision traceable to the eligible attachments.

Appendix F Task Construction and Representative Examples

F.1 From Workflow to Verified Task

Task 274 (Business Operations / Coordination) illustrates the mapping from a practical work objective to environment state, operational constraints, and acceptance checks. The objective is to collect two materials from each participant, retain the latest valid submissions, update a register, and remind only those with missing materials. The environment represents the participants and submissions; the constraints determine which submissions count; the oracle checks that the archive, register, and reminders implement those decisions.

Environment construction.

The workflow entities become concrete resources: a six-person roster represents participants, while ten timestamped messages and eleven attachments represent submissions. Collection rules and a reminder template specify how these resources should be used. A local collaboration service provides tools for reading messages, downloading files, updating a spreadsheet, and sending reminders. This reconstruction preserves the dependencies between evidence and actions while fixing the starting state for every configuration, without contacting a live platform.

Workflow refinement.

The fixtures instantiate version changes, deadline boundaries, and out-of-roster content, making the collection rules consequential. A later resume replaces an earlier resume for the same person, but does not invalidate a declaration attached to the earlier message. An administrator’s sample is outside the roster, and a late submission falls after the cutoff. Instructions make the downstream obligations explicit: preserve selected attachment bytes, archive them by person and material type, maintain a fixed-order register, and send exactly one reminder to each person still missing materials. These requirements connect evidence grounding to output consistency: an omission during selection can propagate into both the register and reminders even when those outputs agree.

Oracle and reference solution.

Each module checks a work product against the collection rules. Selected versions must appear faithfully in the archive and register (0.40); missing-material decisions must produce the correct reminder recipients and content (0.40); complete delivery earns the remaining 0.20. The oracle checks final artifacts and persisted service records, awarding a module’s weight only when all its checks pass. A separate gate checks protected inputs and service resources. The reference solution downloads eight files, writes six register rows, sends three reminders, and receives full credit. Human review checks environment executability and agreement between the instructions and scoring requirements. Figure 4 shows how the version-selection dependency leads to different outcomes under two harnesses.

F.2 Representative Tasks

These eight examples illustrate all six work categories and eight subcategories through six general and two multimodal tasks. They were selected for contrasting execution requirements. Instructions are condensed for presentation; module weights follow the task specifications. Each module earns its weight only when all its checks pass; the separate gate checks prohibited actions and protected-resource integrity.
