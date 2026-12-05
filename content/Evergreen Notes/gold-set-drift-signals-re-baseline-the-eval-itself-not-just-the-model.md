---
type: "evergreen"
title: "Gold-set drift signals re-baseline the eval itself, not just the model"
created_at: "2026-12-05T02:04:45Z"
updated_at: "2026-12-05T02:04:45Z"
inputs: ["notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting", "eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation"]
provenance_urls: ["https://fde10x.com/t/agent-eval-gold-set-drift", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should teams re-baseline agent evals when the production traffic entering the suite shifts faster than the weekly cadence proposed?"]
created: "2026-12-05T02:04:45Z"
date: "2026-12-05"
---
Agent synthesis

Gold-set drift signals re-baseline the eval itself, not just the model, because the labeled cases an eval runs against rot while the harness stays pinned. A calendar cadence re-runs the same frozen cases against a fresh baseline and blesses a snapshot of yesterday.

According to the gold drift guide, three signals catch the rot: blind-relabel flip rate under 8 percent, Jensen-Shannon divergence under 0.4 between gold-set intents and 14 days of production intents, and kappa decay under 0.05 between the same pinned judge snapshot run 30 days apart. A monthly 60-to-90-minute ritual (mine, relabel, diff) regenerates a signed drift card, and CI rejects model-swap PRs whose card is more than 35 days old. That sharpens the cadence note (see: eval baselines need a re-baseline cadence matched to the domain, not a one-time validation): the cadence note fixes when to re-baseline, but the drift card fixes whether the baseline was ever worth re-baselining against.

Two of three signals over threshold means the next bake-off result has an unknown error bar and the swap must wait; all three means rebuild the gold set from the trailing 30 days of production. The healthy bands come from six 2025 engagements where swaps survived two weeks in production, and the deletion ledger forces every removed case to carry a recorded rationale, which stops the quiet case losses that smear the signal. Below 50 cases the card reads as directional only.

Run the three signals monthly, sign the card, gate swaps on it, and treat the calendar as the floor, not the trigger (see: reference datasets on a cadence turn static evals into a production watch).

## Where it comes from

- [[notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]]

## What this builds on

- [[eval-baselines-need-a-re-baseline-cadence-matched-to-the-domain-not-a-one-time-validation|Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation]]

## Entities mentioned

- [[Entities/Concept/drift-card|drift card]] (Concept)
- [[Entities/Concept/gold-set-drift|Gold-set drift]] (Concept)
- [[Entities/Concept/model-swap-prs|model-swap PRs]] (Concept)
- [[Entities/Tool/ci|CI]] (Tool)
- [[Entities/Tool/deletion-ledger|deletion ledger]] (Tool)
- [[Entities/Dataset/gold-set|gold set]] (Dataset)
- [[Entities/Metric/blind-relabel-flip-rate|blind-relabel flip rate]] (Metric)
- [[Entities/Metric/jensen-shannon-divergence|Jensen-Shannon divergence]] (Metric)
- [[Entities/Metric/kappa-decay|kappa decay]] (Metric)
- [[Entities/Paper/gold-drift-guide|gold drift guide]] (Paper)
