---
title: "holdout"
---

Holdout is a reserved set of cases kept separate from training and selection to give an independent measure of real-world quality and reliability.

**Type:** Concept  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/high-abstention-means-the-holdout-is-not-certifying-the-judge|High abstention means the holdout is not certifying the judge]] — "the independent holdout answers reliability questions, not whether the judge's inputs carry the evidence"
- [[Source Notes/notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|Notes on: Your held-out cases get spent the moment the agent sees them, Blog, SygentAI]] — "the holdout gets metered looks and only aggregate numbers and case IDs, never individual failures."
- [[Evergreen Notes/recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]] — "The natural-distribution holdout does not de-risk the decision by itself"
- [[Evergreen Notes/sealing-traffic-derived-holdouts-stops-eval-set-overfitting|Sealing traffic-derived holdouts stops eval-set overfitting]] — "the Active pool becomes a training target and the Holdout becomes an independent measure of real-world quality"
- [[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]] — "validate on an untouched holdout that reflects the natural distribution"

## Relations

- contrasts with [[Entities/Metric/satisfied-but-failed-rate|satisfied-but-failed rate]] — "The gate also pairs human-validated satisfaction with a 57.5% satisfied-but-failed rate, so the holdout can look clean while the judge certifies the wrong construct" ([[Evergreen Notes/high-abstention-means-the-holdout-is-not-certifying-the-judge|High abstention means the holdout is not certifying the judge]])
- depends on [[Entities/Concept/natural-production-distribution|natural production distribution]] — "It assumed labels drawn from the natural production distribution and graded the judge on that same distribution. The new source shows the two moving parts must be fixed in order: resample the set for rare failures, tune on the rebalanced data, then validate on an untouched holdout that reflects the natural distribution" ([[Evergreen Notes/threshold-tuning-survives-rare-failures-only-with-deliberate-oversampling|Threshold tuning survives rare failures only with deliberate oversampling]])
- depends on [[Entities/Method/quarantine|quarantine]] — "quarantine them for a defined period before they become eligible for the holdout" ([[Source Notes/notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|Notes on: Your held-out cases get spent the moment the agent sees them, Blog, SygentAI]])
- contrasts with [[Entities/Concept/abstention|abstention]] — "abstention is the falsifier of the holdout's claim" ([[Evergreen Notes/high-abstention-means-the-holdout-is-not-certifying-the-judge|High abstention means the holdout is not certifying the judge]])
- contrasts with [[Entities/Concept/abstention-rate|Abstention rate]] — "treat the abstention rate as the falsifier of the holdout's claim" ([[Evergreen Notes/recalibrated-judges-hold-on-current-traffic-the-holdout-cannot-certify-hidden-failures|Recalibrated judges hold on current traffic; the holdout cannot certify hidden failures]])
- contrasts with [[Entities/Concept/active-pool|Active pool]] — "the Active pool becomes a training target and the Holdout becomes an independent measure of real-world quality" ([[Evergreen Notes/sealing-traffic-derived-holdouts-stops-eval-set-overfitting|Sealing traffic-derived holdouts stops eval-set overfitting]])
- contrasts with [[Entities/Concept/development-set|development set]] — "The development set gets unlimited looks; the holdout gets metered looks and only aggregate numbers and case IDs, never individual failures." ([[Source Notes/notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|Notes on: Your held-out cases get spent the moment the agent sees them, Blog, SygentAI]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
