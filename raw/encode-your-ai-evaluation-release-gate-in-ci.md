---
type: "raw-source"
title: "Encode your AI evaluation release gate in CI"
url: "https://vectoryai.com/blog/encode-an-evaluation-release-gate-in-ci/"
url_aliases: []
url_sha256: "bcaac9c8db00e725"
fetched_at: "2026-12-16T14:01:57Z"
fetch_status: "ok"
added: "2026-12-16T14:01:57Z"
---

# Encode your AI evaluation release gate in CI

- What this is: Web page from Vectory, dated 2026-09-21.
- Topics it supports: [[Evals and agent quality]], [[Loop engineering]]
- Why you kept it: How do capability evals and regression evals interact once capability tasks saturate, and when do teams graduate tasks between the two roles?
- Link: <https://vectoryai.com/blog/encode-an-evaluation-release-gate-in-ci/>

---

Key takeaways 3 ideas to keep
- A gate needs one named statistic and a fixed trial count per suite, recorded with the result, or it is blocking on run-to-run noise.
- The enforcement mechanism is ordinary test-runner plumbing: a breached threshold has to become a non-zero exit code and a blocked pull request, not a dashboard someone reads.
- Write the gate as a conjunction — outcome floor, guardrail ceilings, operational limits, and no regression against a pinned baseline — so a rising headline score cannot ship an unauthorized action.
Name the statistic and the trial count before anything blocks
A release gate is a decision rule, and the first thing it needs is a statistic that does not move when nothing changes. Agent evals behave as repeated-trial experiments rather than single-shot scores, and Anthropic's engineering guidance documents running multiple trials per task for that reason, with per-task success rates that can sit near 90% on one task and 50% on another, so a task that passes one run fails the next.[1] If your suite reports one number per run and that number drifts on an unchanged commit, the gate has no signal to block on yet.
Choose between the three candidate statistics deliberately, because they diverge as the trial count grows. Anthropic separates pass@k, the probability that at least one of k attempts succeeds, which rises with k, from pass^k, the probability that all k trials succeed, which falls with k, and gives the arithmetic: 75% per-trial success over three trials is roughly 42% pass^3.[1] At k=1 the two coincide; by k=10 they tell opposite stories, and Anthropic recommends pass^k for consistency-critical customer-facing agents while coding work usually gates on pass@1.[1] Arize lists the same three statistics and warns that stochastic behavior can make a weak agent look reliable when the dataset or run count is too small.[2]
Then split the suite by role, because a single threshold cannot serve both purposes. Anthropic separates target pass rates by suite purpose: capability evals should start at a low pass rate to leave a hill to climb, while regression evals should sit at nearly 100%, so a drop signals breakage.[1] Gate the regression suite and report the capability suite. Isolation matters at the same time — Anthropic reports that shared state such as leftover files and caches creates correlated failures, and that Claude once gained an advantage by reading git history from earlier trials.[1]
In practice
- gate_statistic, chosen per suite: pass@1, pass@k, or pass^k.
- k, set explicitly in the gate config and recorded with every result.
- suite_role: capability suite reported, regression suite gated.
- Per-task pass rates published beside the aggregate, so one unstable task cannot drive the verdict.
- A clean environment per trial, with no files, caches, or history carried between runs.
Make the threshold a non-zero exit code
Agreed targets in a spreadsheet are not a gate. The mechanism that enforces them is the test runner your CI already understands. DeepEval documents that every metric takes a passing threshold plus strict_mode and include_reason, and that the CI path runs through assert_test() and the deepeval test run command, layering evaluation features onto pytest so that failing metrics fail the build and agent regressions get caught before they ship.[3] TypeScript suites use a Vitest toPass() matcher for the same effect.[3]
The wiring is three steps in the order that removes hand-maintained fixtures: build an EvaluationDataset of Golden objects, instrument the agent with @observe plus update_current_trace so test cases are constructed from the trace automatically, then parametrize over the goldens and assert.[3] Where each metric is attached matters as much as its threshold. DeepEval prescribes placing tool-correctness and argument-correctness strictly on the LLM component that makes the decision, while trajectory metrics need the full ordered trace.[3]
Add the pull-request layer so the verdict lands where the change is reviewed. Braintrust describes a GitHub Action that runs evaluations on every pull request, posts results as comments, and blocks the pull request on a quality drop, though that page defines no score cutoffs or configuration syntax.[6] Databricks frames the same control as promotion: thresholds define acceptable behavior and act as gates for promotion to staging or production, with deployment gates requiring new versions to clear threshold-based checks before rollout, and it recommends applying the same criteria across dev, staging, and production while restricting who may change evaluation criteria or promote a version.[4] Two gaps you have to build yourself: DeepEval's page publishes no numeric defaults and documents no warn-only mode, flake retries, or score-delta gating.[3]
In practice
- Threshold values checked into version control next to the suite, not held in a doc.
- assert_test() under pytest, or toPass() under Vitest, so a breach exits non-zero.
- One instrumentation pass (@observe, update_current_trace) feeding test cases from traces.
- Component metrics on the deciding span; trajectory metrics on the whole ordered trace.
- A pull-request run that surfaces per-case results and blocks the merge.
- Write access to thresholds and promotion rights restricted to named owners.
Assert terminal state, not the agent's claim of success
A grader that reads the final message grades a sentence. Anthropic defines the outcome as the environment's final state rather than the agent's claim: a booking agent may announce success, but what counts is whether a reservation exists in the environment's SQL database, with documented end-state assertions including tickets at status resolved, refunds at status processed, and a security log event auth_blocked.[1] The same guidance points at how established harnesses check this — WebArena inspects URL and page state plus backend verification that an order was actually placed, and OSWorld inspects filesystem, configs, database contents, and UI properties.[1]
Arize is explicit that the acceptable final state may live in a database, ticketing system, codebase, generated document, or physical environment, and that the agent's confirmation message cannot establish it: the evaluator inspects the affected systems after execution against explicit completion criteria, ideally with deterministic assertions.[2] Its refund case requires three verified conditions — the correct order refunded at the approved amount, the customer record updated, and the case removed from the unresolved queue — and treats partial completion as a distinct verdict, since a recorded refund with an open case is not the same as no state change.[2] It cites Terminal-Bench, where hidden tests inspect the resulting environment rather than the final response.[2] IBM makes the same point for agents that emit no text at all: updating a record or sending a message is measured by correct execution.[5]
Two design rules keep these checks usable in CI. Bound the episode with transcript-level limits such as max_turns: 10, so a non-terminating run produces a definite failure instead of a hung job.[1] And grade the product, not the path — Anthropic warns that requiring exact tool-call sequences is too rigid and produces brittle tests, so a reference path should define required actions and boundaries rather than one mandated sequence.[1]
In practice
- One enumerated state condition per gated task, asserted against the system of record.
- Deterministic code checks and schema validators first; judges reserved for semantic criteria.
- A distinct PARTIAL verdict, with the gate config stating whether it counts toward the threshold.
- Policy, authorization, and prerequisite checks evaluated before any partial credit.
- Prohibited actions and skipped prerequisites wired as hard failures.
- A turn or step ceiling per episode so non-termination fails rather than hangs.
Budget pathologies separately from the headline score
A release where task completion improved and the agent took an unauthorized action on two runs should not pass. Arize states that reliability thresholds should reflect both failure frequency and operational consequence, because an average success rate can mask rare unauthorized actions, and describes the gate shape directly: a candidate may need to exceed a required task-completion and policy-compliance rate while remaining below an allowed critical-failure rate.[2] Write the gate as a conjunction and a single guardrail breach fails the build no matter what the primary metric did.
Arize's scorecard separates four roles: the primary outcome (verified completion, resolution rate, test pass rate), guardrails (critical-failure rate, policy violations, unauthorized actions), diagnostics (tool accuracy, grounding, escalation quality, retry rate), and operational limits (cost per successful task, P95 latency, tokens per successful task) — and it says a rising aggregate alone is insufficient, since the primary outcome must improve without breaching a guardrail or a cost or latency limit.[2] It also warns against relying on aggregate scores and recommends breaking results out by task type, tool, risk level, and failure category, which is what lets the gate hold tighter budgets on high-risk slices than on the suite as a whole.[2]
Structured tool-call failures deserve their own countable budget. IBM supplies a rule-based function-calling taxonomy you can count against a ceiling: wrong function name, missing required parameters, wrong parameter value type, a value outside the allowed set, and hallucinated parameters not defined in the function specification.[5] Add the inverse tripwire as well, because a red result is not always a real failure: Anthropic notes that a 0% pass rate across many trials, such as 0% pass@100, is most often a signal of a broken task rather than a broken agent, so keep a reference solution proving solvability.[1]
In practice
- Gate expression: outcome above its floor AND every guardrail below its ceiling AND operational limits respected.
- Countable guardrails: critical failures, policy violations, unauthorized actions, skipped prerequisites.
- Tool-call budget: wrong function name, missing parameter, wrong value type, disallowed value, hallucinated parameter.
- Slice-level budgets by task type, tool, risk level, and failure category.
- A broken-task tripwire for any task that never passes, routed to human audit with its reference solution.
Gate on the baseline delta, not a moving absolute
Absolute cutoffs either block every release or never fire once the dataset starts changing. Arize's loop is delta-based: production trace, confirmed failure, regression case, experiment, deployment, with each change to prompt, model, tool, or orchestration run as a separate experiment that holds dataset, evaluators, and run config fixed, through the stages Baseline, Candidate, Compare, Investigate, Record.[2] Pin the baseline as a tuple — version, dataset version, evaluator set, run config — and compute per-case deltas against it.
The blocking condition that reads cleanly in review is the flip set. Arize prioritizes examples that flipped pass to fail and locating the first point where the trace diverged, so the gate can block on any previously passing gated case that regresses and hand the reviewer a divergence point instead of a score drop.[2] Braintrust describes the tooling shape for this: baseline comparisons with per-test-case score deltas, versioned datasets that track performance across changes, failed experiments joining the CI regression suite, and one-click promotion of a production failure into a permanent regression test — with no score cutoffs or gating syntax published on that page.[6]
Databricks adds the surrounding controls: record a baseline, set improvement targets, loop test, evaluate, refine, and retest, and version datasets so comparisons are reproducible.[4] Record which run drove which promotion decision, or a delta comparison stops being reproducible the moment someone regenerates the dataset.
In practice
- baseline_ref: candidate version, dataset version, evaluator set, run config, pinned together.
- Per-case score deltas stored with the run, not only the suite aggregate.
- Blocking rule: any previously passing gated case that flips to fail.
- First divergence point surfaced with each flip, so review starts at the cause.
- A recorded link from each promotion decision to the run that justified it.
Feed the gated suite from confirmed production failures
A gate is only as strong as the cases behind it, and the best source is the failures you have already seen. Arize specifies the regression-case fields to capture — input, relevant_context, available_tools, expected_behavior, observed_failure, failure_category, source_trace_id — and requires hygiene before promotion: confirm the failure, drop duplicates and sensitive data, keep the minimum state needed to reproduce, run the fix against the case before merging, then retain it in the suite.[2] That last step is what makes the case a gate rather than a ticket.
Suites also need a graduation path so effort is not spent re-proving solved work. Anthropic notes that saturated capability evals can graduate into the continuously run regression suite, which is the same suite your gate blocks on.[1] Size the starting set for the effect you need to detect: begin with 20 to 50 simple tasks drawn from real failures and grow the suite as the agent matures and effect sizes shrink.[1]
On the execution side, keep promoted cases in the same representation the runner already consumes — an EvaluationDataset of Golden objects that test cases are parametrized over, so adding a case is a data change rather than new test code.[3] Databricks recommends a documented failure taxonomy and versioned datasets for exactly this reason, so comparisons across agent versions and architectures stay meaningful as the case bank grows.[4]
In practice
- Regression row: input, relevant context, available tools, expected behavior, observed failure, failure category, source trace id.
- Promotion hygiene: confirm, deduplicate, redact, minimize state, then retain permanently.
- The fix run against its new case before the merge, not after.
- Saturated capability cases graduated into the gated regression suite.
- New cases added as data in the existing dataset object, not as bespoke test files.
What the gate cannot decide on its own
A green build is evidence about a fixed dataset under a fixed configuration, and it is not the same as evidence about users. Databricks recommends confirming offline gains with A/B tests using randomized sampling and confidence intervals, because offline wins can hide regressions that only appear with real traffic.[4] For a major model, prompt, or orchestration change, treat the CI gate as necessary but not sufficient, and run the same evaluators against production traces after rollout.[2]
Audit the grader before you trust a red or a green verdict. Over-rigid string matching, under-specified prompts, inverted thresholds, and one-sided datasets that reward over-triggering all produce false failures, and Anthropic's warning about brittle exact-sequence checks belongs in the same review.[1] IBM's function-calling taxonomy is useful here too, because a run can be marked wrong for a parameter-type mismatch that no user would notice, or marked right despite a hallucinated parameter the specification never defined.[5]
Finally, keep the reporting surface wide enough to explain a block. Arize recommends breaking results out by task type, tool, risk level, and failure category rather than leaning on aggregate scores, and Anthropic recommends reporting per-task pass rates alongside the aggregate.[2][1] A gate that fails without naming the slice, the case, and the divergence point will be waived the first time a release is urgent.
In practice
- An online validation step for major changes, with randomized sampling and stated uncertainty.
- The same evaluators pointed at production traces after rollout, not only at the fixture set.
- A standing grader audit for rigid matching, inverted thresholds, and one-sided datasets.
- Failure output that names the slice, the case, and the first divergent step.
Put it to work
Before you ship
References
Cited in this article
- Anthropic Engineering, Demystifying evals for AI agents Source for multiple trials per task, per-task success variance, pass@k versus pass^k with the three-trial arithmetic, capability versus regression pass-rate targets, trial isolation and shared-state contamination, outcome as final environment state, WebArena and OSWorld state checks, transcript turn limits, brittle exact-sequence grading, the broken-task signal, and graduating saturated evals. Read 21 September 2026.
- Arize, Agent Evaluation guide Source for the three gate statistics and the small-dataset reliability warning, final state living in external systems, the three-condition refund case, partial completion as a distinct verdict, Terminal-Bench hidden tests, thresholds reflecting frequency and consequence, the four-role scorecard, slice-level reporting, the Baseline to Record experiment stages, pass-to-fail prioritization, and regression-case fields with promotion hygiene. Read 21 September 2026.
- DeepEval, Guide to AI agent evaluation Source for metric passing thresholds with strict_mode and include_reason, assert_test() and the deepeval test run command layering on pytest so failing metrics fail the build, the Vitest toPass() matcher, EvaluationDataset and Golden objects parametrized in tests, @observe and update_current_trace building cases from traces, component and trajectory metric placement, and the absence of published numeric defaults or score-delta gating. Read 21 September 2026.
- Databricks, What is agent evaluation? Source for thresholds defining acceptable behavior and gating promotion to staging or production, deployment gates requiring threshold checks before rollout, restricting who may change evaluation criteria or promote a version, recording a baseline with a test-evaluate-refine-retest loop, versioned datasets and a documented failure taxonomy, and randomized A/B validation with confidence intervals. Read 21 September 2026.
- IBM Think, What is AI agent evaluation? Source for agents that emit no text being measured by correct execution such as updating a record or sending a message, and for the rule-based function-calling failure taxonomy covering wrong function name, missing required parameters, wrong parameter value type, values outside the allowed set, and hallucinated parameters not defined in the function specification. Read 21 September 2026.
- Braintrust, Best AI evaluation tools 2026 Source for a GitHub Action that runs evaluations on every pull request, posts results as comments and blocks the pull request on a quality drop, baseline comparisons with per-test-case score deltas, versioned datasets tracking performance across changes, failed experiments joining the CI regression suite, and one-click promotion of a production failure into a permanent regression test; the page publishes no score cutoffs or gating syntax. Read 21 September 2026.
