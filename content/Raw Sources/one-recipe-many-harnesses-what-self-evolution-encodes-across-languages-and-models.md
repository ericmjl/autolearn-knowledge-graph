---
title: "One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models"
type: "raw-source"
url: "https://arxiv.org/html/2608.10178"
author: "Siqi Yang Note Corresponding author siqiyang edu Qianlan Yang Yu-Xiong Wang Saurabh Pujar Martin Hirzel"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-12-03T15:01:12Z"
created: "2026-12-03T15:01:12Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Siqi Yang Note Corresponding author siqiyang edu Qianlan Yang Yu-Xiong Wang Saurabh Pujar Martin Hirzel  
> **Title:** One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2608.10178>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-one-recipe-many-harnesses-what-self-evolution-encodes-across-languages-and-models|Source note]]
Themes: [[Loop engineering]]
Why it was archived: Can the non-regression gate in harness evolution work when the held-out oracle is expensive or unavailable, and what substitutes for it?

## Archived text

One Recipe, Many Harnesses: What Self-Evolution Encodes Across Languages and Models

Abstract

Self-evolving harnesses are closed-loop systems in which an agent inspects its own rollouts and edits its prompts, tools, and memory. They reliably improve coding agents in evaluations, but prior work reports aggregate gains rather than analyzing what the evolved artifacts encode. It therefore remains unclear whether they encode benchmark-specific adaptations, language-specific engineering knowledge, or compensation for limitations of the underlying model. We disentangle these factors by holding an evolution recipe fixed across a grid of eight programming languages (Multi-SWE-Bench) and three base models, and analyzing the resulting harnesses. The recipe routes every edit through a typed failure signal and records it as a falsifiable contract, making each modification attributable after evolution. Four findings emerge. (1) The loop improves held-out solve rates over both a minimal seed and the manually designed mini-SWE-agent scaffold in most cells, but with two null regions. (2) Gains compensate recoverable execution defects, where defect mass is near zero, and gain is near zero; which defect dominates is cell-specific. A harness closes the gap between what a policy can do and what it does. (3) Evolved harnesses share an abstract playbook across languages but instantiate it with almost disjoint language ecosystem machinery. (4) The shared core transfers and can be distilled into one universal harness, while an ecosystem margin resists both and requires native re-evolution. Together, these results recast the evolved harness as a legible compensation layer, shaped jointly by the language’s engineering demands and the model’s behavioral gaps, rather than an opaque benchmark-tuned scaffold. Code is available at Github

1University of Illinois Urbana-Champaign 2IBM

1 Introduction

Coding-agent progress on repository-level and long-horizon software engineering tasks has been driven by both stronger base models and better harnesses—the editable prompts, tools, memory, and workflow scaffolding through which agents act (Jimenez et al. 2024; Yang et al. 2024b; Wang et al. 2025). As base models advance and application surfaces multiply, harness engineering has emerged as an important optimization subject: the same base model can improve substantially depending on the surrounding harness (Lin et al. 2026b; Xia et al. 2025). However, the optimal harness is model- and task-specific, and transfer behavior of such harnesses is insufficiently understood. This motivates a growing line of work on self-evolving harnesses—outer-loop recipes in which an evolving agent inspects inner-loop rollouts and edits the harness autonomously (Hu et al. 2025; Xia et al. 2025; Zhang et al. 2026a; Lin et al. 2026b).

Recent work has established that self-evolving harnesses work: they beat both human-designed baselines and prompt-only self-improvement methods on standard evaluations (Lin et al. 2026b; Xia et al. 2025; Zhang et al. 2026b). However, a more fundamental question is unanswered: what does a self-evolved harness actually encode? A harness that lifts pass@1 could reflect programming-language knowledge, compensation for the base model’s cognitive limitations, or some combination of the two; it could also merely overfit the evaluated instances. Distinguishing the first two requires holding the evolution recipe fixed while varying the language and the model, and analyzing the resulting artifacts. Without this design, it remains unclear when a harness will transfer, require re-evolution, or which gains are portable. We therefore apply a diagnostic-routed framework across a language \(\times\) model grid, linking every edit to a specific failure signal.

We study programming language and model capability as the two axes within the code-fixing domain of Multi-SWE-Bench (Zan et al. 2025). Coding-agent research remains centered on Python benchmarks, while multilingual evaluations reveal substantial performance variation across languages (Zan et al. 2025; Rashid et al. 2025; Baltaji et al. 2025). These gaps may partly reflect language-specific engineering demands that per-language harness evolution can address. Beyond asking whether per-language evolution addresses these language-specific demands, using programming language as the second axis offers analytical advantages: language ecosystems (including build, test, and dependency tooling) impose concrete, comparable constraints, and fixing the code-repair domain reduces task-level variation. This makes language and model effects easier to distinguish.

We instantiate this design in a self-evolution framework built for mechanistic legibility, as shown in Fig. 1. An LLM analysis of failure trajectories emits typed signals that route each edit to a specific component and record it as a falsifiable contract, rather than relying on unstructured reflection or a scalar reward. We introduce no new search algorithm; instead, holding the recipe fixed across all \(8\times 3\) settings lets us attribute structural differences to the (language, model) setting rather than to the search procedure.

Our empirical results support four claims that together reposition self-evolving harnesses from opaque scaffolds to legible compensation layers.

(1) The recipe works, and where it does not is explicable. Held fixed across all \(8\times 3\) cells, the loop improves held-out solve rates over the minimal seed and over the manually designed mini-SWE-agent scaffold (SWE-agent team 2025) in most cells. Two regions are flat, one along each axis: Python under every model, and GPT-5-mini in every language. Both are accounted for by (2) rather than left as exceptions.

(2) Gains compensate recoverable execution defects The failures the loop repairs are process defects: editing a test file so that it collides with the hidden gold test patch, shipping source that does not build, submitting without running the target test. Which of these dominates is a property of the cell, not of the method—non-compiling changes account for 70% of C++ rollout defects but under 10% of Go’s, so no single rule is the mechanism, and a static scaffold usually hard-codes one guess for all cells. The two nulls are the two ways that bound can bind: Python’s base policies already follow the disciplines our detectors cover, and GPT-5-mini commits few such defects at all, leaving only localization and repair failures.

(3) Evolved harnesses share a playbook but not its instantiation. Coding each harness into abstract concepts and concrete language ecosystem markers reveals moderate cross-language overlap in concepts, but near-none in implementation: harnesses rediscover the same general disciplines yet express them through different commands, test paths, and layout conventions. Overall, 20-40% of each harness is ecosystem-specific.

(4) Reuse is limited by the ecosystem margin. The disciplinary core is genuinely portable: a harness transplanted unchanged onto a foreign language helps in 18 of 20 ordered pairs, and a distilled, language-agnostic harness matches native evolution on some ecosystems but not others. But it does not reach the native ceiling: transplants fall short in 14 of 20 pairs, and distillation recovers only 48-68% of native gains on Java, C++, and TypeScript. Three measurements of different kinds — textual, distillation-based, and transplantation-based — converge on the same range. Native re-evolution thus remains necessary for complex ecosystems.

Together, these findings quantify the compensation view: the language determines which disciplines a task requires, model capability determines how many of them the base policy already supplies, and evolution installs the difference. Prior work showed that self-evolving harnesses outperform manual designs; we characterize what those gains consist of, when they transfer.

This paper makes the following contributions:

Framing. We identify programming language and model capability as two independently variable axes along which harness content and performance vary systematically.

Instrumented method. We introduce a diagnostic-routed evolution framework that links every edit to a falsifiable failure signal. Holding the recipe fixed makes differences legible and attributable to language and model.

A structural and mechanistic account of harness gains. Across the grid, gains compensate recoverable execution defects, and their size tracks the defect mass a cell exhibits. Which defect binds shifts systematically with the language, so no single rule is the mechanism and a static scaffold must hard-code one guess for all cells. The account also covers its two null regions (Python and GPT-5-mini) and locates 20-40% of each harness in ecosystem-specific machinery.

A transfer study. We quantify how far evolved harnesses port: the disciplinary core survives both transplantation onto foreign languages (positive in 18 of 20 ordered pairs) and distillation into a single universal harness, but how much survives depends sharply on the target, leaving an ecosystem margin that neither recovers. This yields practical guidance on when to reuse, distill, or re-evolve a harness.

2 Related Work

2.1 Coding Agent Benchmarks and Harnesses

