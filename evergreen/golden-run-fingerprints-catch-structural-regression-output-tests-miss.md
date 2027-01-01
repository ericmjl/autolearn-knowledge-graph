---
type: "evergreen"
title: "Golden-run fingerprints catch structural regression output tests miss"
created_at: "2027-01-01T08:04:55Z"
updated_at: "2027-01-01T08:04:55Z"
inputs: ["notes-on-regression-testing-for-ai-agents-a-practical-guide", "capability-evals-climb-regression-suites-hold-the-line"]
provenance_urls: ["https://dprovenance.dev/guides/regression-testing-for-ai-agents/", "https://www.anthropic.com/research/demystifying-evals-for-ai-agents", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What happens to the lifecycle of capability evals once a task saturates - do regression suites actually catch drift, or do they saturate too?"]
---

# Golden-run fingerprints catch structural regression output tests miss

Agent synthesis

Golden-run fingerprints catch structural regression that output tests miss. Agents keep returning plausible answers after a prompt tweak or model bump while the execution path quietly breaks, so the regression lives in the steps and engines, not the answer string. According to [[notes-on-regression-testing-for-ai-agents-a-practical-guide|the DProvenanceKit guide]], a research agent that reworded its planner prompt looped search.web three times and dropped verify.claims entirely, and a SHA-1 run fingerprint over type-and-engine signatures flags that drift before a full step-level alignment reads the details, with a non-zero exit code that blocks the build. The workflow records a trusted trace as a plain SQLite baseline, re-runs the agent after every change, and diffs the candidate against it; equal fingerprints mean the same typed steps ran through the same engines in the same order, and because the hash covers structure rather than token output, two runs that phrase their answers differently but take the same path fingerprint identically. In [[capability-evals-climb-regression-suites-hold-the-line|the capability-to-regression note]], saturated tasks graduate into regression suites run continuously, which makes the drift the pass rate cannot see the central risk: a suite scoring only pass rates on a near-100% baseline still misses an agent that answers well by a broken path. Deterministic structural diffing needs no judge and no per-run API cost, so it can gate every pull request while evals keep scoring semantic quality; Tool Drop and Looping ship as anomaly rules in a JSON registry, and a removed or reordered critical step carries high severity. Start by committing one golden baseline per workflow with the pytest --dprov-update-golden flow, add the structural gate to CI before trusting a saturated regression suite, and let evals handle the semantic half the fingerprint cannot read.

## Where it comes from

- [[notes-on-regression-testing-for-ai-agents-a-practical-guide|Regression Testing for AI Agents: A Practical Guide]]

## What this builds on

- [[capability-evals-climb-regression-suites-hold-the-line|Capability evals climb; regression suites hold the line]]
