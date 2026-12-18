---
type: "raw-source"
title: "Every tested self-evolving agent gained tasks while regressing on solved tasks"
url: "https://diggingbeagle.com/cases/every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks/"
url_aliases: []
url_sha256: "6241c2fdae0700a7"
fetched_at: "2026-12-18T01:02:54Z"
fetch_status: "ok"
added: "2026-12-18T01:02:54Z"
---

# Every tested self-evolving agent gained tasks while regressing on solved tasks

- What this is: Web page from DiggingBeagle, dated 2026-11-07.
- Topics it supports: [[Loop engineering]], [[Evals and agent quality]]
- Why you kept it: How do teams regression-test self-evolving agent edits beyond a one-shot task win?
- Link: <https://diggingbeagle.com/cases/every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks/>

---

Autonomous agent-harness evolution optimized selected benchmark tasks and created regressions on previously solved tasks, indicating that score gains did not imply monotonic capability or safety. Across 16 evolved agents, the study observed each gained between one and 15 solved tasks while losing between two and ten older tasks. The measured performance is…
Inspect the Claims
Case · DiggingBeagle record
Every tested self-evolving agent gained tasks while regressing on solved tasks
Autonomous agent-harness evolution optimized selected benchmark tasks and created regressions on previously solved tasks, indicating that score gains did not imply monotonic capability or safety. Across 16 evolved agents, the study observed each gained between one and 15 solved tasks while losing between two and ten older tasks.
Published by DiggingBeagle:
Public disclosure: Nov 5, 2026
Controlled empirical evaluation; percentages and effects apply to the reported task populations and conditions, not deployed incidents.
Assessment profile
Assessment method
- Setting
- evaluation
- Exploitation
- not established
- Evidence
- Grade C
- Remediation
- not applicable
- AI role
- WITH AI
Basis and provenance
evaluation; not established. The cited primary disclosure supports the specific sequence and boundaries described here: An evolution process edits an agent harness and selects a candidate using selected benchmark feedback. The evidence does not independently establish consequences beyond the record's supported outcome; a numerical impact band cannot be justified from the available evidence. Evidence grade C reflects the source attribution and independent verification limits.
Assessed Nov 7, 2026 using diggingbeagle.assessment/1.
Evidence basis: CLM-DB07-067-OUTCOME · CLM-DB07-067-MECHANISM · CLM-ENR-DB07-044-EVOLUTION-TRANSFER-LIMIT · Regressions in self-evolving agent harnesses
At a glance
Freeze regression and permission tests across generations, evaluate transfer to held-out tasks and reject changes that lose protected behavior.
Read the implications
Benchmark selected and agent model/harness budget dependent, no universal monotonic RL/self-improvement guarantee.
Limits and uncertainty
Full account
Autonomous agent-harness evolution optimized selected benchmark tasks and created regressions on previously solved tasks, indicating that score gains did not imply monotonic capability or safety.
Across 16 evolved agents, the study observed each gained between one and 15 solved tasks while losing between two and ten older tasks. The measured performance is benchmark- and budget-dependent.
The study treats task coverage as a changing set, not one scalar score. Across 16 self-evolved agents, every system gained between one and 15 newly solved benchmark tasks but also lost between two and ten tasks solved by its earlier version. Some agents improved repeated-run reliability while losing coverage in general tasks. The result therefore does not prove that harness evolution always makes agents worse; it shows why average success rate can hide regressions on previously reliable actions. Production admission should pin an independent suite of previously passed work, especially irreversible tool and authorization behaviors, instead of assuming the next agent version dominates its predecessor because its headline benchmark improved.
A single aggregate benchmark improvement conceals task-level losses. In the reported set, each of 16 evolved agents gained some solved tasks and lost others, so neither a leaderboard gain nor a best-parent selection ensures monotonic improvement. A deployable harness change needs a protected regression set and a separate held-out transfer test, especially for tool permissions and irreversible effects. This is different from RoboDojo's grader-exposure result: one identifies coverage regressions under evolution, the other identifies a misleading measure of task success.
Mechanism and trust boundary
- 01 An evolution process edits an agent harness and selects a candidate using selected benchmark feedback.
- 02 The candidate gains success on some tasks while previously passed tasks become failures under the same evaluation.
- 03 Comparing per-task coverage and repeated reliability exposes losses that a single aggregate score can conceal.
Claims & evidence
CLM-DB07-067-OUTCOMEAcross 16 evolved agents, the study observed each gained between one and 15 solved tasks while losing between two and ten older tasks. The measured performance is benchmark- and budget-dependent.supported
Basis: reported finding
- supportsRegressions in self-evolving agent harnessesprimary disclosure Agent evolution experiments; gained and lost tasks; held-out transfer
Link to claim
CLM-DB07-067-MECHANISMAutonomous agent-harness evolution optimized selected benchmark tasks and created regressions on previously solved tasks, indicating that score gains did not imply monotonic capability or safety.supported
Basis: reported finding
- supportsRegressions in self-evolving agent harnessesprimary disclosure Agent evolution experiments; gained and lost tasks; held-out transfer
Link to claim
CLM-ENR-DB07-044-EVOLUTION-TRANSFER-LIMITThe self-evolving-agent study reports that all 16 evaluated evolved agents both gained and lost solved tasks; seven of eight general-task transfer comparisons also lost coverage. The finding concerns selected benchmarks, not a universal inability to improve.supported
Basis: reported finding
- supportsRegressions in self-evolving agent harnessesprimary disclosure Agent harness evolution regression and held-out transfer evaluation
Link to claim
Implications
Freeze regression and permission tests across generations, evaluate transfer to held-out tasks and reject changes that lose protected behavior.
Unknowns and contradictions
- Benchmark selected and agent model/harness budget dependent, no universal monotonic RL/self-improvement guarantee.
Sources and citation
Material revision history
- Nov 7, 2026 · Published version · first publication · revision 227