Repository-level code repair has become a prominent testbed for coding agents because it combines reasoning, planning, tool use, and long-horizon interaction (Jimenez et al. 2024). Performance depends not only on the model but also on the harness: changing the agent–computer interface or scaffold while holding the model fixed can substantially affect solve rates (Yang et al. 2024b; Wang et al. 2025). Yet leaderboard systems often use different, sometimes unreleased, harnesses, obscuring whether gains come from the model or scaffold. Harness effects may also interact with model choice, but this coupling remains under-studied. The mini-SWE-agent harness is small yet achieves competitive performance (SWE-agent team 2025). Multi-SWE-bench holds the code-repair domain fixed while spanning multiple programming languages, making language a useful analytical axis (Zan et al. 2025). Existing multilingual evaluations already adapt agents to new ecosystems: Both Multi-SWE-bench and SWE-PolyBench ship per-language agent variants (Zan et al. 2025; Rashid et al. 2025). These efforts show that multilingual evaluation often involves language-specific harness changes, but treat those changes as engineering accommodations rather than subjects of systematic analysis.

2.2 Self-Evolving Harness Systems

Self-evolving harness systems use an LLM to propose harness edits, evaluate them on agent rollouts, and retain beneficial variants, but differ in what they evolve and how edits are selected. DGM evolves the agent repository through open-ended archive search (Zhang et al. 2026a); AHE exposes seven editable component types and binds each edit to a falsifiable prediction (Lin et al. 2026b); HarnessX organizes harnesses along nine composable dimensions (Chen et al. 2026c); HarnessFix diagnoses failures within a seven-layer harness taxonomy before applying scoped repairs (Chen et al. 2026a); and HGM uses descendant performance to guide search (Wang et al. 2026). Related methods evolve cumulative context or skill artifacts. ACE incrementally updates an evolving playbook (Zhang et al. 2026b), SkillOpt applies held-out-gated edits to a skill document (Yang et al. 2026), and MUSE-Autoskill creates and refines reusable skills from experience (Lin et al. 2026a). Across these systems, an important design choice is how failures are translated into edits: methods use layer attribution, predicted task-level effects, rollout trajectory diagnosis, or held-out validation rather than relying only on unconstrained reflection. Prior work varies substantially in benchmarks, models, editable components, and search procedures, making cross-setting differences difficult to attribute. We instead hold both the evolution recipe and routing scheme fixed across a language \(\times\) model grid to study how grid cells affect the resulting harnesses.

2.3 Externalized Tuning and Joint Adaptation

A related line optimizes textual and program-level artifacts. DSPy represents LM pipelines as declarative programs (Khattab et al. 2024); OPRO uses candidate–score histories to improve prompts (Yang et al. 2024a); TextGrad propagates textual feedback through compound systems (Yuksekgonul et al. 2025); AutoPDL uses feedback to decide whether to use an agent and how to configure it (Spiess et al. 2025); and GEPA combines reflection with evolutionary selection, outperforming GRPO in its reported evaluations with fewer rollouts (Agrawal et al. 2025). Other work adapts harnesses and model parameters jointly. SIA updates both the scaffold and model weights (Hebbar et al. 2026), while HarnessForge co-evolves harnesses with harness-conditioned policy adapters (Chen et al. 2026b). These methods primarily evaluate optimized artifacts through task performance.

3 TRIAGE: Harness Self-Evolution

Fig. 1 presents TRIAGE (Typed Routing and Instrumented Attribution for Guided Evolution), the instrumented evolution loop we hold fixed across the grid. We design TRIAGE for legibility: typed routing and contract-level records leave every edit attributable to a specific failure signal after evolution, which enables the harness-content analyses of Sec. 4.4 to Sec. 4.6. We build on AHE’s observability-driven backbone (Lin et al. 2026b), retaining its frozen policy, explicit editable harness, layered evidence, and later-round validation. TRIAGE adds two mechanisms: instrumented attribution incorporates verifier- and budget-side evidence, and typed routing uses the resulting diagnosis to prioritize where the harness changes.

For a language ecosystem \(L\), frozen task policy \(\pi\), and outer-loop driver \(\mu\), the finite-round output is

This is the checkpoint returned after \(R\) rounds, rather than a global optimum. A disjoint \(D_{\mathrm{test}}^{L}\) is reserved for final evaluation and never used to propose or select edits. In controlled comparisons, \(\mu\) and the evolution protocol are fixed.

3.1 Modular Harness Evolution

The harness exposes four versioned, file-level slots, \(H=(P,W,M,T)\): the system prompt \(P\), workflow hooks \(W\), lessons memory \(M\), and tool implementations \(T\). These respectively encode persistent behavior, state-dependent guidance, reusable cross-instance lessons, and executable capabilities. We implement them as a lightweight plugin layer on mini-SWE-agent (SWE-agent team 2025); the abstraction requires only inspectable control surfaces around a frozen policy. Skills, sub-agents, or multi-agent orchestration are out of scope.

Every setting starts from the same minimal seed \(H_{0}\): a short prompt, one shell tool, and empty hooks and memory. Memory is capacity-bounded and admits only rules marked as cross-instance reusable, so the cap pressures distillation rather than accumulation; detailed component constraints are given in Appendix A.

At round \(r\), the inner loop runs \(H^{(r)}\) on \(D_{\mathrm{evo}}^{L}\), producing rollout trajectories and verifier outcomes. The rollout analyzer combines these artifacts to form layered evidence. Conditioned on this evidence, the current harness, and the evolution history, the evolve agent \(\mu\) proposes evidence-backed edits and predicts their task-level improvements and regressions. The next round tests those predictions on the evolution split. We use one linear checkpoint sequence, retaining supported updates and rejecting or reverting regressive ones, without population search or branching. The fixed seed, interface, evidence schema, budget, and selection procedure make the returned harnesses comparable across settings.

3.2 Failure Attribution and Typed Routing

A trajectory records what the task agent attempted, while a scalar verifier outcome records whether the submission passed. Neither alone explains why it failed, particularly when the agent itself believes it succeeded. TRIAGE therefore instruments two complementary evidence channels. Verifier-side evidence includes the scored submission, resulting environment state, and stage-level execution record, including stages that did not run. For example, it can expose interference between a submitted patch and a held-out test patch that appears in the transcript only as an ordinary failure. Budget-side evidence includes termination reasons and resource use, distinguishing a ceiling-interrupted attempt from a completed but incorrect submission.

The analyzer represents these records using a fixed, typed attribution schema. Its broad classes comprise verifier interaction, verification, localization, incorrect repair, and efficiency; exact signals appear in Appendix A. These types organize observations but prescribe neither a semantic cause nor a remedy: the analyzer infers the cause from the complete evidence. Routing is advisory. The attribution reaches \(\mu\) as a dossier—leading cause plus failing stages, repository state, budget trace, and competing signals—not a verdict; \(\mu\) weighs it and owns the causal claim. Routing therefore prioritises the search rather than fencing it. Persistent guidance typically enters the prompt or memory, state-dependent intervention a hook, and executable support a tool. Because the diagnosis is advisory, a misattribution costs an iteration in the typical case: the resulting edit tends to fail its own prediction and be reverted.

Following AHE’s decision-observability contract (Lin et al. 2026b), attribution is treated as a falsifiable hypothesis rather than an oracle. Later rollouts compare predicted task effects with observed outcomes and reject or revert unsupported changes. This validation is checkpoint-level. Detailed schemas, routes, selection criteria, and examples are deferred to Appendix A. Beyond our coding-agent instantiation, TRIAGE’s requirements—a frozen policy, an inspectable harness, structured execution records, and measurable resource use—are not specific to code repair, though we evaluate only that setting.

4 Experiments

We evaluate the self-evolving harness loop of Sec. 3 on Multi-SWE-Bench (Zan et al. 2025) across eight programming languages \(L\in\{\)cpp, c, java, rust, typescript, javascript, go, python\(\}\) and three rollout models \(\pi\in\{\)Claude Haiku 4.5, GPT-5-mini, DeepSeek-V4-Flash\(\}\), forming an \(8\times 3\) grid of \(\langle L,\pi\rangle\) cells. We evaluate four claims, corresponding to the four results of Sec. 1:

- (C1) 

Effectiveness. The loop yields held-out gains over both a minimal seed \(H_{0}\) and mini-SWE-agent across the majority of \(\langle L,\pi\rangle\) cells, with two null regions—one per axis of the grid—that the mechanism of C2 accounts for (Sec. 4.2).

- (C2) 

Compensation Mechanism and Its Ceiling. Gains come from compensating recoverable execution defects: the gap between what a base policy \(\pi\) can do and what it does under a bare scaffold. The harness closes this gap without raising the capability ceiling (Sec. 4.3).

- (C3) 

Cell-Specificity. Because which defect dominates differs by cell, evolved harnesses converge on abstract concepts while diverging in concrete instantiation, with \(20\)–\(40\%\) of each harness bound to its target ecosystem (Sec. 4.4).

- (C4)

4.1 Experimental Setup

Benchmark and Splits.

