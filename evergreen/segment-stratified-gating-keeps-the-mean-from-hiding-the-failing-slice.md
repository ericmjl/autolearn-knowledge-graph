---
type: "evergreen"
title: "Segment-stratified gating keeps the mean from hiding the failing slice"
created_at: "2026-12-19T15:11:12Z"
updated_at: "2026-12-19T15:11:12Z"
inputs: ["notes-on-aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment", "a-judge-may-gate-ci-only-after-chance-corrected-kappa-position-swap-and-per-metric-checks"]
provenance_urls: ["https://dev.to/marcuswwchen/aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment-3oe0", "https://genalphai.com/llm-as-judge-evaluation-close-the-human-review-gap/", "https://selfship.ai/blog/llm-as-a-judge/", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do per-metric thresholds interact when a blended pass rate passes but one metric such as safety fails - who decides the exception?"]
---

# Segment-stratified gating keeps the mean from hiding the failing slice

Agent synthesis

A blended pass rate is the wrong default for a multi-tenant agent suite, because the average is built from cases that are not interchangeable. According to [[notes-on-aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment|the segment-gating source]], a Qwen2.5-7B fine-tune moved the 1,200-case aggregate from 87.1% to 87.4% while one customer's 47-case slice fell from 43/47 to 36/47, and that 4%-of-set slice stayed invisible in the mean.

The mechanism: tag every eval case with its segment, log production calls with the customer ID attached, sample the eval set stratified by customer with a floor per segment, and gate CI on the minimum slice over a 20-case confidence floor, not on the mean. A slice with fewer than 20 cases swings 16 points if one case flips, so low-confidence slices get printed but not gated. The gate points at the wound; reading the failing traces supplies the cause.

Set beside [[a-judge-may-gate-ci-only-after-chance-corrected-kappa-position-swap-and-per-metric-checks|the per-metric gate note]], the two mechanisms attack the same blind spot from different coordinates: in that note, each metric passes or fails on its own line and the protocol re-runs on change, while in [[notes-on-aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment|the segment-gating source]], CI gates the worst slice instead of the blended average, so a pass rate can be green on the metric yet red on a slice, or red on the metric yet green on the mean.

The blocked slice routes to a 10-minute human review rather than a flat stop, because false blocks are real (a small slice flips on a flaky case) and shipping a regression to a paying customer costs more than a few false alarms. Accept the false alarms, cluster segments into families once they number in the thousands, and re-audit the segment dimensions themselves, since the customer dimension was chosen right while document-length stayed invisible for two months. (see: [[notes-on-aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment|gating on the minimum segment instead of the weighted mean]])

## Where it comes from

- [[notes-on-aggregate-eval-scores-hid-a-14-point-regression-in-one-user-segment|Aggregate eval scores hid a 14-point regression in one user segment]]

## What this builds on

- [[a-judge-may-gate-ci-only-after-chance-corrected-kappa-position-swap-and-per-metric-checks|A judge may gate CI only after chance-corrected kappa, position-swap, and per-metric checks pass]]
