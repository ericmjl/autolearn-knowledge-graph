---
type: "evergreen"
title: "Weekly intake, monthly promotion, quarterly re-balance keep eval sets honest"
created_at: "2026-12-13T20:10:14Z"
updated_at: "2026-12-13T20:10:14Z"
inputs: ["notes-on-ai-engineering-evals-regression-gates-in-ci", "a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see"]
provenance_urls: ["https://www.kunalganglani.com/blog/ai-engineering-evals-gates", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should a shadow eval set be refreshed and governed so its slices stay representative without becoming a release gate?"]
---

# Weekly intake, monthly promotion, quarterly re-balance keep eval sets honest

Agent synthesis

Weekly intake, monthly promotion, and quarterly re-balance keep eval sets representative without turning them into a release gate.

The construction comes from [[notes-on-ai-engineering-evals-regression-gates-in-ci|the new source]]: top new failure cases land weekly in an incoming bucket, a subset gets promoted to the golden set after labeling on a monthly cadence, and quarterly re-balancing retires dead cases and re-balances the slices. Four drift signals route the loop: a spike in fallback or deflection rate, an increase in tool error rate, an increase in no-relevant-context retrieval outcomes, and a distribution shift in input lengths or languages. The loop watches the set, not the release, so it never becomes a release gate.

That completes the shadow-set picture in [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|the shadow-set note]]: the shadow set answers whether today's items still look like production, never whether a release may ship. Slices that drift out stale the same way, and the four signals fire before the gold dashboard moves. The gold set stays stable for regression deltas; the shadow set evolves with the traffic and rots on the cadence the team signs off on.

The combination adds the owner and the trigger: cadence without drift-signal triggers just re-balances the same traps on a schedule, so the four signals route the weekly intake instead of the calendar alone. The signals make the watch automatic: the fallback spike, the tool error rate, the no-relevant-context retrieval rate, and the length-or-language shift tell a team a slice stopped looking like production before the pass rate moves.

Wire the shadow-set governance loop into the same weekly-monthly-quarterly rhythm as the golden set, name the owner of promotion and retirement steps, and wire the four drift signals into the same alert stream before the first slice goes stale.

## Where it comes from

- [[notes-on-ai-engineering-evals-regression-gates-in-ci|AI Engineering Evals: Regression Gates in CI]]

## What this builds on

- [[a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see|A shadow set surfaces drift the green gold set cannot see]]