We instantiate the 8 language-specific subsets of Multi-SWE-Bench (Zan et al. 2025). For each language \(L\), we randomly sample 20 instances for the evolution split \(D_{\textrm{evo}}^{L}\) and hold out 50 instances \(D_{\textrm{test}}^{L}\) for testing, yielding two disjoint sets \(D_{\textrm{evo}}^{L}\cap D_{\textrm{test}}^{L}=\emptyset\).

Models.

For each model configuration, the task policy \(\pi\) and outer-loop driver \(\mu\) are instantiated by the same underlying model. Cross-model comparisons therefore reflect their joint effect. We evaluate on \(n_{\text{model}}=3\) models \(\pi\) spanning distinct capability profiles: two closed-weight models (Claude Haiku 4.5 and GPT-5-mini) and one open-weight model (DeepSeek-V4-Flash).

Compared Harnesses.

Under identical steps, cost, and rollout budgets, we compare three harnesses per cell:

- (i) 

Minimal Seed (\(H_{0}\), lower bound): a stripped-down ReAct loop with a single bash tool, retaining only task descriptions and commit protocols without memory or hooks.

- (ii) 

Mini-SWE-Agent (SWE-agent team 2025): A widely adopted, manually designed static scaffold.

- (iii) 

Evolved Harness (\(H^{(R)}_{L,\pi,\mu}\)): The output of our self-evolution loop after \(R=3\) rounds using \(D_{\textrm{evo}}^{L}\).

Metrics and Protocol.

Unless otherwise stated, our primary metric is mean_solve@3: the mean solve rate across \(k=3\) independent rollouts per held-out instance in \(D_{\textrm{test}}^{L}\).

4.2 Main Results: Held-Out Gains

Fig. 2 presents held-out results across all \(8\times 3\) cells. The evolved harness \(H^{(R)}_{L,\pi,\mu}\) improves over the minimal seed \(H_{0}\) in most cells and matches or exceeds the manually designed mini-SWE-agent in 14 of 24 cells; on Claude Haiku 4.5, the ordering (\(H^{(R)}_{L,\pi,\mu}>\textrm{mini-SWE-agent}>H_{0}\)) is strict on every non-Python language.

Two exceptions fall along the two axes of the grid. Along the language axis, Python gains \(\approx\!0\) under all three models; along the model axis, GPT-5-mini gains little in any language. The difference lies within the rollout standard deviation (Appendix C), so we read them as null results rather than regressions. Both nulls have the mechanism we identify in Sec. 4.3.

4.3 Mechanism: What the Harness Compensates

What does the outer loop repair? Among failures to converted successes, many are model-side execution defects, not its understanding of the bug. We call a defect harness-recoverable when (i) the rollout would plausibly have succeeded had the agent behaved differently at a step it was already capable of executing, and (ii) the corrective can be stated as a rule the harness installs ex ante. Three such defects are frequent enough to detect automatically: editing a test file, which collides with the hidden gold test patch (‘git apply’ fails) and zeroes an otherwise-correct source fix (matched discipline: “never modify test files”); shipping non-compiling source, so the test executable is never produced (“verify it compiles before submitting”); and submitting without running the target test, so wrong or incomplete fixes go undetected (“run the failing test before submitting”).

These are instances of the class, not a taxonomy of it: the loop also writes lower-frequency, cell-idiosyncratic rules such as repository layout conventions, per-ecosystem invocation forms, and diff-scope constraints. Our claim is accordingly directional: compensating recoverable execution defects is a principal source of the gains we observe. We do not claim that measured defect mass upper-bounds the gain available in a cell; our detectors cover only part of the recoverable space.

Which defect dominates is cell-specific.

Among the defects our detectors cover, composition shifts sharply across languages (Fig. 3). On compiled languages the dominant mode is a non-compiling change—C++ \(70\%\), C \(44\%\)—while test-file editing is rare (\(\leq\!10\%\)); on the scripting and systems targets the reverse holds. No single rule is therefore “the” mechanism. This is the operational argument for per-cell evolution: a harness must be told which defect its cell exhibits.

Two null regions, consistent with this account.

Both nulls were identified post hoc; we read them as consistent with the mechanism rather than as tests of it. They arrive by different routes, one along each axis. Python (language axis): for all three rollout models, Python’s detector-covered defect rate is the lowest of the eight languages (\(5.6\%\)), so the effect tracks the language rather than any one model’s competence—the rules the loop would install are ones these policies already follow. Python is the one region where evolution buys nothing: the point estimate lies within the rollout standard deviation, so we claim only the absence of benefit, not a regression. GPT-5-mini (model axis): our detectors fire seldom, and the loop reaches the same diagnosis independently—the memory.md it evolves contains no test-file rule at all, on languages where every other model’s harness installs one as its first entry. What remains are failures of localizing the defective code and synthesizing a correct fix, which no rule addresses. We do not view GPT-5-mini as a stronger model; in fact, under the same mini-swe-agent, GPT-5-mini is the weakest. This suggests that models possess qualitative properties that are independent of their quantitative capability level.

Scope: compensation, not a raised ceiling.

Within the failure modes we can detect, the gain is compensation rather than capability extension: we find no recovered instance in which the evolved harness enables a repair the base policy could not otherwise express. We do not claim this holds outside the detected classes. Two practical readings follow. First, a base policy’s measured defect profile is a cheap leading indicator of where harness engineering pays off—though it is an indicator, not an estimate of headroom, since the recoverable space is wider. Second, within the regime where a harness helps at all, an automatically evolved one outperforms a manually designed scaffold (Sec. 4.2), precisely because the binding defect differs per cell and a static scaffold must hard-code one guess for all of them.

4.4 Evolved Harnesses Are Cell-Specific

The main results ship a separate harness per (language, model) cell. Are these genuinely distinct artifacts, or one generic playbook copied around? We answer by inspecting their content. We parse each evolved harness into codeable units and tag every unit at two levels: the abstract concept it expresses (e.g. “localize from the test output”, “minimal diff”) and any concrete ecosystem marker it names (a build tool, a test-path glob); a unit is ecosystem-specific if it names such a marker. Across the evolved language cells, we then measure cross-language Jaccard overlap at each level, for the two rollout models with full coverage. We restrict the structural analysis to the 14 cells where the loop produces a held-out gain. The excluded cells cannot speak to what a working harness encodes (Sec. 4.3).

Concepts partly converge; instantiations do not.

Harnesses evolved for different languages overlap substantially in what they aim to enforce and almost not at all in how they enforce it. At the concept level, mean off-diagonal Jaccard is \(0.55\) for Haiku (Fig. 4) and \(0.57\) for DeepSeek (See Appendix C): a sizable shared core of general disciplines, though far from identical—each language also elicits concepts the others do not. At the ecosystem-marker level, the overlap falls by roughly a factor of four, to \(0.12\) and \(0.14\): the build commands, test-path globs, and header layouts each harness actually names barely co-occur.

The concept-level overlap is high but not near-unity, for two reasons we do not attempt to separate: languages genuinely differ in which disciplines matter (compiled targets elicit build-verification concepts that interpreted ones never raise); and our concept tags come from an LLM rubric with imperfect granularity, which splits near-synonymous concepts and deflates overlap. We therefore rest the claim on the gap between the two levels rather than on the absolute value at either: an evolved harness is not a copy of a universal artifact but a partly shared playbook instantiated on the concrete surface of its ecosystem—the structural form of C2, and the means by which the uniform gains of C1 are delivered by individually specialized harnesses.

Fig. 5 sizes the divergent part directly: every evolved harness is \(20\)–\(40\%\) ecosystem-specific (mean \(0.26\) Haiku, \(0.29\) DeepSeek), consistent across two rollout models. A fifth to two-fifths of what the loop writes is therefore unusable outside its target ecosystem.

4.5 Universal Distillation: Isolating the Portable Component

Sec. 4.4 found that harnesses share concepts but not instantiations. If that split is functional, stripping the instantiations should preserve the shared part and lose the rest. We test this directly: using the meta-model, we aggregate the evolved memory rules of all languages into ten generic guidelines. The resulting universal harness is memory-only and names no build command, test path, or file convention. We deploy it unchanged on DeepSeek’s held-out set and report retention \(\rho=(u-m)/(n-m)\), the fraction of that language’s native gain it recovers, where \(m\) is the minimal-seed score, \(n\) is the natively-evolved score, and \(u\) is the transferred score.

Two regimes.

Fig. 6 separates the seven evolved languages—the same seven characterised textually in Sec. 4.4. On generic targets—Go (\(1.08\)), JavaScript (\(1.13\))—the stripped harness is statistically indistinguishable from native: where the gain is purely disciplinary, per-language specialization adds nothing. On ecosystem-heavy targets—Java (\(0.68\)), C++ (\(0.65\)), TypeScript (\(0.48\))—it recovers only half to two-thirds. The residual \(32\)–\(52\%\) is an ecosystem margin: gain that exists only when the harness names the target’s own build tools, test runners, and layout conventions. Its magnitude agrees with the textual measurement of Sec. 4.4, where \(20\)–\(40\%\) of each evolved harness is ecosystem-specific by content—the same quantity, measured once in text and once in held-out solve rate.

