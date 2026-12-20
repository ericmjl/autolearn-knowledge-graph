---
type: "evergreen"
title: "Four rot modes hide underneath the green"
created_at: "2026-12-15T20:11:22Z"
updated_at: "2026-12-20T04:07:25Z"
inputs: ["notes-on-the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product", "weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest", "notes-on-the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product-e0ec6f"]
provenance_urls: ["https://tianpan.co/blog/2026-07-05-the-golden-dataset-that-rots", "https://www.kunalganglani.com/blog/ai-engineering-evals-gates", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://tianpan.co/blog/2026/07/05/the-golden-dataset-that-rots"]
refutation_status: "untested"
answers_questions: ["What does a drift signal trigger that the four standard signals (fallback rate, tool errors, retrieval, length shift) miss in eval-set governance?", "How do eval sets older than six months signal failure versus a frozen golden set?"]
---

# Four rot modes hide underneath the green

Agent synthesis

A golden eval set keeps passing while it stops resembling production. The failure is silent: nothing breaks, the checks keep landing, and the score stays green on a distribution that no longer exists. Four rot modes hide underneath that green: coverage gaps from shipped features the set never sampled, stale labels as ground truth shifts under policy or quality-bar changes, distribution skew that makes the aggregate score a weighted average over the wrong weights, and overfitting to the frozen set, where every prompt tweak becomes a run against the same few hundred cases and Goodhart's law does the rest.

In [[notes-on-the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product|the rot-modes source]], a passing score on a rotted set is worse than no eval at all, because a green check manufactures confidence while a missing eval makes a team cautious; a dataset skewed toward simple queries overestimates production quality, with Meta AI reporting accuracy dropping twenty-five to thirty percent once measured on a realistic distribution (ninety on the set, sixty in reality); and the dataset is treated as a living asset, versioned like code, with ground-truth changes under code review and deletions handled as production risk.

In [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|the cadence evergreen]], four drift signals route the weekly intake: fallback rate, tool error rate, no-relevant-context retrieval, and length-or-language shift. Those signals fire before the gold dashboard moves, but they name throughput symptoms, not the rot modes underneath. The cadence needs a coverage lens for intake, which features the set has never sampled, a ground-truth review for promotion, which labels no longer match the current bar, a skew check for the mix, which slices carry the wrong weight, and the quarterly re-balance doubles as the anti-Goodhart purge of cases the model has learned to pass.

Budget the maintenance cost the same way code is budgeted: wire the four rot modes into the weekly intake, the monthly promotion, and the quarterly re-balance, and treat the set's pass rate as a coverage statement rather than a number alone.

## Where it comes from

- [[notes-on-the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product|The Golden Dataset That Rots: Why Your Eval Set Drifts Out of Sync With Your Product - TianPan.co]]
- [[notes-on-the-golden-dataset-that-rots-why-your-eval-set-drifts-out-of-sync-with-your-product-e0ec6f|The Golden Dataset That Rots: Why Your Eval Set Drifts Out of Sync With Your Product - TianPan.co]]

## What this builds on

- [[weekly-intake-monthly-promotion-quarterly-re-balance-keep-eval-sets-honest|Weekly intake, monthly promotion, quarterly re-balance keep eval sets honest]]
