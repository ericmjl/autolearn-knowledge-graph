---
type: "evergreen"
title: "Evaluation instruments decay with age and exposure, and refresh restores discriminative power"
created_at: "2026-12-10T15:15:58Z"
updated_at: "2026-12-10T15:15:58Z"
inputs: ["notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation", "reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch"]
provenance_urls: ["https://arxiv.org/html/2602.16763v4", "https://www.codexical.com/posts/2026-06-18-llm-production-drift-reference-dataset", "https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What cadence and anchor-selection method works for reference datasets in production - how do you pick the 50-200 behavioral anchors and how often do you re-baseline?"]
---

# Evaluation instruments decay with age and exposure, and refresh restores discriminative power

Agent synthesis

An evaluation instrument decays. Repeated optimization against a stable target compresses the spread between top models, and the compression grows with age.

According to [[notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation|the saturation study]], 29 of 60 benchmarks show high or very high saturation, with the proportion rising from 42.9% for benchmarks released within the past 24 months to 54.5% for those older than 60 months, and a Bayesian regression (R2 = 0.884) assigns the signal most strongly to age and test-set scale. According to [[notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation|the saturation study]], public test sets, closed-ended formats, and templated construction do not prevent the loss, while expert curation does, with ARC-AGI and BIG-Bench Hard remaining unsaturated despite prolonged exposure.

[[reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|The reference-dataset note]] says a small set of behavioral anchors, roughly 50 to 200 inputs, re-evaluated against the baseline on a cadence turns a static golden set into a production watch. The synthesis adds a sharper requirement: the cadence watches drift in the anchors, but it says nothing about the discriminative power of the instrument itself. A reference set that stops separating top models keeps reporting pass rates while telling you nothing. According to [[notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation|the saturation study]], the principled trigger for a refresh is the loss of statistical separation: re-baseline or retire the instrument once frontier systems become indistinguishable, and raise resolution in the meantime with larger test sets, stratified reporting, and uncertainty-aware statistics rather than aggregated peak scores.

Keep the anchor set and the cadence, but treat the instrument as a lifecycle object: monitor the spread between top slices, report confidence intervals beside pass rates, and refresh before the top models stop differing.

## Where it comes from

- [[notes-on-when-ai-benchmarks-plateau-a-systematic-study-of-benchmark-saturation|When AI Benchmarks Plateau: A Systematic Study of Benchmark Saturation]]

## What this builds on

- [[reference-datasets-on-a-cadence-turn-static-evals-into-a-production-watch|Reference datasets on a cadence turn static evals into a production watch]]