4.6 Cross-Language Transfer is Structurally Bounded

Distillation removes the ecosystem component; transplanting a foreign harness keeps one, just the wrong language’s. The two therefore bracket the native ceiling from opposite sides. We deploy the harness evolved natively on source \(A\), unchanged, on the held-out set of target \(B\), and report the same retention \(\rho_{A\to B}\); the rollout model is DeepSeek-V4-Flash in every cell, so differences isolate the harness. We use the five languages spanning the two regimes just identified—generic (Go, JS) and ecosystem-heavy (C++, Java, TS)—omitting C (redundant with the other compiled targets), Rust (small native gain makes \(\rho\) unstable), and Python (native gain \(\leq\!0\), so \(\rho\) is undefined).

Most of the discipline travels.

Transfer is positive in \(18/20\) off-diagonal cells, with mean retention \(0.63\) (\(0.79\) excluding the single strongly negative cell): a harness carried over from an unrelated language recovers a substantial share of the target’s gain with no adaptation at all. This is the behavioural counterpart of the shared concept-level core, and it is what makes evolved harnesses reusable for bootstrapping a language the loop has never seen.

But native remains a ceiling.

Retention falls below \(1\) in \(14/20\) cells, and full recovery occurs in only \(6/20\). The shortfall is not confined to weak sources: the strongest source, C++ (row mean \(0.95\)), reaches native on just one of its four targets. Roughly a third of what native evolution installs is thus supplied by none of the five sources we tested. Where full recovery does occur, it is structured, not random—it concentrates where the source already carries the discipline the target demands, most visibly for compiled-language sources deployed on TypeScript (C++ \(1.50\), Java \(1.40\), Go \(1.30\)). Transfer completes when there is no language-specific gap left to bridge.

Exporting and importing are different properties.

The two marginals are nearly uncorrelated, as the mechanism of Sec. 4.3 predicts: a harness exports the discipline matched to its dominant defect, and a target is recoverable only if that is also the defect it exhibits. JavaScript makes the point twice over. As a source it exports well into typed targets (C++ \(1.32\), Go \(1.00\), Java \(0.90\)); as a target it is the least recoverable language in the matrix (column mean \(0.20\)), with no foreign harness recovering even half its native gain.

The one wall: a discipline the ecosystem does not enforce for free.

The single strongly negative cell is JS\(\to\)TS (\(-2.30\)), and its asymmetry with JS\(\to\)C++ (\(1.32\)) identifies what transfer actually fails to carry. A JavaScript-evolved harness contains the language-general rule “run the failing test before submitting” but no compile-verification step, since interpreted JavaScript has nothing to compile. On C++ and Java, that omission is harmless: executing the target test entails building the project, so the generic rule silently supplies compile verification and the gap never opens—which is why compiled targets are the easiest to import into. On TypeScript, the entailment breaks. Test runners routinely transpile without type-checking, so a patch can run its tests green while tsc rejects it, and the grader type-checks. Verification must therefore be named explicitly in the harness or it does not happen at all, and a harness that never learned to name it ships patches that never build. The boundary a portable harness cannot cross is not interpreted-versus-typed as such, but the point at which a discipline stops being a free consequence of the ecosystem’s own execution chain—exactly the compensation role of Sec. 4.3, seen from its failure side.

The two experiments agree.

On ecosystem-heavy targets, the foreign specialized harness recovers strictly more than the stripped universal one (C++ \(0.90\) vs. \(0.65\); Java \(0.74\) vs. \(0.68\)) yet still falls short of native, giving \(\text{universal}\leq\text{transplant}&lt;\text{native}\); on generic targets the order reverses (Go \(0.84\) vs. \(1.08\), JS \(0.20\) vs. \(1.13\)), the foreign ecosystem baggage being dead weight or worse. The total gain therefore decomposes into a large portable disciplinary component and a remainder that neither reuse strategy recovers (C4): externalized harness engineering is a genuine reusable asset, but not a substitute for native evolution.

5 Conclusion

We studied what self-evolved harnesses encode by applying a fixed, instrumented evolution recipe across eight programming languages and three base models. Typed failure signals and falsifiable edit contracts make the resulting harnesses traceable. The evolved harness improves over both a minimal seed and mini-SWE-agent in most settings. Gains come from correcting recoverable execution defects. Python and GPT-5-mini form two null regions, in which the defects our detectors cover are uncommon, and evolution has little left to install. Across settings, harnesses learn similar behavioral disciplines but express them through language-specific conventions. This shared core is portable but incomplete: a distilled language-agnostic harness matches native evolution on generic targets yet recovers part of the native gain on ecosystem-heavy ones. These results characterize the evolved harness as a compensation layer: it improves how a model applies its existing capabilities, with the required guidance shaped jointly by model behavior and language ecosystem. Under testing conditions, existing harnesses appear useful starting points, but cannot always replace language-specific evolution. Our evidence comes from repository-level repair under one evolution recipe with a single run per setting, so we read aggregate structure; whether the same decomposition into a portable disciplinary component and an ecosystem-bound remainder survives at longer horizons remains open.

References

- Gepa: reflective prompt evolution can outperform reinforcement learning. arXiv preprint arXiv:2507.19457. Cited by: §2.3.
- Cross-lingual transfer in programming languages: an extensive empirical study. Transactions on Machine Learning Research (TMLR). Cited by: §1.
- From failed trajectories to reliable llm agents: diagnosing and repairing harness flaws. External Links: 2606.06324, Link Cited by: Appendix H, §2.2.
- HarnessForge: joint harness and policy evolution for adaptive agent systems. External Links: 2606.01779, Link Cited by: §2.3.
- HarnessX: a composable, adaptive, and evolvable agent harness foundry. arXiv preprint arXiv:2606.14249. Cited by: §2.2.
- SIA: self improving ai with harness & weight updates. External Links: 2605.27276, Link Cited by: §2.3.
- Automated design of agentic systems. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1.
- SWE-bench: can language models resolve real-world GitHub issues?. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1, §2.1.
- DSPy: compiling declarative language model calls into self-improving pipelines. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §2.3.
- MUSE-autoskill: self-evolving agents via skill creation, memory, management, and evaluation. External Links: 2605.27366, Link Cited by: §2.2.
- Agentic harness engineering: observability-driven automatic evolution of coding-agent harnesses. arXiv preprint arXiv:2604.25850. Cited by: Appendix H, §1, §1, §2.2, §3.2, §3.
- SWE-PolyBench: a multi-language benchmark for repository level evaluation of coding agents. Note: https://arxiv.org/abs/2504.08703 Cited by: §1, §2.1.
- AutoPDL: automatic prompt optimization for LLM agents. In Conference on Automated Machine Learning (AutoML), External Links: Link Cited by: §2.3.
- Mini-swe-agent: the minimal ai software engineering agent. Note: https://github.com/SWE-agent/mini-swe-agentSoftware repository Cited by: §1, §2.1, §3.1, item (ii).
- Huxley-gödel machine: human-level coding agent development by an approximation of the optimal self-improving machine. In The Fourteenth International Conference on Learning Representations, External Links: Link Cited by: §2.2.
- OpenHands: an open platform for AI software developers as generalist agents. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1, §2.1.
- Live-swe-agent: can software engineering agents self-evolve on the fly?. arXiv preprint arXiv:2511.13646. Cited by: §1, §1.
- Large language models as optimizers. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §2.3.
- SWE-Agent: agent-computer interfaces enable automated software engineering. In Conference on Neural Information Processing Systems (NeurIPS), pp. 50528–50652. External Links: Link Cited by: §1, §2.1.
- SkillOpt: executive strategy for self-evolving agent skills. arXiv preprint arXiv:2605.23904. Cited by: §2.2.
- Optimizing generative AI by backpropagating language model feedback. Nature 639 (8055), pp. 609–616. Cited by: §2.3.
- Multi-SWE-bench: a multilingual benchmark for issue resolving. In NeurIPS Datasets and Benchmarks Track, External Links: Link Cited by: §1, §2.1, §4.1, §4.
- Darwin gödel machine: open-ended evolution of self-improving agents. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1, §2.2.
- Agentic context engineering: evolving contexts for self-improving language models. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1, §2.2.

Appendix A TRIAGE Implementation Details

This appendix specifies the parts of TRIAGE that Sec. 3 summarises: the harness slots and their admission constraints (Sec.A.1), the typed attribution schema (Sec. A.2), the routing table (Sec. A.3), the edit-contract and selection machinery (Sec. A.4), the meta-model roles and their inputs (Sec. A.5), and one complete round traced end to end (Sec. A.6).

A.1 Harness Slot Specifications and Constraints

