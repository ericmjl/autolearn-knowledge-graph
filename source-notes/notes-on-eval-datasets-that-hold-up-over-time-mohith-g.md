---
type: "source-note"
title: "Notes on: Eval datasets that hold up over time: Mohith G"
raw: "eval-datasets-that-hold-up-over-time-mohith-g"
url: "https://mohithg.com/writing/eval-datasets-that-hold-up.html"
created_at: "2026-12-15T01:02:31Z"
updated_at: "2026-12-15T01:02:31Z"
---

# Notes on: Eval datasets that hold up over time: Mohith G

- Source: [[eval-datasets-that-hold-up-over-time-mohith-g]]
- Link: <https://mohithg.com/writing/eval-datasets-that-hold-up.html>

## What it says

The article argues that eval datasets decay in three ways and that a bench stays useful only with light, regular curation: provenance tags on every case, regular refresh from production traffic, per-case discrimination tracking, severity tiers separating must-pass from nice-to-pass, rotation of synthetic cases, bench versioning, and triage of shadow-eval failures into the bench. A healthy year-old bench is roughly 30% real-production-derived, 40% historical regression, 20% adversarial, and 10% happy-path cases.

## Claims drawn from this source

- **Eval datasets decay in three ways.** Distribution drift, solved-case rot, and rubric drift turn a bench into a museum piece that returns numbers and tells you nothing useful.
- **Tag every case with provenance.** Each case records when it was added, why it was added, the source (real user input or synthetic), and the owner responsible for keeping it relevant. Without that metadata, you cannot tell a case retired-for-a-fixed-bug from one that still matters.
- **Refresh the bench from production on a monthly or quarterly cadence.** Sample N production interactions each cycle, add a case if none is similar, or update it if the production version is more current or more challenging. This keeps the bench drifting toward production naturally.
- **Measure per-case discrimination, not just aggregate pass rates.** A case that passes 100% across the last 50 prompt versions is no longer useful; a case that fluctuates between 60% and 90% across prompt versions is doing real work and should stay as load-bearing.
- **Separate must-pass cases from nice-to-pass cases.** Tag severity so merges block on regressions in critical cases, while aspirational cases stay on a quality dashboard and never gate shipping.
- **Rotate the synthetic cases.** Each model upgrade, major prompt rewrite, or new feature surface, write 5-10 new adversarial cases targeting failure modes that did not exist before and retire 5-10 that no longer apply.
- **Version the bench itself.** Tag the bench version in eval results so a pass-rate drop can be attributed to the prompt rather than the bench, and so old prompt versions can be re-run against the current bench.
- **Triage shadow-eval failures into the bench.** A shadow flag goes through engineer review, becomes a candidate case if the failure mode is real, and closes the loop; the synthetic bench grows to cover what the shadow caught and the shadow becomes the long tail of unanticipated failures.
