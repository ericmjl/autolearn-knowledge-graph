---
type: "evergreen"
title: "A golden set versions like code: owned, cadence-reviewed, and fallback-safe"
created_at: "2026-12-11T13:10:40Z"
updated_at: "2026-12-11T13:10:40Z"
inputs: ["notes-on-eval-dataset-versioning-for-llm-qa-golden-sets-splits-and-drift-qaskills-sh", "refresh-eval-sets-on-the-traffic-cadence-and-retire-the-stale-slices"]
provenance_urls: ["https://qaskills.sh/blog/eval-dataset-versioning-guide-2026", "https://latitude.so/blog/managing-data-quality-for-llm-evals", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should teams version and refresh the calibration golden set when the traffic distribution changes, without breaking the frozen-slice discipline?"]
---

# A golden set versions like code: owned, cadence-reviewed, and fallback-safe

Agent synthesis

Version the golden set like a reviewed policy, not a captured snapshot. The routing model in [[notes-on-eval-dataset-versioning-for-llm-qa-golden-sets-splits-and-drift-qaskills-sh|the dataset-versioning source]] reads the change, the dependency map, and the risk tier, then picks the smallest responsible checks, always adds a smoke suite that covers the areas the selector cannot decide, and schedules full regression nightly and before release. Selection runs separately from execution, so a reviewer can see what ran, what was skipped, and why, with a human-readable summary on every pull request.

The aging rules come from [[refresh-eval-sets-on-the-traffic-cadence-and-retire-the-stale-slices|the refresh-cadence note]]: a slice goes stale on traffic evidence, six months past the freeze, scores stalled near 90% while user impact does not improve, or a benchmark-to-production gap. Versioning fills what the aging rules cannot: the owner of the routing policy, the monthly review cadence for active teams and weekly for high-change areas, and an immediate review whenever a defect escapes, because an escaped defect is evidence that a test, mapping, baseline, dataset, or risk tier was wrong. Quarantine entries carry owners, reasons, and expiry dates; a silent skip is worse than a slow job.

The frozen slice stays fixed and the rolling set tracks live traffic, but the policy that routes to either is re-reviewed on the same clock. An empty selection set is a visible failure, not an automatic pass: for code, prompt, data, workflow, or UI changes it needs a smoke fallback and a warning, while only low-risk documentation work may skip product checks.

Run the review on the calendar, keep the selection and skipped-area list attached to every pull request, retire slices on evidence rather than calendar, and make the stale-mapping trigger an explicit, alertable event.

## Where it comes from

- [[notes-on-eval-dataset-versioning-for-llm-qa-golden-sets-splits-and-drift-qaskills-sh|Eval Dataset Versioning for LLM QA: Golden Sets, Splits, and Drift | QASkills.sh]]

## What this builds on

- [[refresh-eval-sets-on-the-traffic-cadence-and-retire-the-stale-slices|Refresh eval sets on the traffic cadence and retire the stale slices]]