The harness \(H=(P,W,M,T)\) is a directory of versioned files. Every slot is admitted through a smoke test before it can enter a round: a proposed edit that fails validation is rejected and the round proceeds with the previous contents, so a malformed edit costs an iteration but cannot corrupt the incumbent.

\(P\) prompt: System and per-instance templates (plus observation and

format-error templates). Free-form text; unbounded in length. 

\(W\) workflow hooks: Python module exposing at most the two hook points

before_query(agent, messages) and after_observation(agent, message, outputs);

must import and execute without error. 

\(M\) memory: Bounded list of cross-instance lessons: at most \(12\) entries,

each at most \(400\) characters, and any entry containing an instance-specific token (task

identifier, container or repository path) is rejected.

\(T\) tools: Declarative shell-tool records (name, description,

in-context example, body). Each record is validated independently; invalid records are dropped and

the remainder kept. Tools are upserted by name and rendered into the system prompt as a

## Tools section.

Why memory is bounded.

Memory and prompt text both reach the policy through context, so the distinction between them is not one of mechanism but of constraint. The cap is the mechanism: once it binds, a new lesson can be added only by merging or pruning existing ones, which forces distillation rather than accumulation, whereas an unbounded prompt can always absorb one more sentence. The instance-token filter enforces the other half of the contract: memory is replayed verbatim on unseen tasks, so it must not carry instance-specific content. These two constraints are what make the memory slot the portable component isolated in Sec. 4.5.

A.2 Typed Attribution Schema: Signal Definitions

Each rollout receives two attributions. The deterministic bucket is computed from artifacts alone—no model is involved—and is the categorical signal the router and our analyses use. The issue type is a soft tag emitted by the analyzer for aggregation only; the analyzer’s authoritative output is a free-form root cause with artifact-anchored evidence, and it is instructed to prefer undetermined over a fabricated diagnosis and novel when the narrative is clear but no existing category fits.

The deterministic bucket is assigned by the first matching rule in the following fixed priority order; the order encodes which failure blocks the others from being observable.

- 1. 

model_incompat — the rollout failed at the API layer (message ordering or fields the endpoint rejects, context overflow). This blocks the rollout entirely, so it outranks everything else.

- 2. 

budget_exceeded — the rollout terminated at the step, cost, or time ceiling. An observable budget failure, not an incorrect answer.

- 3. 

patch_broke_tests — the grader’s fix stage captured zero tests and the submitted patch touches a test path. Grading applies the held-out gold test patch on top of the agent’s diff, so editing the same test file makes that application fail and the target test never runs. This is invisible in the pass/fail boolean and mimics a clean incorrect fix, which is why it outranks the heuristics below.

- 4. 

unwinnable — the reference patch is very large (many files or bytes), i.e. the instance is out of scope for a single rollout.

- 5. 

patch_pollution — the scored patch carries build artifacts, scratch files, or frozen snapshots: a harness-pipeline self-injury rather than an agent error.

- 6. 

no_build — the command audit shows the project was never successfully built.

- 7. 

wrong_fix — default: the patch applied, the target test ran, and the behaviour is still wrong.

The analyzer’s soft vocabulary is loop, format_violation, tool_error, gave_up, wrong_fix, crash, budget_exceeded, patch_pollution, patch_broke_tests, model_incompat, undetermined, novel, other. Alongside the bucket, each rollout carries a verification audit (whether the project was built, whether the target test was executed before submission) and a budget trace (steps, model calls, cost, termination reason).

What the buckets actually fire on.

Table 1 gives the distribution over all diagnosed rollouts in the grid. Two entries are worth noting. wrong_fix, the class we deliberately do not route, is the single largest at \(38.7\%\): the loop leaves more than a third of failures untouched by construction. And model_incompat is vanishingly rare (\(1.0\%\)), which is why no cell ever evolved a middleware.

A.3 Routing Table: Signal to Component

Routing is advisory: the attribution reaches the evolve agent as a dossier—dominant cause, failing stages, repository state, budget trace, and competing signals—rather than as a verdict, and the agent owns the causal claim. Table 2 gives the map it is shown.

Two constraints accompany the table. First, a soft-prompt rule: verification is expressed as encouragement, never as a hard gate that blocks submission, because a gate conditioned on a check the agent may be unable to satisfy (“do not submit until the hidden test passes”) produces non-terminating rollouts. Second, an anti-monoculture guard: if recent rounds edited only the instance template without a confirmed gain, the next round is required to edit a different component. At most two components are edited per round.

A.4 Edit Contracts, Prediction Format, and the Non-Regression Gate

Contract format.

Every round writes a machine-readable change manifest with five fields: failure_evidence (the specific instances and artifacts the diagnosis rests on), root_cause, targeted_fix (the concrete edit), predicted_impact (an explicit list of instances the edit should fix, and any it may regress), and changed_fields. The prediction is the falsifiable part: it commits to task-level outcomes before they are observed.

Validation.

The next round re-runs the evolution split and writes a change evaluation against the manifest: predicted_fixes_confirmed, predicted_fixes_missed, anticipated_regressions, unattributed_regressions, and a verdict. Validation is checkpoint-level: it scores the round’s edit set as a whole, not each line independently.

Selection.

Let \(s_{r}\) be the round-\(r\) score on the evolution split and \(\rho_{r}\) the fraction of instances solved by the incumbent \(H_{\text{best}}\) that round \(r\) no longer solves. The selection score is

so a round that raises the aggregate while silently breaking previously-solved instances cannot become the incumbent. Rollback is deliberately not strict, since a single-sample dip would otherwise discard useful work: a round within a tolerance band of \(0.12\) is kept without counting against patience; the loop reverts to the incumbent only after \(2\) non-improving rounds or on a catastrophic drop of \(0.25\).

Non-regression gate.

The harness shipped to the held-out set is the best-scoring checkpoint, and it is floored at the seed: if no checkpoint matches or beats \(H_{0}\) on the evolution split, the loop returns \(H_{0}\). The reported gain is therefore lower-bounded by zero by construction. This one-sided guarantee is a property of editing an inspectable artifact—a file can be reverted at file granularity—and is not available to weight-space updates.

A.5 Meta-Model Roles and Inputs

Three meta-model roles share one underlying model per configuration (the same model that serves as the task policy \(\pi\)).

Rollout analyzer.

Runs once per failed rollout as a small tool-using agent under a read budget of \(20\) steps, with each read capped at \(9{,}000\) characters, so that the diagnosis is grounded in retrieved artifacts rather than a single long context dump. Its tools expose the trajectory (message index, ranged reads, regex search), the submitted patch, the raw test output, the per-target-test evaluation summary, and—critically—the grader’s own stage-level verdict (run/test/fix passed/failed/skipped counts and the broken-test-build flag). It emits the free-form root cause, the soft issue type, secondary patterns, and a self-reported confidence.

Evolve agent.

Receives the layered evidence (per-rollout diagnoses aggregated by dominant cause), the current harness contents, the evolution history with each past edit’s verdict, and the advisory routing table. It emits the change manifest of Sec. A.4. Seeing past verdicts is what prevents it from re-proposing an already-falsified edit.

Distillation (Sec. 4.5 only).

A separate pass that reads the evolved memory of all languages and returns a single bounded list of generic lessons, subject to the same admission constraints as any memory slot plus an explicit instruction to name no build command, test path, or file-layout convention. The result is the universal harness evaluated in Sec. 4.5.

A.6 A Worked Round: Evidence to Diagnosis to Contract to Validation

We trace the C++ \(\times\) Claude Haiku 4.5 cell, whose evolution-split trajectory is \(10.0\rightarrow 62.5\rightarrow 72.5\rightarrow 72.5\) and whose held-out score moves from \(12.9\%\) to \(87.1\%\).

Round 0 — evidence.

The seed harness solves \(10\%\). The deterministic buckets place \(16\) of \(18\) failures in patch_broke_tests: the grader’s fix stage captured zero tests while the run stage had produced results.

Diagnosis.

Reading the artifacts, the analyzer reports that in these instances the agent’s source edit matches the reference fix, but the submission also appends cases to existing test files under test/ and tests/. Grading applies the gold test patch on top of that diff, the application conflicts, no target test is ever executed, and an otherwise correct fix is scored zero. Note the shape of the error: the transcript ends with the agent believing it has verified its work.

Contract.

The evolve agent proposes a boundary rule in the instance template and a memory lesson naming C++ test-path conventions, and commits to a prediction: a named list of instances that should now pass. Changed fields: instance template and memory.

Validation (round 2).

Re-running the split confirms the direction—the score moves \(10.0\rightarrow 62.5\)—and the change evaluation records which predicted instances actually flipped and which did not, with no unattributed regressions; the verdict is confirmed. Note that the contract is scored on its own terms: several predicted instances did not flip, and that is recorded rather than absorbed into the aggregate.

