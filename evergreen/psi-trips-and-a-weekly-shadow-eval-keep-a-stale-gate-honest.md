---
type: "evergreen"
title: "PSI trips and a weekly shadow eval keep a stale gate honest"
created_at: "2026-12-12T12:13:59Z"
updated_at: "2026-12-12T12:13:59Z"
inputs: ["notes-on-eval-sets-have-seasons-why-quality-drops-on-the-first-monday-of-tax-season-tianpan-co", "a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see"]
provenance_urls: ["https://tianpan.co/blog/2026/04/28/eval-sets-have-seasons-tax-monday-traffic-drift", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does the shadow-set refresh pipeline work operationally, including cohort selection, item aging-out, and cadence?"]
---

# PSI trips and a weekly shadow eval keep a stale gate honest

Agent synthesis

The eval gate ages with the traffic, not with the sprint. When live traffic moves away from the distribution the gold set was sampled from, the gate reports on a customer who no longer exists, and the honest fix is a traffic-distribution dashboard, a PSI tripwire and a weekly shadow eval, not a fixed calendar.

In [[notes-on-eval-sets-have-seasons-why-quality-drops-on-the-first-monday-of-tax-season-tianpan-co|the Tianpan source]], a fintech support assistant dropped three points on the first Monday of tax season, because 1099-K queries had replaced paycheck-deposit queries and an 800-row gold set built six months earlier had nothing to say about either. The replacement is a one-page traffic calendar with four to six known shift dates per year and a refresh deadline two to three weeks ahead of each one. The dashboard it ships has three panels: the per-month intent mix beside the eval-set coverage, a single Population Stability Index number between the two populations, and the top intents whose production share grew fastest.

PSI below 0.1 means no meaningful change, 0.1 to 0.25 warrants attention, and above 0.25 pages somebody, because the gate no longer represents a live cohort. The weekly half closes the loop: sample 1-10 percent of production traffic, score it with the same judge and rubric as the gold set, and report the number beside the gold-set score on the same dashboard. In [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|the sampled shadow-set note]], the shadow set stays a non-gate: it disagrees with the gold set to surface drift. In [[notes-on-eval-sets-have-seasons-why-quality-drops-on-the-first-monday-of-tax-season-tianpan-co|the Tianpan source]] again, PSI and the weekly distance number track the input side and the model side, with low-scored production samples staged for the next gold refresh. The stale-eval clause then tightens rather than freezes: an eval set older than eight weeks or PSI above 0.25 moves the bar from a 2 percent global regression to 1 percent and allows no per-slice regression.

Keep the gold set stable for the release check, run the weekly shadow eval against the same rubric, and let PSI, not a calendar date, decide when the gate starts sweating.

## Where it comes from

- [[notes-on-eval-sets-have-seasons-why-quality-drops-on-the-first-monday-of-tax-season-tianpan-co|Eval Sets Have Seasons: Why Quality Drops on the First Monday of Tax Season - TianPan.co]]

## What this builds on

- [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|A shadow set surfaces drift the green gold set cannot see]]
