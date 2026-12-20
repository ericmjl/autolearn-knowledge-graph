---
type: "evergreen"
title: "Drift evidence, not the calendar, triggers the gold set refresh"
created_at: "2026-12-20T14:10:02Z"
updated_at: "2026-12-20T14:10:02Z"
inputs: ["notes-on-how-to-catch-prompt-regressions-after-a-model-update", "a-living-regression-dataset-needs-scheduled-re-validation-not-just-growth"]
provenance_urls: ["https://latitude.so/blog/catch-prompt-regressions-after-model-updates", "https://aitestingreviews.com/how-to-detect-evaluation-drift-in-llm-test-suites-before-your-scores-become-meaningless/", "https://www.arthur.ai/column/regression-test-datasets-ai-agents-production-failures", "https://www.splunk.com/en_us/blog/artificial-intelligence/rag-failure-modes.html", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What triggers a monthly refresh of stale golden examples in a living regression dataset - age, score movement, or drift in traffic distribution?"]
---

# Drift evidence, not the calendar, triggers the gold set refresh

Agent synthesis

Drift evidence, not the calendar, triggers the gold set refresh. A golden set swapped on a fixed date still hides the slice where a silent model update or a shifted input distribution has already moved quality; the refresh has to be driven by the slice where the score moves.

The mechanism is version-linked trace scoring. In [[notes-on-how-to-catch-prompt-regressions-after-a-model-update|the regression source]], every logged output records its prompt version, model, and parameters, so a score drop with an unchanged prompt version is the definition of drift. A gold set of roughly 100 to 300 diverse, non-overlapping pairs, refreshed from real production traffic rather than from imagined edge cases, is measured in slices by intent, user segment, and content type, because a shift shows up in one cohort before the overall number moves. The online judge samples rather than judging everything: the worked example scores a 20% slice of traffic with a 92% alignment against human labels, and the refresh is gated on the measured delta, not on the clock.

The synthesis with [[a-living-regression-dataset-needs-scheduled-re-validation-not-just-growth|the living regression note]] is a feedback loop that closes the cycle: production failures become traces, traces become named Signals with an occurrence count over a window, and the fix plus a regression test promoted from the real failing trace feeds back into the golden set. A monthly refresh on the calendar sets the outer cadence; the slice-level drift alarm decides whether the refresh fires early. Growth alone keeps the set fresh. The drift alarm keeps it honest.

Record the prompt version, model, and parameters on every logged output, score slices separately, and promote failing traces into the gold set as regression tests so the next refresh reflects the traffic that actually broke.

## Where it comes from

- [[notes-on-how-to-catch-prompt-regressions-after-a-model-update|How to catch prompt regressions after a model update]]

## What this builds on

- [[a-living-regression-dataset-needs-scheduled-re-validation-not-just-growth|A living regression dataset needs scheduled re-validation, not just growth]]
