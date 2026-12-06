---
title: "positive inter-step error correlation"
---

Positive inter-step error correlation is a failure mechanism in which an agent persists in an incorrect tool call rather than recover, so long tasks accumulate failure faster than an i.i.d.-step baseline.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]] — "The mechanism is positive inter-step error correlation"

## Relations

- contrasts with [[Entities/Concept/i.i.d.-step-baseline|i.i.d.-step baseline]] — "positive inter-step error correlation: once an agent makes an incorrect tool call, it tends to persist in that error rather than recover, so long tasks accumulate failure at a rate faster than the geometric i.i.d.-step baseline" ([[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]])
- depended on by [[Entities/Metric/reliability|Reliability]] — "Reliability decays super-linearly with task duration, so pass^k must be reported as a decay profile per duration bucket, not a single headline number. The mechanism is positive inter-step error correlation" ([[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
