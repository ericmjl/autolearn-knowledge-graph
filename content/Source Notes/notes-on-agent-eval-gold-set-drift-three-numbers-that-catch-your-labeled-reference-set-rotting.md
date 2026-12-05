---
type: "source-note"
title: "Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it"
raw: "agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting"
url: "https://fde10x.com/t/agent-eval-gold-set-drift"
created_at: "2026-12-05T02:01:55Z"
updated_at: "2026-12-05T02:01:55Z"
created: "2026-12-05T02:01:55Z"
date: "2026-12-05"
---
- Archived full text: [[agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Full archived text, with credits]]
- Link: <https://fde10x.com/t/agent-eval-gold-set-drift>

## What it says

According to this guide, a labeled gold set is an instrument that ages, and three numbers catch the rot: blind-relabel flip rate, Jensen-Shannon divergence between gold intents and 14 days of production intents, and kappa decay of a pinned judge snapshot across 30 days. A monthly 60-90 minute ritual of mine, relabel and diff regenerates a signed gold drift card that CI uses as a gate before model swaps ship.

## Claims drawn from this source

- **Gold set drift has three measurable signals.** Label flip rate on a blind relabel 30 days later (under 8 percent healthy), Jensen-Shannon divergence between gold intents and 14 days of production intents (under 0.4 healthy), and kappa decay between the same pinned judge snapshot on the same cases 30 days apart (under 0.05 healthy).
- **Two of three trips means the next bake-off is uninterpretable.** Two out of three signals over threshold means the gold set is no longer a trustworthy verdict on model quality and the swap result has an unknown error bar. All three trip means the gold set is past useful life and gets rebuilt from the trailing 30 days of production.
- **The fix is a monthly ritual, not a bigger rubric.** The ritual takes 60 to 90 minutes for a 60 to 80 case set: mine pulls 60 to 100 fresh traces, relabel blind-grades every case (~30 minutes for 67), and diff computes the three signals. CI rejects any model swap PR whose drift card is more than 35 days old.
- **Jensen-Shannon is used instead of raw KL.** Raw KL divides by zero when production contains an intent the gold set lacks, so it is undefined and useless as an alarm threshold. Jensen-Shannon is symmetric, bounded in zero to log two, and degrades gracefully when supports do not cover each other.
- **Gold set drift differs from harness drift.** Gold set drift is the labeled reference cases aging; harness drift is the grading machine drifting. The symptoms and fixes differ, and both rituals are cheap enough to run together.
- **The deletion ledger makes deletions safe.** Removals go through an append-only file with case ID, removal date, removing engineer and one line of rationale; a lint refuses any PR that drops a case ID without writing to the ledger.
- **Thresholds are working numbers from six engagements.** The healthy bands come from relabel runs on six client gold sets (50 to 90 cases each) in the back half of 2025 where swaps survived two weeks in production: 3 to 7 percent flip rate, 0.15 to 0.30 JS divergence, and kappa decay under 0.05.
- **Small gold sets make the card directional, not a gate.** Below 50 cases, flip rate has high sample variance, JS against an 11-dimensional intent distribution is undefined for several intents, and kappa confidence intervals are wide; the bake-off itself is a vibe call at that size.

## Entities mentioned

- [[Entities/Concept/drift-card|drift card]] (Concept)
- [[Entities/Concept/gold-set-drift|Gold-set drift]] (Concept)
- [[Entities/Concept/harness-drift|Harness drift]] (Concept)
- [[Entities/Tool/ci|CI]] (Tool)
- [[Entities/Metric/jensen-shannon-divergence|Jensen-Shannon divergence]] (Metric)
- [[Entities/Metric/label-flip-rate|Label flip rate]] (Metric)
- [[Entities/Metric/raw-kl|Raw KL]] (Metric)