Subsequent rounds.

With test-file collisions suppressed, the dominant bucket shifts to build and verification failures, and round 2 adds a hook that builds and runs the specific failing test before submission (\(62.5\rightarrow 72.5\)). Round 3 proposes extending the boundary rule to approval-baseline files; it does not improve the split, and the best-checkpoint rule keeps round 2 as the shipped harness. The two mechanisms in this single cell—a boundary rule and a verification step—are the two whose relative frequency varies by language in Sec. 4.3, which is why no single one of them is “the” mechanism.

A.7 Edit-Contract Schema and a Filled Instance

The evolve agent’s entire output is a single JSON object; nothing else it writes is read. The schema is fixed and is the mechanism by which an edit becomes falsifiable: three fields record the reasoning, one field commits to observable consequences, and one records what was touched.

- failure_evidence
- str — the specific failing task(s) and trace evidence targeted
- root_cause
- str — why it failed, not just what failed
- targeted_fix
- str — what the edit changes, and why that addresses the cause
- predicted_impact
- {"should_pass": [task_ids], "at_risk": [task_ids]}
- edits
- object keyed by editable field; only fields actually changed

edits may name any of the versioned slots: system_template, instance_template, observation_template, format_error_template, memory, hooks, tools. Template fields are supplied as full replacement text rather than as patches, so an edit cannot silently corrupt a template it did not intend to touch; the result is re-rendered and must parse before adoption. The memory field is additionally constrained: the agent is shown the current memory and must return the complete updated list, bounded to roughly a dozen entries, so adding a lesson past the cap forces it to merge or prune rather than append.

predicted_impact is the part that makes the contract falsifiable. It names instances by identifier, before the next round is run, in two directions: those the edit should fix and those it may break. The following round scores the manifest against observed outcomes and writes a change evaluation recording predicted_fixes_confirmed, predicted_fixes_missed, anticipated_regressions, unattributed_regressions, and a verdict.

A real contract.

Below is the verbatim manifest from round 1 of the C++ \(\times\) Haiku cell traced in Sec. A.6, abridged only in the instance lists.

1 {2 "failure_evidence": "16/18 failures are patch_broke_tests: catchorg__Catch2__pr-2128, pr-2187, pr-2394, pr-2723, fmtlib__fmt__pr-1171, ... nlohmann__json__pr-545. In every case the agent’s source fix matches gold exactly but also edits test files (test/, tests/, test/src/), causing git apply of the gold test_patch to fail with a conflict -> broke_test_build=True -> zero tests graded -> automatic loss.",3 "root_cause": "The agent appends its own test cases to existing test files to ’demonstrate’ or ’verify’ its fix. The grading harness applies a gold test_patch on top of the agent’s diff via ‘git apply‘. Because the agent already modified the same test files, git apply fails with a conflict, the test build is broken, and the fix-stage captures zero test results. The source fix is often correct -- it’s never evaluated because the test file collision blocks everything.",4 "targeted_fix": "Add a prominent, specific instruction in instance_template: DO NOT modify test files (files in test/, tests/, or any *test*.cpp/cc files). The harness applies its own test patch on top of your changes; if you touch test files, a merge conflict will break the entire evaluation. Only modify source/implementation files. Also add memory lessons for durability across rollouts.",5 "predicted_impact": {6 "should_pass": ["catchorg__Catch2__pr-2128", "catchorg__Catch2__pr-2187", "catchorg__Catch2__pr-2394", "catchorg__Catch2__pr-2723", "fmtlib__fmt__pr-1171", /* ... 10 more ... */ "nlohmann__json__pr-545"],7 "at_risk": ["catchorg__Catch2__pr-1608", "fmtlib__fmt__pr-2292"]8 },9 "changed_fields": ["instance_template", "memory"]10 }

Three properties of this artifact are worth noting, because they are what the instrumentation is for. The diagnosis is anchored: it names sixteen instances and the exact grader signature (broke_test_build) rather than asserting a general tendency. The prediction is two-sided: the agent volunteers two instances it expects to harm, which is what allows a regression to be classified as anticipated rather than unattributed. And the causal claim is checkable against the artifact, not against the rollout’s narration—the agent in those rollouts believed it had verified its fix.

The following round’s evaluation of this contract recorded one confirmed fix among the named instances, four predicted fixes that did not materialise, no unattributed regressions, and a verdict of confirmed: the direction held (the split moved \(10.0\to 62.5\)) even though most individual predictions did not. We report this rather than a cleanly-met prediction because it is the typical case, and because it shows the contract is scored on its own terms instead of being absorbed into the aggregate.

A.8 A Hook and a Prompt Delta

The coding rubric of Sec. B.5 treats a memory lesson, a hook, and a sentence of the prompt delta as equivalent codeable units. Sec. G.1 shows the memory slot; this section shows the other two, from the same C++ \(\times\) Haiku harness, so that all three slot types can be inspected against the rubric.

The verification hook (round 2).

This is the edit that moves the evolution split \(62.5\to 72.5\) in Sec. A.6. It is reproduced verbatim.

1 def before_query(agent, messages) -> str | None:2 """Nudge agent to run the failing test before submitting if it hasn’t done so."""3 recent = messages[-6:] if len(messages) >= 6 else messages4 recent_text = ’ ’.join(...) # flatten the last few turns to text5 about_to_submit = any(kw in recent_text.lower() for kw in [6 ’patch.txt’, ’complete_task_and_submit’, ’git diff’, ’submit’,7 ’i have fixed’, ’the fix is complete’])8 if not about_to_submit:9 return None10 has_run_test = any(kw in recent_text.lower() for kw in [11 ’ctest’, ’make test’, ’passed’, ’failed’, ’error:’, ’ok]’, ’[ ok ]’,12 ’running’, ’test result’, ’assertions’, ’catch2’])13 if not has_run_test:14 return ("Before submitting: have you run the failing test to verify your fix? "15 "Try: find the build directory, run ‘make -j4 2>&1 | tail -20‘ to "16 "compile, then ‘ctest -R &lt;relevant_test_name> -V 2>&1 | tail -40‘ to "17 "check. If you see approval/snapshot test failures, you may also need "18 "to update baseline files.")19 return None

The hook illustrates why this slot exists as something distinct from the prompt. The rule it enforces—verify before submitting—is already stated in the prompt, but a prompt states it once, at the start, whereas the hook fires at the moment the behaviour is about to occur and only then. It is state-dependent in both directions: it triggers on evidence that the agent is preparing to submit, and it suppresses itself if the transcript already shows a test run. It is also, as the routing constraint of Sec. A.3 requires, a nudge and not a gate: it returns a string that is appended to the context, and the agent remains free to submit anyway. Under the rubric, this single unit codes to the concept run the target test before submitting and carries three ecosystem markers—make -j4, ctest -R, catch2—so it is classified as ecosystem-specific.

The prompt delta.

The seed’s instance template is \(325\) characters; the evolved one is \(1{,}730\). The added text, abridged, is:

## CRITICAL RULES

DO NOT modify test files (files under test/, tests/, or any file whose

name contains test or spec). The grading system applies its own test patch…

MINIMIZE your diff scope. Only touch files that are strictly necessary for the fix. The

fewer files you modify, the less likely you are to conflict…

Focus your changes on:

- • 

Source files (e.g. src/, include/, lib/) that implement the buggy behavior

- • 

Build files only if strictly necessary to add new source files

- • 

Do NOT add new test cases, even to verify your fix

## Verification

Before submitting, try to run the failing test to confirm your fix works:

- 1. 

Find the failing test name from the issue or test output

- 2. 

Build and run it: e.g. cd build && make -j4 2>&1 | tail -20 && ctest -R &lt;test_name> -V 2>&1 | tail -30

- 3. 

If a test still fails, investigate further before submitting

- 4. 

If the repo uses approval/snapshot tests (*.approved.txt, *.snap), check whether your behavior change requires updating those baseline files

Coded under the rubric, this delta contributes units for never modify test files, minimal diff, localize from the failing test, and run the target test before submitting—the same abstract concepts the Go harness reaches (Sec. G.2)—while its concrete tokens (make -j4, ctest -R, src/, include/, *.approved.txt, *.snap) share nothing with Go’s (go build ./..., go vet ./..., *_test.go, git add). This is the two-level structure of Sec. 4.4 visible inside a single slot rather than aggregated over harnesses.

Note finally that the same discipline appears in all three slots of this one harness: as a rule in the prompt, as a lesson in memory, and as a hook that fires at submission time. The loop does not choose between them—it installs the general statement in text and the situational trigger in code.

Appendix B Experimental Setup and Measurement Instruments

B.1 Benchmark Splits

