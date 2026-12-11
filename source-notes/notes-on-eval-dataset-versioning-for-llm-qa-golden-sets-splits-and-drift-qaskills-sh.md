---
type: "source-note"
title: "Notes on: Eval Dataset Versioning for LLM QA: Golden Sets, Splits, and Drift | QASkills.sh"
raw: "eval-dataset-versioning-for-llm-qa-golden-sets-splits-and-drift-qaskills-sh"
url: "https://qaskills.sh/blog/eval-dataset-versioning-guide-2026"
created_at: "2026-12-11T13:02:32Z"
updated_at: "2026-12-11T13:02:32Z"
---

# Notes on: Eval Dataset Versioning for LLM QA: Golden Sets, Splits, and Drift | QASkills.sh

- Source: [[eval-dataset-versioning-for-llm-qa-golden-sets-splits-and-drift-qaskills-sh]]
- Link: <https://qaskills.sh/blog/eval-dataset-versioning-guide-2026>

## What it says

The source treats eval dataset versioning as an engineering system: a routing layer that reads change evidence (git diff, dependency map, risk tier, history) and picks the smallest responsible checks for a change, with a smoke suite always on and broad regression scheduled nightly and before release. It argues that the golden set and its mappings age like code, need a review cadence with owners, and fail loudly when the selector cannot decide, instead of silently skipping.

## Claims drawn from this source

- **Eval dataset versioning is a routing system, not a test-count cut.** It receives a change, classifies what it might affect, chooses the fastest responsible checks, and records the decision, with selection and execution kept separate so a suspicious pull request is reviewable.
- **The change signal comes from git diff, dependency mapping, and risk tiering.** File paths and dependency graphs are static evidence, test-run coverage and evaluation history are dynamic evidence, and ownership labels and risk tiers are human-maintained evidence; mature teams combine all three.
- **Stale mappings are a first-order failure.** A mapping accurate in January can be misleading in July because product architecture changes, shared libraries move, prompts evolve, and datasets drift; the map needs a review cadence, triggered after incidents, major refactors, and new product areas.
- **Review the policy on a fixed cadence.** A monthly review works for many active teams, high-change areas may need weekly attention, and escaped defects should trigger immediate review because they are evidence that a test, mapping, baseline, dataset, or risk assumption was wrong.
- **Silent skips and failures to select are the worst outputs.** CI should fail loudly when selection itself fails; an empty selection set should be treated as a special case, not an automatic pass, and for code, data, prompt, workflow, or UI changes it needs a smoke fallback with a warning in the report.
- **Quarantine is tracked, not deletion.** A flaky check should not block every release forever, but quarantine is not deletion; quarantined checks carry owners, reasons, and expiry dates, and the quarantine list is reviewed in the same forum as eval dataset versioning metrics.
- **Shared ownership keeps the map honest.** Central QA ownership without product participation creates stale rules; product ownership without QA review creates optimistic rules; shared ownership is slower at first and faster later, with the policy living in the repository near the configuration.
