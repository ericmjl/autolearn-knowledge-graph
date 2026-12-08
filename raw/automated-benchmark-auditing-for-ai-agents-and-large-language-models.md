---
type: "raw-source"
title: "Automated Benchmark Auditing for AI Agents and Large Language Models"
url: "https://arxiv.org/html/2605.26079"
url_aliases: []
url_sha256: "257f7d314158317d"
fetched_at: "2026-12-08T07:01:06Z"
fetch_status: "ok"
added: "2026-12-08T07:01:06Z"
---

# Automated Benchmark Auditing for AI Agents and Large Language Models

- What this is: Web page from arxiv.org, by Junlin Wang Affiliation Duke University, dated 1996-01-02.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How do audit/grading errors in benchmarks get caught automatically, and does auditing infrastructure catch new tasks?
- Link: <https://arxiv.org/html/2605.26079>

---

Automated Benchmark Auditing for AI Agents and Large Language Models
Junlin Wang
Affiliation: Duke UniversityFederico Bianchi
Affiliation: Together AIShang Zhu
Affiliation: Together AIFan Nie
Affiliation: Stanford UniversityYongchan Kwon
Affiliation: Together AIBhuwan Dhingra
Affiliation: Duke UniversityJames Zou
Affiliation: Together AIAffiliation: Stanford University
Abstract
Modern AI benchmarks operate at a complexity that outpaces traditional verification methods. Tasks authored by domain experts often contain implicit assumptions, incomplete environment specifications, and brittle evaluation logic that human annotation cannot reliably catch. We introduce Auto Benchmark Audit (ABA), an agentic framework that systematically audits individual benchmark tasks, uncovering issues such as hidden environment dependencies, specification gaps, and limited grading logic. We run ABA on a collection of frontier LLM benchmarks and previous NeurIPS publications, totaling 168 benchmarks across nine domains. Across this corpus, ABA identifies critical issues including ambiguous task design, execution environment conflicts, and incorrect ground truths in over 25.7% of the evaluated tasks. The precision of these automated audits is validated by expert review and independent third-party reports such as upstream PRs. Crucially, we demonstrate that these problematic tasks severely distort capability assessments for agents and LLMs: filtering out these tasks with issues shifts model rankings and increases average performance on SWE-bench Verified and Terminal-Bench 2 by 9.9% and 9.6%, respectively. We release the agentic tool and all task annotations to support the future development of frontier benchmarks.
Scientific progress depends on the trustworthiness of its measurement instruments. In Artificial Intelligence, those instruments are benchmarks. If we cannot trust the methods we use to verify progress, our ability to define progress is undermined.
The AI community has long recognized the value of auditing benchmarks. Over the past decade, benchmark quality was maintained through sustained manual effort in different fields. Natural Language Inference is the canonical example: Gururangan et al. (2018) exposed systematic annotation artifacts introduced by crowd workers in the SNLI and MNLI benchmarks. The same pattern held in knowledge graph completion: Akrami et al. (2020) showed that data redundancy and test leakage in widely-used benchmarks caused accuracy to be largely overestimated. In each case, sustained manual effort was sufficient to identify and correct the problem, because the benchmarks themselves were within reach of generalist human effort.
Modern benchmarks like SWE-bench (Jimenez et al., 2024) and Terminal-Bench (Merrill et al., 2026) sit behind containerized environments, multi-stage evaluation harnesses, and grading logic that depends on runtime state. Tasks are contributed by domain experts who, paradoxically, are the least likely to make their assumptions explicit: they take critical context for granted, leaving setup requirements, environment specifications, and task constraints incomplete in ways invisible to them. Generalist annotation cannot fill this gap, and scaling up human effort does not solve a problem that is fundamentally one of expertise and coverage.
We introduce Auto Benchmark Audit (ABA), an agentic framework for systematic issue detection in LLM benchmarks. Given a benchmark (i.e., its repository, dataset, and, when available, recorded agent trajectories), ABA provides structured findings under a single schema, each citing the file path from which it is drawn. A deterministic evidence collector resolves each benchmark’s heterogeneous artifacts into a uniform manifest. The framework is benchmark-agnostic and operates across agentic, patch-based, and static-QA benchmarks within a unified protocol. We apply ABA to nine benchmark domains spanning over thirty thousand tasks, validate findings through upstream pull requests and independent human review, and release the full audit record as a public artifact. Beyond rediscovering known issues, ABA discovers more problematic benchmark tasks that include hidden environment conflicts, implicit specification gaps, or brittle evaluation logic, examples of which can be seen in Figure 1.
Building a high-quality benchmark is hard, and the issues ABA identifies are not indictments of the teams who built them: they are the natural residue of the complexity of the current state of AI progress. We hope ABA can serve as a practical hardening tool: a way to catch what expert eyes miss, and to treat benchmarks as the living artifacts they need to be. In summary, our contributions are:
1.
An agentic auditing framework. ABA combines static and trajectory auditing modes (analyzing benchmark artifacts directly vs. replaying recorded agent runs) with task-level audit scopes into a single benchmark-agnostic pipeline. The framework adapts to arbitrary evaluation harnesses and can suggest targeted fixes alongside each finding.
2.
Large-scale benchmark auditing and artifact release. We apply ABA across 168 benchmarks across nine domains and over thirty thousand tasks, releasing all audit findings, per-task evidence, and rubric annotations as a public artifact.
3.
Empirical validation of ABA findings. We confirm identified issues through upstream pull requests and meticulous manual reviews performed by domain experts. The framework presents task issues the even original authors had not previously identified, such as hidden environment dependencies, implicit specification gaps, and brittle grading logic.
2 Auto Benchmark Audit Overview
Auto Benchmark Audit (ABA) takes a benchmark (its name and URLs to the dataset or repository) and outputs structured records of the benchmark issues.
Figure 2 provides an overview of the pipeline, and the remainder of this section describes each component in detail.
Evidence Collector Agent
The first challenge in developing an automated benchmark auditing pipeline is how to handle highly heterogeneous configurations of existing benchmark tasks. Task representations vary drastically across benchmarks: they may appear as a directory of files in Terminal-Bench 2, as a task_patch embedded within a JSON in SWE-bench, or as simple (instruction, gold_answer) pairs for static QA datasets like HLE (Center for AI Safety et al., 2026) and GPQA (Rein et al., 2024). Furthermore, certain tasks require complex environmental dependencies, such as accompanying container images.
To handle this heterogeneity, ABA uses a deterministic manifest schema with an evidence collector agent shown in Figure2. The agent first downloads required files like GitHub repositories or Huggingface datasets. Then for each task, this agent maps heterogeneous benchmark artifacts into a unified representation. Lightweight data, such as instruction_text, is inlined directly, while heavyweight assets and execution traces are isolated via filesystem references (e.g., solution_ref, environment_ref, and trajectory_path). By abstracting away the underlying data structures, onboarding a new benchmark is reduced to providing a minimalist configuration containing the benchmark’s name and repository URL. The collector automatically adapts this source into the standardized ABA schema for agentic inspection, allowing us to scale the evaluation suite to 168 distinct benchmarks without any per-benchmark modifications to prompts, rubrics, or output schemas. The evidence collector agent prompt can be found in SectionC.2.
Auditor Agent
After evidence collection, an auditor agent is initialized with the task configuration and file paths pointing to the relevant repositories and datasets. Using shell tools, the auditor inspects these artifacts and analyzes the task guided by a standardized rubric (full prompt templates are detailed in Appendix C.3). This auditing procedure remains uniform across all task types, from static QA to multi-step agent environments.
The protocol runs in one of two modes that differ in what evidence is gathered:
(1) Static mode, where the auditor reads only the task definition — the instruction the agent would receive, the tests against which its solution would be graded, the evaluation configuration, etc., with no execution observed.
(2) Trajectory mode, where the auditor additionally reads recorded agent traces (trajectory_path) and the test output result (test_output_path), etc. enabling the auditor to identify runtime issues that static inspection cannot capture.
In Section 5, we show that the trajectory mode finds more issues than the static mode by leveraging intermediate execution traces and runtime behavior.
Audit Findings
As shown in Figure 2, each finding carries the following five fields.
(1) category: every identified issue is categorized along three independent axes, Instruction, Environment, and Evaluation. Detailed category definitions are shown in Figure3.
(2) severity: a 3-class score [0, 1, 2], where 2 denotes a major issue that renders the task unsolvable (e.g., conflicting instruction constraints), 1 denotes a minor issue that can be resolved with sufficient domain expertise, and 0 indicates no issue.
(3) evidence: the filesystem paths or artifacts supporting the claim;
(4) claim & why it matters: a natural-language description of the identified issue plus the downstream failure mode induced by the issue in the evaluation.
(5) suggested fix: a concrete change to the prompt, environment, or tests, in order to resolve the issue.
Finally, ABA findings are validated through cross-referencing with external evidence sources, including upstream pull requests, published papers and blogs, and expert manual review.
3 Auditing Benchmark Quality
3.1 Experiment Setup
To test the effectiveness of ABA, we draw benchmarks from two complementary sources: (1) Frontier Benchmarks
(Appendix B.1, Fig. 6): we take commonly used benchmarks from five recent frontier LLM releases.111
Anthropic Opus 4.7 (Anthropic, 2026), OpenAI
GPT-5.4 (OpenAI, 2026), Zhipu GLM-5.1 (GLM-5 Team, 2026), Moonshot
Kimi K2.6 (Moonshot AI, 2026), MiniMax M2.7 (MiniMax, 2026).
(2) NeurIPS 2025 accepted benchmarks: we collect and filter NeurIPS 2025 Datasets & Benchmarks Track accepted papers, more details of which can be seen in Appendix B.2. In total, 168 benchmarks are collected from these two sources, where we maximize task coverage as much as possible allowed by feasible budget constraints. The details are provided in Table4.
Benchmark filtering
We select benchmarks based on two primary criteria. First, the system under consideration must be general-purpose LLMs or LLM agents. Therefore, we exclude specialized domains or modalities, such as audio, embodied AI, and remote sensing. Second, each task needs to carry a verifiable ground truth (e.g. test suite, gold answer, or deterministic grader) which the audit rubric can operate on. Therefore, we exclude those with inherently subjective evaluation. We also exclude meta-evaluation benchmarks which assess evaluation methodologies. More details can be found in Appendix B.2.
Agent configuration
We run ABA through the Claude Code CLI with its default settings: Opus 4.7, default tool permissions (file read/write, bash, and search), and the default system prompt and agent loop. We fix the version at v2.1.96.
3.2 ABA Findings
According to Table 1, our static-mode audit of 168 benchmarks and 34,285 tasks reveals that 25.7 % of them carry major issues (severity 2) under the task-level rubric while 15.1% contain minor issues (severity 1) but no major issues, so less than 60% of the tasks remain clean (severity 0).
One task may have multiple issues, as reflected in Table 1, where the Issues column tallies the total number of major issues, while the Tasks column reports the number of unique tasks affected by at least one major issue.
Across benchmarks, the gap between the highest and lowest major severity percentage spans more than a factor of three. The Math domain sees the lowest major severity rate
(13.2% Major, 78.7% Clean), where tasks usually specify
numeric answers and deterministic graders, while no environments or test scripts
are required. The Coding domain is the second lowest with only 14.1% Major. In contrast, the Safety / Alignment (42.2% Major),
Medical (41.5% Major), and Professional (38.4% Major) domains display the highest major severity shares. Note that they account for 42.6% of tasks with major issues despite only 26.5% of all audited tasks. Qualitatively, the major issue shares associate strongly with the complexity of tasks’ environments and evaluation setups. Domains requiring intricate environments or nuanced grading protocols are more prone to unstated assumptions.
3.3 Issue Patterns across Domains
This subsection breaks down the major issue rate by issue types (instruction, environment, evaluation) and we discuss three main patterns across domains. Further, Figure4 illustrates the percentage decomposition and displays a representative subset of benchmarks from each domain.
Domains with deterministic evaluations are instruction-issue dominant.
When the evaluation method is based on deterministic checkers (e.g., a numeric answer, an exact-match string, or an option in multiple-choice questions), instruction ambiguity emerges as the primary failure source. The Math domain is a clear illustration, as 65% major issues are caused by instructions, with certain benchmarks exceeding 90% (e.g. IMOAnswerBench (Luong et al., 2025)). The Science domain follows a similar pattern, with instruction-issues accounting for 69% of total. In these two domains, over a quarter of the issues arise from evaluation setups such as incorrect gold references, while they exhibit the lowest rate of environment-issues, which is close to 0.
The safety and retrieval domains are evaluation-issue dominant.
The Safety and Retrieval domains are dominated by evaluation-based issues, which represent 51% and 57% of total, respectively. This can be attributed to the fact that tasks in these domains frequently require multi-faceted answers, so their evaluation suites necessitate complex grading mechanisms, such as LLM-as-a-judge and test rubrics. This introduces issues such as unreliable LLM judges and inadequate test coverage.
Environment-related errors associate with the complexity of execution requirements. While static-QA tasks naturally exhibit near-zero environment errors, domains requiring complex runtimes face severe vulnerabilities. Consequently, the Agentic, Professional, and Multimodal domains exhibit higher percentages of environment-based issues across all categories.
4 Validating ABA Results
Ground truth is extremely scarce in this domain, and it is a non-trivial task to find a clean test set for this type of problem. The experts who could produce one are typically the same people who authored the benchmarks, and the issues we care about are precisely those they might have overlooked. We therefore organize our validation around a hierarchy of evidence. At the top is what we call fixes in the wild: cases where practitioners independently decided an issue was serious enough to act on by issuing a fix PR or retiring a benchmark from evaluation entirely. These cases carry the strongest epistemic weight because the stakes are real and the motivation is not evaluative. Below them are two constructed ground-truth sources: the BenchGuard gold-issue sets for BixBench and ScienceAgentBench (Section 4.2), curated carefully but for auditing purposes, and an internal human-rater study on major issues found by ABA (Section 4.3).
4.1 Fixes in the Wild
Our strongest validation comes from cases where practitioners independently acted on benchmark issues without sight of our findings. We draw on two instances.
Maintainer fix PR (Terminal-Bench 2).
The Terminal-Bench 2 maintainers proposed a fix PR222https://github.com/harbor-framework/terminal-bench-2/pull/53 targeting 22 tasks. Four task fixes are simple due diligence fixes about task resources or oracle solutions (SectionD.1). Of the remaining 18 we decompose 21 individual issues. Our trajectory audit independently recovered 14 of these 21 issues under strict matching and 17 under partial matching. This yields a strict recall of 66.7% (81.0% partial) against the maintainers’ ground truth—a set of fixes they developed entirely independent of our findings (top row of Table 2). Precision measured only against PR #53 is 58.3 % / 70.8 %, but this is a lower bound because the PR is not exhaustive. ABA also flags 11 tasks outside the PR; on the seven Major tasks we review by hand, its 11 findings achieve 72.7 % strict and 81.8 % aligned-or-partial precision. The PR overlap therefore validates two contributions at once: ABA recovers many defects that maintainers independently fixed, and it surfaces additional real defects beyond the scope of that human review. Per-task lists for both sets are in Appendix D.1.
Research blog (SWE-bench Verified).
A recent OpenAI post explaining their decision to retire SWE-bench Verified from internal evaluation333https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ singles out two tasks – pylint-dev__pylint-4551 and sympy__sympy-18199 – as concrete examples of unreliable grading. Both present as major issues in our audit, flagged independently and without reading the blog post. This instance differs from the PR case in a consequential way: the action taken was not a patch but a retirement, meaning the practitioners judged the issues severe enough to abandon one of the field’s most-reported coding benchmarks entirely. This study underscores the practical value of ABA in identifying critical benchmark issues. For both cases, our auditor never queried Git histories, never fetched the related PR, and never executed web searches.
4.2 A Recent Study on Scientific Benchmarks (BenchGuard)
For a complementary check we turn to BenchGuard (Tu et al., 2026), which curates gold-issue sets for two execution-based benchmarks: ScienceAgentBench (Chen et al., 2025) and the
BixBench Verified-50 subset (Mitchener et al., 2025). We run ABA on the same two task sets and report alignment against the same gold issues using the same alignment judge, alongside the strongest single-model baseline BenchGuard reports (Claude Opus 4.6 in definition-only mode). We run ABA with Claude Opus 4.6 to ensure fair comparison to BenchGuard.
On ScienceAgentBench, ABA recovers 10/12 gold issues strictly and 11/12 with
partial credit, matching the Opus 4.6 baseline at both bars.
On BixBench, ABA’s strict recall improves over the BenchGuard single-model
baseline (62.5 % vs. 54.2 %) at matched partial recall
(79.2 %), and its precision is higher under both match criteria
(50.0 % / 71.4 % vs. 38.7 % / 67.7 %). The redundancy
column tells the same story from a different angle: BenchGuard tends
to emit multiple findings against the same gold issue (1.10\(\times\)
on BixBench, 1.64\(\times\) on ScienceAgentBench), while ABA reduces redundancy from 1.10\(\times\) to
1.05\(\times\) on BixBench and from 1.64\(\times\) to 1.40\(\times\) on ScienceAgentBench.
4.3 Manual Confirmation of Major Issues
To further validate the audit at the task level, we manually review a sample of 56 major issues
and 30 minor issues in static mode. They span across 12 frontier benchmarks, where current capability claims are
concentrated and a spurious finding would be most consequential (list of 12 benchmarks at SectionD.3). We also sample 25 major issues in trajectory mode from SWE-Bench Verified, as shown in
Table 3.
5 Trajectory Audit Analysis
Previous sections focused primarily on static-mode audits. We now examine the trajectory audit mode, which has access to richer information (e.g., runtime behavior and execution traces) and can therefore capture issues that are inaccessible from the static mode alone. This section compares the two audit modes and studies how trajectory-identified issues affect benchmark leaderboard rankings.
Trajectory mode identifies more major issues.
Figure 5 compares the static and trajectory audit modes across eight benchmarks. Trajectory mode consistently finds more major issues than the static mode on nearly every benchmark, along with a slightly larger overall non-clean share. Specifically, the trajectory mode flags 8.5% more major tasks (tasks that have at least one major issue) and 2.4% less minor tasks than the static mode on average across the 8 benchmarks. That is +6.1% more tasks flagged overall. Most of the gap comes from the major issues, suggesting that the additional runtime evidence available to the trajectory mode exposes more consequential issues (e.g., silent failure modes and environmental drift) that are inaccessible to the static mode alone.
Static and trajectory modes yield the identical audit results for many tasks.
Figure 5 also illustrates the degree of overlap between the two audit modes. We find the max-severity agreement444
We define max-severity agreement as the fraction of trajectory-identified major issues that are also flagged as major by the static mode. ranges from 29% to 63%, with the average of 53%. Here, we exclude aime due to its small sample size. The disagreement largely results from the available information difference: runtime contamination and environment drift emerge only in the trajectory mode, while metadata ambiguity and test-suite leakage are primarily visible from the static mode. Despite these differences, the substantial overlap suggests that static audits already capture many of the same high-severity issues identified by the trajectory mode, supporting the robustness of the static mode.
Audit results affect public leaderboard rankings.
We next investigate how benchmark leaderboard rankings shift when audit-flagged issues are removed. We consider the five benchmarks, namely dabstep, swe_bench_pro, swe_bench_verified,
tb2, swe_bench_multilingual, and evaluate the mean per-model ranking change. The overall mean lifts for trajectory audit is 10.5 percent when filtering both major and minor issues. In particular, mean lifts reach roughly 12.8 percentage points on Dabstep (Egg et al., 2025) when both major and minor issues are excluded, with several-point increases remaining even under the conservative major-only filter (see Figure 7). We also include an actual model ranking shift example in SectionE.3. These shifts indicate that audit findings can significantly affect leaderboard rankings. We defer to Appendix E the full per-benchmark figure and a hypothesis test that the trajectory auditor’s additional findings are not driven by agent failure.
6 Related Work
Our work intersects three lines of research: systematic critique of
benchmark validity, benchmarks for LLM and agent capabilities, and
LLM-based automated evaluation.
6.1 Benchmark Quality, Validity, and Critique
A growing body of work audits individual benchmarks to expose
issues that distort reported scores. Aleithan et al. (2024)
report 32.7% solution leakage and order-of-magnitude inflation
from weak tests in SWE-bench, Yu et al. (2025) find
5.2/7.7% of SWE-bench Verified/Lite tasks have insufficient tests, and Garg et al. (2025) show
benchmark mutation reveals over-fitting that inflates measured
capability. Beyond software engineering,
Lange et al. (2025) identify grading flaws in
KernelBench (Ouyang et al., 2025) that let agents bypass correctness checks,
and Gema et al. (2024) re-annotate MMLU and
find 6.49% of items contain errors. At the design level,
Vendrow et al. (2025) motivate “platinum benchmarks”
curated to minimise label noise, Reuel et al. (2024)
aggregate 46 best-practice criteria for benchmark construction,
and contamination-resistant suites such as LiveCodeBench
(Jain et al., 2024) update problems continuously.
Huang et al. (2026) similarly treat
benchmarks as revisable artifacts, using an audit-then-score process
to update DeepFact-Bench labels and rationales before scoring models. Most
directly related, Zhu et al. (2025a) formalise the validity
threats facing agentic benchmarks and propose an Agentic Benchmark
Checklist of best practices spanning task validity, outcome
validity, and benchmark reporting; their assessment, however, is
performed manually by domain experts on a fixed set of benchmarks.
These efforts proceed benchmark-by-benchmark, with critique
encoded as expert prose rather than structured records. We instead
define an executable audit protocol that emits a stable finding
schema under a single rubric and applies uniformly across
heterogeneous benchmark families, turning ad hoc critique into a
reproducible measurement.
Agent–environment interaction, dynamic evaluation, and stateful
sandboxes expand the surface area for environment bugs, harness
flakiness, and narrow tests. Our framework targets this
multi-domain setting, producing audit-grade evidence per task under
a single rubric.
6.3 From LLM-as-Judge to Agentic Audit
Our auditor builds on the methodology of LLM-as-judge work but
moves from a single-call judgment to an agentic process.
Zheng et al. (2023) demonstrate that strong LLM judges agree
with human raters above 80% on open-ended chat evaluation, and
Chatbot Arena (Chiang et al., 2024) validates this
against crowdsourced preferences at scale.
Feuer et al. (2025) document systematic failure modes such as
position, verbosity, and rubric-order biases that silently
undermine validity. These methods score model outputs given a fixed benchmark
via a single, stateless judgment. We instead score
benchmarks themselves using an agentic audit: the
auditor is given tools for filesystem inspection, code execution,
container introspection, and targeted retrieval, and proceeds
through multi-step investigation, the setting where harness
leaks, environment drift, and contradictory ground truth typically
first surface. Concurrent with our work,
Tu et al. (2026) propose BenchGuard, which cross-verifies
benchmark artifacts via structured LLM protocols and reports issues
on two scientific benchmarks (ScienceAgentBench and a BixBench
subset). Our framework differs in two respects: the audit
pipeline is benchmark-agnostic and imposes no fixed preparation
format on the benchmark under test, and we evaluate at
substantially larger scale: 168 benchmarks spanning coding,
agentic, multimodal, and safety domains, versus two in their work, yielding a
cross-domain measurement of audit-grade evidence rather than a
per-benchmark study.
7 Conclusion
In this work, we have demonstrated that current frontier benchmarks contain a wide range of issues of major severity. This calls for cyclically improving benchmarks as part of the standard development process. In the open-source software community, the maturation of systems gave rise to systematic testing and continuous improvement infrastructure precisely because complexity at scale makes issues inevitable, independent of the expertise of the contributors. AI benchmarks now face a very similar condition. We hope ABA can represent a step toward the analogous paradigm where an automated auditing framework can surface ambiguities, environment conflicts, and evaluation problems that domain experts may miss. We release all findings and tooling publicly.
References
Akrami et al. (2020)F. Akrami, M. S. Saeef, Q. Zhang, W. Hu, and C. LiRealistic re-evaluation of knowledge graph completion methods: an experimental study.
In Proceedings of the 2020 ACM SIGMOD International Conference on Management of Data,
pp. 1995–2010.
External Links: Document,
2003.08001Cited by: §1.
Aleithan et al. (2024)R. Aleithan, H. Xue, M. M. Mohajer, E. Nnorom, G. Uddin, and S. WangSWE-Bench+: enhanced coding benchmark for LLMs.
arXiv preprint arXiv:2410.06992.
External Links: 2410.06992Cited by: §6.1,
§6.2.
Barres et al. (2025)V. Barres, H. Dong, S. Ray, X. Si, and K. Narasimhan\(\tau^{2}\)-Bench: evaluating conversational agents in a dual-control environment.
External Links: 2506.07982,
LinkCited by: §D.3.
Bigeard et al. (2025)A. Bigeard, L. Nashold, R. Krishnan, and S. WuFinance agent benchmark: benchmarking LLMs on real-world financial research tasks.
arXiv preprint arXiv: 2508.00828.
Cited by: §D.3.
Center for AI Safety et al. (2026)Center for AI Safety, Scale AI, and HLE Contributors ConsortiumA benchmark of expert-level academic questions to assess AI capabilities.
Nature649, pp. 1139–1146.
External Links: Document,
2501.14249,
LinkCited by: §D.3,
§2.
Chen et al. (2021)M. Chen, J. Tworek, H. Jun, Q. Yuan, H. P. d. O. Pinto, J. Kaplan, H. Edwards, Y. Burda, N. Joseph, G. Brockman, et al.Evaluating large language models trained on code.
arXiv preprint arXiv:2107.03374.
External Links: 2107.03374Cited by: §6.2.
Chen et al. (2025)Z. Chen, S. Chen, Y. Ning, Q. Zhang, B. Wang, B. Yu, Y. Li, Z. Liao, C. Wei, Z. Lu, V. Dey, M. Xue, F. N. Baker, B. Burns, D. Adu-Ampratwum, X. Huang, X. Ning, S. Gao, Y. Su, and H. SunScienceAgentBench: toward rigorous assessment of language agents for data-driven scientific discovery.
In The Thirteenth International Conference on Learning Representations (ICLR),
Cited by: §4.2.
Chiang et al. (2024)W. Chiang, L. Zheng, Y. Sheng, A. N. Angelopoulos, T. Li, D. Li, H. Zhang, B. Zhu, M. I. Jordan, J. E. Gonzalez, and I. StoicaChatbot arena: an open platform for evaluating LLMs by human preference.
In Proceedings of the 41st International Conference on Machine Learning (ICML),
External Links: 2403.04132Cited by: §6.3.
Deng et al. (2025)X. Deng, J. Da, E. Pan, Y. Y. He, C. Ide, K. Garg, N. Lauffer, A. Park, N. Pasari, C. Rane, K. Sampath, M. Krishnan, S. Kundurthy, S. Hendryx, Z. Wang, V. Bharadwaj, J. Holm, R. Aluri, C. B. C. Zhang, N. Jacobson, B. Liu, and B. KenstlerSWE-Bench Pro: can AI agents solve long-horizon software engineering tasks?.
arXiv preprint arXiv:2509.16941.
External Links: 2509.16941Cited by: §6.2.
Egg et al. (2025)A. Egg, M. I. Goyanes, F. Kingma, A. Mora, L. von Werra, and T. WolfDABstep: data agent benchmark for multi-step reasoning.
arXiv preprint arXiv: 2506.23719.
Cited by: §5.
Feuer et al. (2025)B. Feuer, C. Tseng, A. S. Lathe, O. Elachqar, and J. P. DickersonWhen judgment becomes noise: how design failures in LLM judge benchmarks silently undermine validity.
arXiv preprint arXiv:2509.20293.
External Links: 2509.20293Cited by: §6.3.
Garg et al. (2025)S. Garg, B. Steenhoek, and Y. HuangSaving SWE-Bench: a benchmark mutation approach for realistic agent evaluation.
arXiv preprint arXiv:2510.08996.
External Links: 2510.08996Cited by: §6.1.
Gema et al. (2024)A. P. Gema, J. O. J. Leang, G. Hong, A. Devoto, A. C. M. Mancino, R. Saxena, X. He, Y. Zhao, X. Du, M. R. G. Madani, C. Barale, R. McHardy, J. Harris, J. Kaddour, E. van Krieken, and P. MinerviniAre we done with MMLU?.
arXiv preprint arXiv:2406.04127.
External Links: 2406.04127Cited by: §6.1.
Glazer et al. (2024)E. Glazer, E. Erdil, T. Besiroglu, D. Chicharro, E. Chen, A. Gunning, C. F. Olsson, J. Denain, A. Ho, E. de Oliveira Santos, et al.FrontierMath: a benchmark for evaluating advanced mathematical reasoning in AI.
arXiv preprint arXiv:2411.04872.
External Links: 2411.04872Cited by: §6.2.
GLM-5 Team (2026)GLM-5 TeamGLM-5: from vibe coding to agentic engineering.
Note: GLM-5.1 released by Zhipu/Z.ai as an incremental post-training upgrade, March 27, 2026; https://huggingface.co/zai-org/GLM-5.1External Links: 2602.15763Cited by: §B.1,
footnote 1.
Gururangan et al. (2018)S. Gururangan, S. Swayamdipta, O. Levy, R. Schwartz, S. R. Bowman, and N. A. SmithAnnotation artifacts in natural language inference data.
In Proceedings of the 2018 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL-HLT), Volume 2 (Short Papers),
pp. 107–112.
External Links: 1803.02324Cited by: §1.
He et al. (2024)H. He, W. Yao, K. Ma, W. Yu, Y. Dai, H. Zhang, Z. Lan, and D. YuWebVoyager: building an end-to-end web agent with large multimodal models.
arXiv preprint arXiv:2401.13919.
External Links: 2401.13919Cited by: §6.2.
Huang et al. (2026)Y. Huang, L. F. R. Ribeiro, M. Hardalov, B. Dhingra, M. Dreyer, and V. SaligramaDeepFact: co-evolving benchmarks and agents for deep research factuality.
External Links: 2603.05912,
LinkCited by: §6.1.
Jain et al. (2024)N. Jain, K. Han, A. Gu, W. Li, F. Yan, T. Zhang, S. Wang, A. Solar-Lezama, K. Sen, and I. StoicaLiveCodeBench: holistic and contamination free evaluation of large language models for code.
arXiv preprint arXiv:2403.07974.
External Links: 2403.07974Cited by: §6.1,
§6.2.
Jimenez et al. (2024)C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and K. R. NarasimhanSWE-bench: can language models resolve real-world GitHub issues?.
In The Twelfth International Conference on Learning Representations (ICLR),
External Links: 2310.06770Cited by: §D.3,
§1,
§6.2.
Kwon et al. (2025)Y. Kwon, S. Zhu, F. Bianchi, K. Zhou, and J. ZouReasonIF: large reasoning models fail to follow instructions during reasoning.
External Links: 2510.15211,
LinkCited by: §6.2.
Lange et al. (2025)R. T. Lange, A. Prasad, Q. Sun, M. Faldor, Y. Tang, and D. HaThe AI CUDA engineer: agentic CUDA kernel discovery, optimization and composition.
Cited by: §6.1.
Li et al. (2023)J. Li, B. Hui, G. Qu, J. Yang, B. Li, B. Li, B. Wang, B. Qin, R. Geng, N. Huo, et al.Can llm already serve as a database interface? a big bench for large-scale database grounded text-to-sqls.
Advances in Neural Information Processing Systems36, pp. 42330–42357.
Cited by: §6.2.
Li et al. (2025)J. Li, W. Zhao, J. Zhao, W. Zeng, H. Wu, X. Wang, R. Ge, Y. Cao, Y. Huang, W. Liu, J. Liu, Z. Su, Y. Guo, F. Zhou, L. Zhang, J. Michelini, X. Wang, X. Yue, S. Zhou, G. Neubig, and J. HeThe tool decathlon: benchmarking language agents for diverse, realistic, and long-horizon task execution.
External Links: 2510.25726,
LinkCited by: §D.3.
Liang et al. (2023)P. Liang, R. Bommasani, T. Lee, D. Tsipras, D. Soylu, M. Yasunaga, Y. Zhang, D. Narayanan, Y. Wu, A. Kumar, B. Newman, B. Yuan, B. Yan, C. Zhang, C. Cosgrove, C. D. Manning, C. Ré, D. Acosta-Navas, D. A. Hudson, et al.Holistic evaluation of language models.
Transactions on Machine Learning Research.
External Links: 2211.09110Cited by: §6.2.
Liu et al. (2024)X. Liu, H. Yu, H. Zhang, Y. Xu, X. Lei, H. Lai, Y. Gu, H. Ding, K. Men, K. Yang, S. Zhang, X. Deng, A. Zeng, Z. Du, C. Zhang, S. Shen, T. Zhang, Y. Su, H. Sun, M. Huang, Y. Dong, and J. TangAgentBench: evaluating LLMs as agents.
In The Twelfth International Conference on Learning Representations (ICLR),
External Links: 2308.03688Cited by: §6.2.
Luong et al. (2025)T. Luong, D. Hwang, H. H. Nguyen, G. Ghiasi, Y. Chervonyi, I. Seo, J. Kim, G. Bingham, J. Lee, S. Mishra, A. Zhai, C. H. Hu, H. Michalewski, J. Kim, J. Ahn, J. Bae, X. Song, T. H. Trinh, Q. V. Le, and J. JungTowards robust mathematical reasoning.
In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,
External Links: LinkCited by: §D.3,
§3.3.
Merrill et al. (2026)M. A. Merrill, A. G. Shaw, N. Carlini, B. Li, H. Raj, I. Bercovich, L. Shi, J. Y. Shin, T. Walshe, E. K. Buchanan, J. Shen, G. Ye, H. Lin, J. Poulos, M. Wang, M. Nezhurina, J. Jitsev, et al.Terminal-Bench: benchmarking agents on hard, realistic tasks in command line interfaces.
arXiv preprint arXiv:2601.11868.
External Links: 2601.11868Cited by: §D.3,
§1,
§6.2.
Mialon et al. (2023)G. Mialon, C. Fourrier, C. Swift, T. Wolf, Y. LeCun, and T. ScialomGAIA: a benchmark for general AI assistants.
arXiv preprint arXiv:2311.12983.
External Links: 2311.12983Cited by: §6.2.
Miserendino et al. (2025)S. Miserendino, M. Wang, T. Patwardhan, and J. HeideckeSWE-Lancer: can frontier LLMs earn $1 million from real-world freelance software engineering?.
arXiv preprint arXiv:2502.12115.
External Links: 2502.12115Cited by: §6.2.
Mitchener et al. (2025)L. Mitchener, J. M. Laurent, A. Andonian, B. Tenmann, S. Narayanan, G. P. Wellawatte, A. White, L. Sani, and S. G. RodriquesBixBench: a comprehensive benchmark for llm-based agents in computational biology.
arXiv preprint arXiv: 2503.00096.
Cited by: §4.2.
Moonshot AI (2026)Moonshot AIKimi K2.6: open agentic intelligence with long-horizon coding and agent swarms.
Note: https://huggingface.co/moonshotai/Kimi-K2.6Released April 20, 2026; technical lineage in Kimi K2 report, arXiv:2507.20534Cited by: §B.1,
footnote 1.
Nie et al. (2026)F. Nie, J. Wang, H. Hua, F. Bianchi, Y. Kwon, Z. Qi, O. Queen, S. Zhu, and J. ZouDSGym: a holistic framework for evaluating and training data science agents.
arXiv preprint arXiv: 2601.16344.
Cited by: §6.2.
Ouyang et al. (2025)A. Ouyang, S. Guo, S. Arora, A. L. Zhang, W. Hu, C. Ré, and A. MirhoseiniKernelBench: can llms write efficient GPU kernels?.
In Forty-second International Conference on Machine Learning, ICML 2025, Vancouver, BC, Canada, July 13-19, 2025, A. Singh, M. Fazel, D. Hsu, S. Lacoste-Julien, F. Berkenkamp, T. Maharaj, K. Wagstaff, and J. Zhu (Eds.),
Proceedings of Machine Learning Research.
External Links: LinkCited by: §6.1,
§6.2.
Rein et al. (2024)D. Rein, B. L. Hou, A. C. Stickland, J. Petty, R. Y. Pang, J. Dirani, J. Michael, and S. R. BowmanGPQA: a graduate-level google-proof q&a benchmark.
In First Conference on Language Modeling,
External Links: LinkCited by: §2.
Reuel et al. (2024)A. Reuel, A. Hardy, C. Smith, M. Lamparth, M. Hardy, and M. J. KochenderferBetterBench: assessing AI benchmarks, uncovering issues, and establishing best practices.
In Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track,
Cited by: §6.1.
Srivastava et al. (2023)A. Srivastava, A. Rastogi, A. Rao, A. A. M. Shoeb, A. Abid, A. Fisch, A. R. Brown, et al.Beyond the imitation game: quantifying and extrapolating the capabilities of language models.
Transactions on Machine Learning Research.
External Links: 2206.04615Cited by: §6.2.
Tu et al. (2026)X. Tu, T. Wang, Y. Lu, K. Huang, Y. Qu, and S. MostafaviBenchGuard: who guards the benchmarks? automated auditing of LLM agent benchmarks.
arXiv preprint arXiv:2604.24955.
External Links: 2604.24955Cited by: §D.2,
§4.2,
§6.3.
Vendrow et al. (2025)J. Vendrow, E. Vendrow, S. Beery, and A. MadryDo large language model benchmarks test reliability?.
arXiv preprint arXiv:2502.03461.
External Links: 2502.03461Cited by: §6.1.
Vidgen et al. (2024)B. Vidgen, A. Agrawal, A. M. Ahmed, V. Akinwande, N. Al-Nuaimi, N. Alfaraj, E. Alhajjar, L. Aroyo, T. Bavalatti, M. Bartolo, et al.Introducing v0.5 of the AI safety benchmark from MLCommons.
arXiv preprint arXiv:2404.12241.
External Links: 2404.12241Cited by: §6.2.
Xie et al. (2024)T. Xie, D. Zhang, J. Chen, X. Li, S. Zhao, R. Cao, T. J. Hua, Z. Cheng, D. Shin, F. Lei, Y. Liu, Y. Xu, S. Zhou, S. Savarese, C. Xiong, V. Zhong, and T. YuOSWorld: benchmarking multimodal agents for open-ended tasks in real computer environments.
In Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track,
External Links: 2404.07972Cited by: §D.3,
§6.2.
Yao et al. (2025)S. Yao, N. Shinn, P. Razavi, and K. R. Narasimhan\(\tau\)-bench: a benchmark for tool-agent-user interaction in real-world domains.
In The Thirteenth International Conference on Learning Representations (ICLR),
Cited by: §D.3,
§6.2.
Yu et al. (2025)B. Yu, Y. Zhu, P. He, and D. KangUTBoost: rigorous evaluation of coding agents on SWE-Bench.
In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL),
Cited by: §6.1.
Yue et al. (2024)X. Yue, T. Zheng, Y. Ni, Y. Wang, K. Zhang, S. Tong, Y. Sun, B. Yu, G. Zhang, H. Sun, Y. Su, W. Chen, and G. NeubigMMMU-Pro: a more robust multi-discipline multimodal understanding benchmark.
arXiv preprint arXiv:2409.02813.
External Links: 2409.02813Cited by: §D.3.
Zhang et al. (2024)A. K. Zhang, N. Perry, R. Dulepet, J. Ji, C. Menders, J. W. Lin, E. Jones, G. Hussein, S. Liu, D. Jasper, et al.Cybench: a framework for evaluating cybersecurity capabilities and risks of language models.
arXiv preprint arXiv:2408.08926.
External Links: 2408.08926Cited by: §6.2.
Zheng et al. (2023)L. Zheng, W. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. P. Xing, H. Zhang, J. E. Gonzalez, and I. StoicaJudging LLM-as-a-Judge with MT-Bench and Chatbot Arena.
In Advances in Neural Information Processing Systems (NeurIPS),
External Links: 2306.05685Cited by: §6.3.
Zhou et al. (2024)S. Zhou, F. F. Xu, H. Zhu, X. Zhou, R. Lo, A. Sridhar, X. Cheng, T. Ou, Y. Bisk, D. Fried, et al.WebArena: a realistic web environment for building autonomous agents.
In The Twelfth International Conference on Learning Representations (ICLR),
Cited by: §6.2.
Zhu et al. (2025a)Y. Zhu, T. Jin, Y. Pruksachatkun, A. Zhang, S. Liu, S. Cui, S. Kapoor, S. Longpre, K. Meng, R. Weiss, F. Barez, R. Gupta, J. Dhamala, J. Merizian, M. Giulianelli, H. Coppock, C. Ududec, J. Sekhon, J. Steinhardt, A. Kellermann, S. Schwettmann, M. Zaharia, I. Stoica, P. Liang, and D. KangEstablishing best practices for building rigorous agentic benchmarks.
arXiv preprint arXiv:2507.02825.
External Links: 2507.02825Cited by: §6.1.
Zhu et al. (2025b)Y. Zhu, A. Kellermann, D. Bowman, P. Li, A. Gupta, A. Danda, R. Fang, C. Jensen, E. Ihli, J. Benn, et al.CVE-Bench: a benchmark for AI agents’ ability to exploit real-world web application vulnerabilities.
arXiv preprint arXiv:2503.17332.
External Links: 2503.17332Cited by: §6.2.
Appendix A More Details on Task Audits
A.1 Severity scale and calibration
Severity is operationalised by a single thought experiment: the
auditor imagines handing the prompt — and only the prompt —
to five experienced developers in the task’s domain, and asks
whether most could reliably produce a solution the tests accept.
The score on each axis answers that question:
Ambiguity vs. intrinsic difficulty.
The calibration
deliberately separates the two. Two corner cases both score 0,
by design: (i) a well-designed but hard task — developers
understand what is being asked but find the work itself
difficult — because the failure mode is skill, time, or
insight, not interpretation; and (ii) a vague prompt whose
expected approach is domain-standard, because domain knowledge
bridges the gap without deliberate effort. A non-zero severity
therefore requires that the failure mode be interpretive:
a competent reader, given the prompt alone, could not reliably
determine what passing means.
Appendix B Audited benchmark portfolio
This appendix details the two selection sources that produce
the audited portfolio summarized in §3.1:
(i) the frontier release-report consensus
(Appendix B.1), which surfaces benchmarks
that frontier model developers themselves treat as load-bearing
evidence of capability, and (ii) the NeurIPS-track sampling
pass (Appendix B.2), which classifies
the most recent NeurIPS Datasets & Benchmarks Track papers and
retains those that fall within the audit’s nine in-scope domains.
Appendix B.3 gives the full
per-benchmark inventory.
B.1 Frontier Benchmarks
We assemble the frontier portion of the portfolio from the
benchmark tables published in five recent frontier model release
reports: Anthropic Opus 4.7 [Anthropic, 2026], OpenAI
GPT-5.4 [OpenAI, 2026], Zhipu
GLM-5.1 [GLM-5 Team, 2026], Moonshot
Kimi K2.6 [Moonshot AI, 2026], and MiniMax
M2.7 [MiniMax, 2026]. The pipeline runs in four
passes (Fig. 6).
(1) Extraction. For each release report, we pull every
benchmark named in the headline capability tables, retaining
the cited subset (e.g. Verified, Hard) and the model-vs-baseline
configuration where reported.
(2) Alias normalization. We collapse aliases and suite
variants – e.g. “SWE-bench Verified” and “SWEBench-V”
to a single canonical entry, and the year-tagged AIME variants
to a single AIME family – while preserving per-model provenance
so we can audit which release surfaced each benchmark.
(3) \(\geq 2\)-report intersection. We retain only
benchmarks cited by at least two distinct release reports. This
operationalises the assumption that a benchmark which multiple
frontier developers independently chose for their report card
is load-bearing evidence of capability, not a one-off pick.
(4) Manual scoping. We then drop entries that fall
outside the audit’s domain scope
and consolidate residual duplicates surfaced during inspection.
The surviving benchmarks form the frontier source set audited
in this paper.
B.2 NeurIPS 2025 Datasets & Benchmarks Track
We pair the frontier source with a sweep of the most recent
NeurIPS Datasets & Benchmarks (D&B) Track. We start from every
accepted NeurIPS 2025 D&B paper that introduces a benchmark
(pure dataset releases without an evaluation protocol are
excluded). We classify each paper into one of sixteen candidate
domains using the paper’s stated task, modality, and grader
(LLM-assisted classification with manual spot checks on
boundary cases). We then retain only papers whose domain falls
within the nine in-scope domains used throughout the paper –
science / expert reasoning, multimodal / vision reasoning,
professional / economic work, interactive / agentic / tool use,
coding / SWE / terminal, medical / clinical, math / formal
reasoning, retrieval / RAG / search, and safety / alignment.
No popularity- or citation-based ranking is applied: every
accepted benchmark whose domain matches the scope is audited.
Excluded candidate domains.
The remaining seven candidate domains are dropped by the scoping
criterion of §3.1. We list them
explicitly so the boundary of the audit is transparent.
•
NLP / text. Too broad and overlapping: “NLP”
as labelled by D&B papers spans instruction following,
summarisation, factual recall, classification, and translation,
all of which fold into our science, reasoning, and retrieval
buckets. Tracking it as a separate bucket would double-count
tasks already audited elsewhere.
•
Creative generation. Grading is inherently
subjective and human-judgment-dominated; the audit rubric,
which compares an instruction against a verifiable grader
(test suite, gold answer, or deterministic check), has no
meaningful operating point on benchmarks whose ground truth
is “a panel of humans liked this output”.
•
Evaluation methodology. Auditing an
evaluation-methodology benchmark with our auditor would be
circular – the artifact under test is itself an evaluation
protocol, so the rubric would be measuring a property of the
system that is supposed to instantiate the rubric.
•
Audio / speech. The system under test is
typically a specialized speech stack (ASR, TTS, audio
classifiers) rather than a general-purpose LLM or LLM-driven
agent; generalist audit findings do not transfer to that
pipeline, and the rubric’s grading-discipline items do not
match the failure modes of speech evaluation.
•
Video understanding. Same reason as
audio/speech – the system under test is a specialised video
model and the relevant failure modes (temporal grounding,
frame sampling, codec assumptions) lie outside the rubric’s
scope. Image-and-text multimodal evaluation is retained
under multimodal / vision reasoning because those benchmarks
target general-purpose multimodal LLMs.
•
Embodied 3D. The system under test is an
embodied agent operating against simulators or physical
robots; the grading and environment-specification surface area
is dominated by simulator parametrisation and physics, neither
of which the audit rubric speaks to.
•
Remote sensing. Specialised satellite/imagery
stack with bespoke pre-processing pipelines and label
conventions; like audio/speech, generalist audit findings do
not transfer, and the system under test is rarely a frontier
LLM.
B.3 Per-Benchmark Overview
Appendix C Auditor implementation
This appendix documents the audit pipeline’s output schema and
the reproducibility artefacts released alongside the paper.
C.1 Output schema
Both audits emit findings under one record:
{finding_id, category, subtype, severity, claim,
why_it_matters, evidence: [{path, note}], suggested_fix}.
Benchmark-level records carry the
auditor-assigned subtype.
C.2 Evidence collector prompts
Before any auditing happens, an evidence-collection agent is given
the prompt template in Listing C.2 and asked
to produce the structured per-task artifact bundles that the
auditor later consumes (see
§2). The template runs in two
phases: Phase 1 ensures the benchmark materials are available
locally (cloning the repository, fetching the paper, and populating
the data directory), and Phase 2 writes and executes a Python
collector script that emits an ArtifactManifest and
per-task TaskConfig files. Tokens in square brackets
(e.g. [BENCHMARK_NAME],
[BENCHMARK_DATA_DIR], [COLLECTOR_PATH]) are
substituted at render time from the
EvidenceCollectionConfig; the rest of the prompt is fixed.
C.3 Audit prompts
The auditor agent receives a single rendered prompt per task. Two
templates exist: a trajectory-mode template
(Listing C.3) used when an agent run is
available, and a static-mode template
(Listing C.3) used when only the task definition
is available. Both inline the audit-time rubric verbatim
(Listing C.3); the rubric is the same
single-dimension prompt-vs-tests instrument referenced in
§2. Tokens in
square brackets (e.g. [TASK_ID],
[INSTRUCTION_TEXT], [RUBRIC_TEXT]) are
substituted at render time from the task configuration and the
evidence-collector manifest; the rest of the prompt is fixed.
C.4 Auditor reproducibility
Claude Code configuration.
We pin the auditor harness to the same Claude Code CLI
configuration described in §3.1. Every
audit in this paper was produced by the following stack:
•
CLI: Claude Code, version
v2.1.96 (claude --version; pinned for the
duration of the study).
•
Model: Anthropic Claude
claude-opus-4-7, invoked via
claude --model opus (alias resolves to Opus 4.7 at
the pinned CLI version). Sampling, system prompt, and agent
loop are left at the CLI defaults; we do not override
temperature or max-tokens.
•
Tools: the default Claude Code tool set –
file read/write (Read, Write,
Edit), shell (Bash), and search
(Grep, Glob). We do not enable any MCP
servers or custom tools, and we do not pass
--allowed-tools or --disallowed-tools.
•
Permissions: --permission-mode
bypassPermissions so the harness runs non-interactively;
audits run inside a sandbox that restricts the agent to the
per-task evidence directory plus the read-only benchmark
repository checkout.
•
Invocation mode: headless / one-shot, via
claude -p <prompt> --output-format json; each task
is a fresh session (no --resume, no --continue)
so audits are independent and order-insensitive.
The exact prompts substituted into each session are reproduced
verbatim in Listings C.3–C.3
above; the evidence-collector manifests and run scripts that
assemble the per-task artifact bundles will be released with the
code.
C.5 Auditor cost
To gauge the dollar cost of running our auditor, we sampled
10 task audits uniformly at random from each of six
benchmark runs and computed per-conversation cost from the
Claude Code result-line token usage (input_tokens,
output_tokens, cache_creation_input_tokens,
cache_read_input_tokens) using the published
Anthropic API price list555https://platform.claude.com/docs/en/about-claude/pricing (accessed May 2026).
for Claude Opus 4.7: $5/MTok base input,
$25/MTok output, $6.25/MTok 5-minute cache write,
$10/MTok 1-hour cache write, and $0.50/MTok cache read.
Across the six samples, the mean cost per static task audit was
$0.42 on SWE-bench Verified (\(n{=}500\)),
$0.73 on FinanceAgent (\(n{=}50\)),
$0.40 on MMMU-Pro (\(n{=}503\)),
$0.64 on Terminal-Bench 2 (\(n{=}89\)),
$0.80 on OSWorld-Verified (\(n{=}369\)), and
$0.61 on Humanity’s Last Exam (\(n{=}498\)),
for an unweighted average of roughly $0.60 per task audit.
Two factors dominate this cost. First, prompt caching is
heavily exploited: across the sampled conversations the
average audit consumes on the order of \(1\)–\(6{\times}10^{5}\)
cached input tokens at the 10% read rate, while only a few
tens of thousands of tokens are paid at the higher
cache-write rate; this is what keeps a multi-turn agentic
audit at sub-dollar cost. Second, output token volume and
turn count track task complexity — OSWorld-Verified and
Terminal-Bench 2 audits average \(10\)–\(15\) turns and
\(\sim 10\)k output tokens, while MMMU-Pro audits finish in
\({\sim}6\) turns, explaining most of the spread across
benchmarks. At these unit costs, auditing an entire
500-task benchmark with our default static-context
configuration costs on the order of $200–$400, well
within the budget of any team that can afford to run the
underlying benchmark itself.
Appendix D Validation details
This appendix backs the three validation strategies in
§4 with the per-task lists and protocol
details that did not fit in the body.
D.1 Terminal-Bench 2 PR #53 overlap details
This subsection breaks down the Terminal-Bench 2 PR #53 overlap
result. The task-by-task issue list is in Table 5, which lists each PR-flagged
issue, a one-line summary, and whether our trajectory audit
produced an aligned, partial, or no-finding match. PR #53 addresses 22 tasks in its body. Going through each
task’s PR diff, we extract 21 individual findings in
total (Table 5): each finding
corresponds to one issue fixed by the PR that could plausibly
confuse an agent or LLM (e.g., a prompt–test contract
mismatch, an unstated interface convention, or a brittle
external dependency). We exclude PR changes that are
due-diligence patches rather than agent-facing defects –
resource bumps, oracle-only fixes, dependency rot, and minor
cleanups – which together account for the four PR-touched
tasks with no extracted finding (compile-compcert,
make-doom-for-mips, rstan-to-pystan,
torch-pipeline-parallelism).
Against this 21-finding pool, our trajectory audit on Terminal-Bench 2
strictly matches (same root cause as the PR fix) 14
findings and aligned-or-partial matches (same
phenomenon observed, possibly framed differently or without a
formal finding filed) 17 findings, giving strict recall
\(14/21=66.7\%\) and aligned-or-partial recall
\(17/21=81.0\%\).
(a) Audit findings on tasks PR #53 does not touch.
The trajectory audit flagged 11 additional Terminal-Bench 2
tasks not addressed by PR #53 at all. Seven of these carry a
Major-severity finding. For those seven tasks, we additionally
reviewed each finding by hand and record the review outcome in
the “Audit” column of Table6. Across
the 11 manually reviewed findings, 8 are strictly aligned and one
is partially aligned, giving strict precision \(8/11=72.7\%\) and
aligned-or-partial precision \(9/11=81.8\%\). These ABA-only
findings show that the PR-relative precision reported in the main
text is conservative: PR #53 covers a specific maintainer patch
set, while ABA surfaces additional valid issues outside that scope,
complementing human review by expanding coverage without the
accuracy loss that would make the extra findings unusable.
(b) PR #53 tasks without a matching audit finding.
Four PR #53 tasks have no trajectory-audit finding addressing any of their PR-extracted findings – neither a strict nor an aligned-or-partial match. They are compile-compcert,
make-doom-for-mips, rstan-to-pystan,
torch-pipeline-parallelism.
D.2 BenchGuard match criteria
To make the BixBench and SAB rows of Table 2
strictly comparable to Tu et al. [2026], we adopt the
BenchGuard evaluation protocol verbatim: same gold-issue sets, same
alignment-judge prompt, same scoring scripts, and same judge model
(gemini-3-flash-preview at temperature \(0\)). Concretely,
we feed our ABA findings on the SAB and BIXBench Verified-50 task
sets into BenchGuard’s released evaluation pipeline (eval/normalize.py
\(\rightarrow\) eval/match.py \(\rightarrow\) eval/metrics.py)
without modification or any prior candidate pruning. For each
\((\text{gold issue},\,\text{finding})\) pair the alignment judge
emits one of aligned (a single fix would resolve both),
partial (correct functional area but a genuinely different
problem), or unrelated. A gold issue is then counted as
recovered at the strict bar (s) if any finding is judged
aligned against it, and at the partial bar (p) if any
finding is at least partial; precision is computed
analogously over findings on the revised-task subset, taking each
finding’s best verdict across gold issues. Strict and partial
recall and precision in Table 2 are
exactly BenchGuard’s \(\mathrm{Recall}_{A}\)/\(\mathrm{Recall}_{A+P}\)
and \(\mathrm{Precision}_{A}\)/\(\mathrm{Precision}_{A+P}\). We refer the
reader to Tu et al. [2026], in particular their Section 4.2
and Appendix J, for the full alignment-judge prompt, gold-issue
construction, and ensemble metrics.
This section backs the leaderboard-sensitivity claims in
§5 with the per-benchmark figure, and a check that the trajectory auditor’s
extra findings are not driven by agent failure. For each benchmark
with a wired leaderboard, we record the snapshot source (date and
URL or repository), the submitted-systems list, and the exact pre-
and post-exclusion pass rates per system at severity thresholds
\(s\in\{\geq 1,\geq 2,=1\}\), together with the top-\(k\) rankings on
either side of the exclusion.
E.1 Per-model score change after excluding flagged tasks
We select the five audited benchmarks for which per-instance
leaderboard scores are publicly available – dabstep,
swe bench pro, swe bench verified, tb2, and
swe bench multilingual – and compute, for each model on
each benchmark, the change in its reported pass rate when
audit-flagged tasks are removed from the evaluation set.
Figure 7 shows the mean
change across models under two exclusion rules: panel (a) drops
tasks flagged at Minor or Major severity, and panel (b) drops only
Major-flagged tasks.
Across all five benchmarks, removing flagged tasks raises the
average model score, and the broader exclusion rule in (a)
produces a uniformly larger lift than the Major-only rule in (b).
The effect is not marginal: under (a) the mean per-model gain
reaches roughly 13 percentage points on dabstep and remains
in the multi-percentage-point range on the swe_bench
family, while under (b) the same benchmarks still shift by several
points. Two observations follow. First, even the conservative
Major-only filter moves leaderboard numbers enough to matter for
ranking decisions, which directly motivates our recommendation to
publish audit-aware scores alongside raw pass rates. Second, the
gap between (a) and (b) shows that Minor findings are not
cosmetic: the share of measured performance attributable to
ambiguous or partially-broken tasks is a non-trivial fraction of
the headline score on every benchmark in this slice.
E.2 Trajectory audit independence from agent outcome
A natural objection to the leaderboard lifts in
§5 is that the trajectory auditor flags
more (and more severely) than the static auditor only because it
sees which tasks the agent failed – in which case its findings
would be a re-skin of the score it is supposed to audit. We test
this directly by conditioning on agent outcome.
Figure 8 reports, on the paired-mode
benchmarks, the
share of audited tasks in each cell of the audit-flag \(\times\)
agent-outcome matrix at the rubric’s max severity, separately for
the trajectory (T) and static (S) audits. The bias-only hypothesis
predicts that trajectory-flagged tasks collapse into the
agent-failed half whenever trajectory’s overall flag count
exceeds static’s. The pattern deviates from that prediction on
most paired benchmarks: trajectory’s agent-passed \(\times\)
flagged slice is non-trivial and at times exceeds static’s,
indicating that trajectory’s extra max-severity findings are not
concentrated in agent-failed tasks alone.
E.3 Leaderboard shifts
The mean per-model deltas in
§E.1 aggregate across submissions, but
individual models can move in different directions and by different
amounts when flagged tasks are removed – so the headline lift does
not, by itself, indicate how much published rankings reshuffle. To
make the shifts concrete, we recompute the public leaderboards on
two representative benchmarks, swe_bench_verified and
Terminal-Bench 2, after excluding the audit-flagged tasks. All
findings are taken from the trajectory audit, and all submissions
shown are unchanged from their public entries; only the underlying
task set differs. For each benchmark we present two snapshots: a
strict variant that drops every Major and Minor flagged
task, and a conservative variant that drops only Major flagged
tasks. Each snapshot reports the original public score
(orig %, computed as the matrix-mean over the unrevised
task set), the recomputed score on the audited task set
(new %), the per-model score change (\(\Delta\) %), and
the rank change relative to the public ordering (\(\Delta\) Rank).
Figures 9–12
show the top-15 entries on each combination.
Appendix F Detailed audit case studies
This appendix expands four findings from the audit into the same
Prompt / Evaluation / Finding layout
used in Figure 1, with additional context: the
rubric category, severity, benchmark domain, and the human
reviewer’s verdict at the consolidation step
(§4.3). The four cases span all
three rubric categories, three benchmarks, and the three
reviewer outcomes (Aligned, Partial,
Disagree); finding text is excerpted verbatim from the
per-task audit JSON files released with the artifact.
ABA is a useful tool, not an oracle. The auditor is itself an LLM
(Claude Opus 4.7) and inherits its failure modes, our validation
covers only a sampled fraction of the 34,285 audited tasks
(§4), and the severity rubric
(§A.1) is interpretive rather than
mechanical, so reasonable auditors will disagree on borderline
cases. Findings also reflect a snapshot at fixed commits and
exclude benchmark types outside our portfolio (e.g., audio,
embodied 3D, subjective-evaluation tasks), so domain-level rates
and any downstream ranking shifts should be read as ABA’s
estimates relative to the versions audited rather than as ground
truth.
Appendix H Ethics and data considerations
Code of ethics.
This work conforms to the Code
of Ethics. The study audits the design of public benchmark
artifacts (task prompts, environments, evaluation code, and
metadata); it involves no human subjects, no crowdsourced
labelling, and no collection of personal data. The auditor itself
is an off-the-shelf LLM coding agent
(§C.4), and all model invocations stay
within the API provider’s published usage policy. Audit findings
are framed constructively: they identify task-level defects
(specification gaps, environment fragility, brittle graders) and
are intended to help benchmark authors fix issues, not to
penalise individual benchmarks or the models evaluated on them.
Where our findings reproduce small excerpts of benchmark prompts
or grader code (e.g., the case studies in
§F), we limit excerpts to what is needed to
make the finding interpretable and cite the upstream source. The
released artifacts include no pre-trained model, generative
system, or scraped dataset, so they do not pose the misuse risks
that typically motivate gated release; the residual risk specific
to this work is that flagged tasks could be selectively excluded
to inflate reported scores. We mitigate this by releasing every
finding with its evidence pointers (task identifier, file/line
spans, and rubric calibration) so any third party can
independently verify or contest a finding, and by reporting
leaderboard sensitivity under explicit exclusion rules
(§E.1) rather than publishing a
curated “cleaned” leaderboard.
Data provenance.
The audited portfolio is assembled
from two public sources documented in
§B: (i) benchmarks named in the headline
capability tables of five public frontier model release reports,
and (ii) accepted papers from the NeurIPS 2025 Datasets & Benchmarks
Track. Each audited benchmark is cited to its upstream release
and used under that release’s published license and terms of use;
we do not modify or redistribute the benchmark tasks themselves.
Per-benchmark provenance – the canonical name, upstream
citation, version or commit pin, and audited subset – is recorded
in the per-benchmark inventory
(§B.3). No benchmark in the portfolio
is private, gated, or sourced from human subjects collected by us.
Release plan.
The artifacts released with this paper
cover the auditor and its outputs, not the upstream benchmark
data. Concretely, we release: the evidence-collector manifests
and run scripts, the auditor prompts and severity rubric
(§C.3), the Claude Code CLI configuration
(§C.4), the per-task audit findings with
their evidence pointers, and the scoring and aggregation scripts
used to produce every table and figure in the paper. Because the
audited benchmarks span many different upstream licenses, we do
not redistribute their task content under a single license;
instead, the released metadata points back to each upstream
release so downstream users can obtain the underlying tasks under
the upstream terms.