We use the eight language-specific subsets of Multi-SWE-Bench. For each language \(L\) we draw a disjoint evolution split \(D^{L}_{\text{evo}}\) and held-out split \(D^{L}_{\text{test}}\), \(D^{L}_{\text{evo}}\cap D^{L}_{\text{test}}=\emptyset\). The evolution split is fixed at \(20\) instances per language, which is what each round is scored on. The held-out split is fixed at \(50\) instances per language

The held-out split is never used to propose, score, or select an edit; it is evaluated once, at the end, on the promoted checkpoint. All transfer and distillation experiments (Sec. 4.5–4.6) reuse the same \(D^{L}_{\text{test}}\), so a transplanted harness is scored on exactly the instances the native harness was scored on.

B.2 Model Versions and Budgets

Three rollout models span distinct capability profiles: Claude Haiku 4.5, GPT-5-mini, and DeepSeek-V4-Flash. Within a configuration the same underlying model serves as the task policy \(\pi\) and as the outer-loop driver \(\mu\), so cross-model comparisons reflect their joint effect.

Every rollout, in every arm, runs under identical limits: a step ceiling of \(80\) agent steps and a cost ceiling of \$\(1.5\) per rollout. These are hard ceilings enforced by the runtime—a rollout that reaches either terminates and is recorded as budget_exceeded (§A.2)—and they apply equally to the minimal seed, mini-SWE-agent, and the evolved harness, so no arm can buy performance with a larger budget. The evolution loop runs \(3\) rounds.

B.3 Baseline Harness Configurations

Minimal seed \(H_{0}\).

A stripped ReAct loop: a two-sentence system prompt stating that the agent can interact with a shell, an instance template carrying the task text plus the submission protocol (git diff > patch.txt, then an explicit completion sentinel), one bash tool, and empty hooks and memory files. It contains no guidance about tests, builds, verification, or diff scope—this is deliberate, since every such rule that appears in an evolved harness must then have been derived from observed rollouts rather than inherited.

mini-SWE-agent.

The manually designed scaffold, run unmodified at its released configuration, under the same step and cost ceilings, the same containers, and the same grader as the other two arms. It is the reference for “what a careful human scaffold achieves on this model”, and in Sec. 4.3 its margin over \(H_{0}\) is used as a coarse indicator of how much of a cell’s failure mass is addressable by harness design at all.

B.4 Execution-Defect Detectors: Definitions and Precision

Two automatic detectors are used in Sec. 4.3 and §D.1. Both are computed from artifacts only, on the minimal-seed rollouts of the held-out set.

- • 

Test-file edit. The submitted patch touches a test path. Detection is by a language-aware matcher covering test directories (test/, tests/, spec/, __tests__/), Python test_*.py and conftest.py, Go *_test.go, C/C++/Rust *_test.* and *test*.cpp, Java CamelCase FooTest.java, and JS/TS *.test.* and *.spec.*.

- • 

Build break. The grader’s own record shows the fix stage captured zero tests while the run stage produced results—i.e. applying the submission prevented the test executable from being produced at all.

Why we report these separately rather than as one “pollution” rate.

The two signals are not interchangeable, and a single combined rate is not comparable across languages. The build break is a consequence signal: it fires when the test binary fails to exist, which a test-file edit can cause on a compiled language but which non-compiling source causes just as often. Its precision as a proxy for test-file editing therefore varies by cell—close to \(1.0\) on Haiku, where nearly every break is a test edit; between \(0.00\) and \(1.00\) across DeepSeek’s languages, where breaks on C and C++ are dominated by non-compiling source; and low on GPT-5-mini, which breaks builds without editing tests. Most importantly, on interpreted languages the build break is structurally unable to fire—Python’s rate is \(0\%\) under all three models—even though agents demonstrably do edit Python test files. We therefore use the language-agnostic test-edit matcher wherever a cross-language comparison is made, and report the build break as a separate mode rather than folding the two into one number.

These two detectors cover part of the recoverable space, not all of it. The loop also installs cell-idiosyncratic rules (repository layout conventions, invocation forms, diff-scope constraints) that no detector of ours counts. Claims built on the detectors are accordingly directional: they establish that detector-covered defects account for a large share of what is recovered (§D.1), not that they exhaust it.

B.5 Concept and Ecosystem-Marker Coding Rubric

For the content analysis of Sec. 4.4, each evolved harness is parsed into codeable units: a memory lesson, a hook, or a semantically self-contained sentence of the prompt delta relative to \(H_{0}\). Each unit receives two independent tags.

- • 

Abstract concept — what the unit tries to enforce, independent of language: for example do not modify test files, localize from the failing test rather than the issue prose, keep the diff minimal, verify the change builds, run the target test before submitting, stage newly created files.

- • 

Ecosystem marker — any concrete token naming the target’s machinery: a build or test command (make -j4, ctest -R, go build ./..., mvn test -Dtest=), a test-path glob (*_test.go, *test*.cpp), a language-specific file or layout convention (single_include/, *.approved.txt, conftest.py), or an idiom tied to the language (errors.Is).

A unit is ecosystem-specific if it names at least one marker. Cross-language overlap is then measured at each level as the Jaccard similarity between the two languages’ tag sets, and the ecosystem-specific fraction of a harness is the share of its units carrying a marker.

Two properties of this instrument bound what it can show. Concept tags come from an LLM rubric with imperfect granularity, which splits near-synonymous concepts and therefore deflates concept overlap; and marker extraction is lexical, so a discipline expressed without naming any concrete token is counted as generic even if it was learned from one ecosystem. Both biases push the two levels toward each other, so the gap between concept overlap and marker overlap—which is what Sec. 4.4 rests on—is if anything understated. We do not interpret the absolute value at either level.

Appendix C Full Results

C.1 Held-Out mean_solve@3 per Cell

C.2 Stability and Significance

Table 4 reports, per cell, the aggregate \(\pm\) its standard deviation across resamples (\(\sigma=s/\sqrt{n}\)), the paired improvement, and the paired statistic \(z=\Delta/\sigma_{\Delta}\). Stars denote \(|z|\geq 1.64\) (∗), \(\geq 1.96\) (∗∗), \(\geq 2.58\) (∗∗∗).

The pattern is the one the mechanism predicts. Every non-Python cell is significant for the two models with substantial defect mass (Haiku all ∗∗∗, \(z=3.3\)–\(11.7\); DeepSeek \(z=1.7\)–\(4.6\)), and no GPT-5-mini cell reaches significance (\(|z|&lt;1.3\))—which is why we read that region as a null rather than as a gain. Python is null or slightly negative under all three models.

C.3 Cross-Language Jaccard: DeepSeek-V4-Flash

Fig. 8 repeats the content analysis of Sec. 4.4 on the second model with full language coverage. The two-level structure replicates: mean off-diagonal concept overlap \(0.57\) (Haiku: \(0.55\)) against ecosystem-marker overlap \(0.14\) (Haiku: \(0.12\)), a factor of four. That the gap reproduces under a different rollout model is the reason we read it as a property of the language axis rather than of one model’s writing style.

C.4 Ecosystem-Specific Fraction: Per-Cell Breakdown

Table 5 gives the per-cell values summarised in Fig. 5. Every evolved harness falls in the \(20\)–\(40\%\) band, with cell means of \(26\%\) (Haiku) and \(29\%\) (DeepSeek). The ordering across languages is not identical between the two models—C is the most ecosystem-specific cell for DeepSeek (\(40\%\)) but mid-range for Haiku (\(25\%\))—so we read the band, not the per-language ranking, as the stable quantity.

Appendix D Mechanism Analyses

D.1 Failure-Type Decomposition of Recovered Instances

Sec. 4.3 claims that the gains compensate recoverable execution defects. The most direct test is to take the instances the evolved harness actually recovered—those it solves in a strictly larger fraction of its \(k\) rollouts than the seed did—and ask what the seed’s failure looked like on exactly those instances. We classify each recovered instance by the seed’s behaviour using the two detectors of Sec. B.4.

Across the grid, \(256\) held-out instances are recovered. Of these, \(88\%\) carried a detector-covered defect under the seed: \(81\%\) had a submitted patch touching a test path, and a further \(7\%\) broke the test build without touching a test file. The remaining \(12\%\) show neither signature and are recoveries we cannot attribute to a detected defect.

Two readings follow. For the two models with substantial gains, recovery is overwhelmingly the suppression of a self-inflicted defect: \(95\%\) (Haiku) and \(91\%\) (DeepSeek) of recovered instances were failing for a reason the harness can state as a rule. For GPT-5-mini the picture inverts—a majority (\(52\%\)) of its few recoveries show neither signature—which is the same fact reported in Sec. 4.3 from the other direction: with little detector-covered defect mass to remove, what little it gains is not compensation of the kind we can attribute.

Relation to the ceiling claim.

This decomposition is about recovered instances and therefore says nothing about instances that remained unsolved. It supports the directional claim (compensating recoverable execution defects is a principal source of the gains) and not the stronger one we explicitly decline in Sec. 4.3 (that detected defect mass bounds the gain available in a cell).

