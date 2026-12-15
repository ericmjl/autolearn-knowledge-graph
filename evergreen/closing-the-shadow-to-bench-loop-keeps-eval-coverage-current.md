---
type: "evergreen"
title: "Closing the shadow-to-bench loop keeps eval coverage current"
created_at: "2026-12-15T01:11:20Z"
updated_at: "2026-12-15T01:11:20Z"
inputs: ["notes-on-eval-datasets-that-hold-up-over-time-mohith-g", "a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see"]
provenance_urls: ["https://mohithg.com/writing/eval-datasets-that-hold-up.html", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do shadow eval sets get refreshed in production and who owns the refresh so blind spots don't stay blind?"]
---

# Closing the shadow-to-bench loop keeps eval coverage current

Agent synthesis

A bench that never refreshes rots into a museum piece, and a shadow set that flags without reporting back is an alarm that trains nothing. Closing that loop keeps eval coverage current: the shadow surfaces production drift, and a disciplined triage path turns its flags into bench cases. In [[notes-on-eval-datasets-that-hold-up-over-time-mohith-g|the new source]], that loop runs through provenance tags, monthly or quarterly refresh from production, and per-case discrimination tracking.

In [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|the sampled shadow-set note]], the shadow set runs in parallel with the gold set: it reports whether today's items still look like production, and disagreement is the drift alarm. The missing second half comes from [[notes-on-eval-datasets-that-hold-up-over-time-mohith-g|the new source]]: flags are only signal when they flow into the bench. Without triage, the shadow keeps surfacing the same kinds of failures because nothing feeds the synthetic bench; with triage, the synthetic bench grows to cover what shadow caught, and the shadow becomes the long tail of unanticipated failures. A case that passes 100% across the last 50 prompt versions gets retired or made harder, while a case fluctuating 60%-90% across prompt versions stays load-bearing, and after a year the bench converges toward 30% production-derived, 40% historical regression, 20% adversarial, and 10% happy-path cases.

Severity tiers keep the bench actionable: critical cases block merges on regression, aspirational cases stay on a quality dashboard, and bench versioning makes a pass-rate drop attributable to the prompt rather than the bench. The discipline costs a few hours a month, and it turns an eval signal that quietly decays into one the team can trust years from now. Run the shadow set as a watcher and close the loop every cycle: triage flags into candidate cases, refresh from production, retire the stale, and version every change.

## Where it comes from

- [[notes-on-eval-datasets-that-hold-up-over-time-mohith-g|Eval datasets that hold up over time: Mohith G]]

## What this builds on

- [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|A shadow set surfaces drift the green gold set cannot see]]
