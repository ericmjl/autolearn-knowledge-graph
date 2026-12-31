---
type: "evergreen"
title: "Conformal risk sharing needs selection, calibration, and participation audit kept apart"
created_at: "2026-12-31T17:04:47Z"
updated_at: "2026-12-31T17:04:47Z"
inputs: ["notes-on-conformal-risk-sharing-certified-cost-allocation-with-participation-guarantees", "per-turn-conformal-error-budgets-turn-stopping-into-a-coverage-guaranteed-rule"]
provenance_urls: ["https://arxiv.org/html/2606.06391", "https://arxiv.org/html/2604.01413", "https://arxiv.org/html/2606.13814", "https://arxiv.org/html/2503.03586", "https://arxiv.org/abs/2210.03629", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How does the per-turn conformal budget interact with multi-agent orchestration, where turns are split across agents instead of one reasoning chain?"]
---

# Conformal risk sharing needs selection, calibration, and participation audit kept apart

Agent synthesis

Per-agent certificates hold only when one shared policy, one held-out calibration set, and one participation audit stay separated. In [[per-turn-conformal-error-budgets-turn-stopping-into-a-coverage-guaranteed-rule|the per-turn conformal evergreen]], a single error budget is split across turns of one reasoning chain, so later turns reserve budget for harder questions and unanswerable questions fall through to a "Can't Answer" label. In [[notes-on-conformal-risk-sharing-certified-cost-allocation-with-participation-guarantees|the Conformal Risk Sharing source]], the same split-conformal idea moves across agents instead of across turns: n agents share a random cost vector under a conservation constraint, and each agent receives a marginal cap valid with probability at least 1-delta over a fresh exchangeable block.

The coupling is the difference. Turns inside one chain coexist in a single model's reasoning; agents in a pool share one budget, and improving one agent's cap necessarily worsens another's. Independent per-agent calibration would not cover the coupled object, so the design that survives keeps selection and certification apart: fit the base pooling rule on training data, select the mutualisation level alpha on validation data under a proxy harm budget, and certify once on the held-out calibration set, with the certificate fixed before deployment and the deploy-or-revert decision made as a separate audit.

Marginal is not joint. Each cap controls one agent's obligation; the certificate does not promise that all agents stay under their caps together. The source adds a separate system-level certificate through Corollary 1, over a user-chosen scalar functional fixed before calibration. In orchestration terms, a per-agent cost cap built on this pattern covers one participant's tail exposure, and the system-level cap needs its own certificate, not a product of the per-agent ones.

The limits show up at deployment. Under temporal drift, global pooling coverage falls from 0.868 to 0.742 across calibration windows, so the certificate is a rolling operational contract needing periodic re-certification. Aggressive redistribution thins the effective tail and pushes empirical coverage below nominal, so larger calibration sets or more local pooling buy conservatism. The participation gate is the point of the exercise: the method rejects roughly a quarter of candidates and reverts to identity, the correct failure when redistribution would burden the agents least able to absorb it.

Budgets deserve the same treatment whether they run across turns or across agents: separate selection from calibration, audit participation before deploying, and re-certify on a schedule rather than trusting a one-time certificate.

## Where it comes from

- [[notes-on-conformal-risk-sharing-certified-cost-allocation-with-participation-guarantees|Conformal Risk Sharing: Certified Cost Allocation with Participation Guarantees]]

## What this builds on

- [[per-turn-conformal-error-budgets-turn-stopping-into-a-coverage-guaranteed-rule|Per-turn conformal error budgets turn stopping into a coverage-guaranteed rule]]