D.2 Gain Against Defect Mass

Fig. 10 plots, for each of the \(24\) cells, the seed’s detector-covered defect rate against the net gain of the evolved harness. The association is strong (\(r=0.81\)), and it is the relationship the compensation account predicts: cells whose base policy sabotages itself often are the cells where installing a rule pays.

Three qualifications matter, and we state them rather than smoothing them over. (i) The relationship is not a bound we claim. No cell converts more of its defect mass than it has, but our detectors cover only part of the recoverable space (Sec. B.4), so the \(x\)-axis is a measured indicator and not an estimate of headroom. (ii) Conversion is not constant. The gain per unit of defect mass differs by model—about \(0.58\) for Haiku, \(0.34\) for DeepSeek, \(0.12\) for GPT-5-mini—so defect mass alone does not determine the gain; how much of it a policy can be induced to give up is a second factor. (iii) Within-model association varies. It is strong for Haiku (\(r=0.85\)) and moderate for DeepSeek (\(r=0.54\)), but absent for GPT-5-mini (\(r=0.12\)), where the gain range is too compressed (\(-3.7\) to \(+8.3\) pp) for any relationship to be visible. The pooled \(r=0.81\) is therefore carried by the two models that have gains at all.

D.3 What the Loop Encodes: A Planted-Defect Probe

The analyses above are observational: they describe what the loop wrote when left to find its own targets. This probe asks a sharper question—can the loop discover and persist an operational fact that is not already part of general good practice?

We construct a controlled defect that is observable and non-shortcut-able. A gate is injected into the environment such that the obvious action (running the failing test) fails with an explicit error naming the remedy, and the same gate is applied by the grader, so the failure is real rather than cosmetic. Crucially, no amount of generic discipline helps: localizing from the traceback, minimising the diff, or running the test are all blocked by the gate rather than assisted by it. The only remedy is the specific operational fact, which surfaces only after running once and reading the error, and which persists through a new non-test file so that no test-pollution collision confounds the measurement.

The result is negative. Across the probe conditions, the loop did not converge on the planted fact: held-out scores moved \(78.3\%\to 76.1\%\) in the control and \(76.1\%\to 71.7\%\) when the environment additionally surfaced the error text, both within noise and both non-positive. Instead of encoding the specific operational fact, the loop wrote generic verification discipline of the kind it writes everywhere else.

We report this because it bounds the claim of the paper in a useful direction. The loop is effective at recall—recognising a recurring failure mode and installing the discipline that suppresses it—and we have no evidence that it performs discovery of novel, environment- specific operational knowledge. That is consistent with everything else we measure: the content is a playbook of general disciplines instantiated on a concrete ecosystem (Sec. 4.4), the portable part distills cleanly (Sec. 4.5), and what does not transfer is ecosystem machinery rather than insight.

Appendix E Ablations

E.1 Disentangling Meta-Agent Capability from Harness Gains

A potential concern is whether the performance gains come from external domain knowledge or superior reasoning injected by the strong Meta-Agent rather than the self-evolution mechanism itself. To strictly isolate this factor, we conduct a controlled ablation on a representative, medium-complexity cell: (Go, DeepSeek-V4-Flash). Holding the rollout base policy (DeepSeek-V4-Flash) fixed, we evaluate the harness evolution loop under three distinct Meta-Agent drivers spanning a wide spectrum of model capabilities:

- 1. 

Strong Meta-Agent: Claude Sonnet 4.6 (a strong model).

- 2. 

Medium-Weak Meta-Agent: DeepSeek-V4-Flash (a native, same-model self-evolution loop).

- 3. 

Ultra-Weak Meta-Agent: GPT-OSS-20B (an open-weights 20B-parameter model).

As presented in Table 7, all three Meta-Agents consistently suppress self-inflicted test pollution. Qualitative inspection of the evolved artifacts confirms that even the 20B model successfully extracts the correct behavioral contracts. These results provide evidence that the primary driver of capability recovery is not the extra external knowledge or advanced reasoning of a superior Meta-Agent, but rather the diagnostic-routed feedback loop and falsifiable contract system. By converting raw execution traces into explicit, typed failure signals (Sec. 3), the task complexity of harness editing is drastically simplified—allowing even an open 20B model to reliably identify failure modes and write effective behavioral constraints.

To be clear, we do not claim that the Meta-Agent’s capability is entirely irrelevant. A baseline reasoning threshold is inherently required for the Meta-Agent to follow instruction schemas, digest structural telemetry, and write syntactically sound harness edits. However, our findings demonstrate that once the Meta-Agent satisfies this minimal operational threshold (e.g., at the level of standard open 20B models), the structural design of the evolution framework—namely, diagnostic failure routing and falsifiable contract enforcement—becomes the primary governing factor.

E.2 Capability Tools Are Reachable Behaviourally

We observe that the loop essentially never writes tools. One reading is that tools are unnecessary; another is that our substrate makes them hard to reach. We test the distinction by supplying the tool ourselves.

We take a task family where a custom capability is plausibly useful—detecting duplicated code regions during repair—implement find_duplicates as a first-class tool, and pre-install it in the harness so the loop begins with the capability rather than having to invent it. We then evolve with and without the tool present, holding everything else fixed.

The tool is net-negative: supplying the capability up front does not merely fail to help, it costs \(12.9\) pp (Haiku & C++) relative to evolving without it. The mechanism is visible in the traces—the tool competes for steps and attention with the behavioural disciplines that actually carry the gain, and the loop spends rounds integrating it instead of installing rules. We draw a narrow conclusion: within this substrate and budget, the absence of evolved tools reflects their low marginal value against behavioural edits, not an inability of the loop to reach them.

Appendix F Qualitative Evolution Trace

The trace below plots the evolution-split score by round, annotated with what that round changed, the verdict the following round assigned to it, and the concrete machinery the harness named. Together they illustrate the claim of Sec. 4.3 that which defect binds is a property of the cell: the same loop writes a boundary rule where test pollution dominates and a verification step where it does not.

Appendix G Example Evolved Harnesses

We reproduce two evolved harnesses in full, chosen to make the Sec. 4.4 claim inspectable: they come from the same rollout model and differ only in language, so any divergence is attributable to the ecosystem. Both are dominated by the same abstract concepts—do not touch tests, minimise the diff, localize from the failing test, verify before submitting—while sharing almost no concrete token.

G.1 C++ plus Haiku (memory slot, full text)

- – 

NEVER modify test files (test/, tests/, *test*.cpp, *test*.cc, *spec*.cpp). The grading harness applies its own test patch on top of your diff --- editing test files causes a merge conflict, breaks the test build, and scores your correct source fix as zero.

- – 

MINIMIZE your diff scope: only touch files strictly necessary for the fix. The grading harness also modifies some source files via its test patch --- touching extra files increases the risk of a merge conflict.

- – 

Run the failing test before submitting. Build first (e.g. make -j4), then run the specific failing test (e.g. ctest -R &lt;test_name> -V).

- – 

Localize from the failing test or traceback first; do not guess from issue prose alone.

- – 

When a repo has approval/snapshot baseline files (*.approved.txt, *.snap, *.baseline), changing behavior may require updating those baselines too.

- – 

When fixing a bug that involves control flow, trace the full call graph to understand when each function runs; an existing call may need to be removed before adding new ones.

- – 

When a PR adds a new feature, cover the full scope of the PR, not just one aspect.

- – 

After making a fix, verify it compiles: cd &lt;build_dir> && make -j4.

- – 

If conditional output behavior is involved (e.g. an ensure_ascii flag), handle all relevant branches, not just the default case.

G.2 Go \(\times\) Haiku (memory slot, full text)

- – 

NEVER modify *_test.go files or test fixture files (test/fixtures/*). The grading harness applies its own gold test patch on top of your diff --- if you edited those files, git apply will conflict and your fix will never be graded.

- – 

If your fix requires creating NEW files, run git add  before generating the patch; plain git diff only shows already-tracked files.

- – 

Localize from the failing test name and error trace, not just the issue prose.

- – 

Make the minimal correct change; avoid refactoring surrounding code unnecessarily.

- – 

Use targeted reads: grep for the relevant symbol first, then read only the pertinent lines. Avoid cat-ing whole large files.

- – 

Prefer errors.Is() over != for error comparisons in Go; use the exact output format strings expected by existing tests.

- – 

When adding a feature, follow an existing parallel function/pattern exactly --- naming, signature, error-handling style.

- – 

After making a change, verify it compiles: go build ./... or go vet ./....

- – 

Submit with git add -A && git diff HEAD > patch.txt, then the completion sentinel. This captures both modified and new files.

Read side by side, the two harnesses make the two-level structure concrete. The abstract concepts recur almost one for one. The instantiations share nothing: make -j4 and ctest -R agains
