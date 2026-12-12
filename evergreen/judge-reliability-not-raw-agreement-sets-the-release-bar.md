---
type: "evergreen"
title: "Judge reliability, not raw agreement, sets the release bar"
created_at: "2026-12-12T06:15:41Z"
updated_at: "2026-12-12T06:15:41Z"
inputs: ["notes-on-llm-as-judge-reliability-the-cohen-s-kappa-every-production-eval-needs-gen-i", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration"]
provenance_urls: ["https://genalphai.com/llm-as-judge-reliability-the-cohens-kappa-every-production-eval-needs/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you detect judge drift automatically from production data, and who owns the re-validation loop?"]
---

# Judge reliability, not raw agreement, sets the release bar

Agent synthesis

A release gate holds only as long as the judge's own measured reliability holds, so the gate must track kappa and bias, not just score stability and drift. Raw agreement lies: a judge that labels everything good scores 95% raw agreement on a traffic mix that is mostly good while adding zero information beyond the base rate, and a stable dashboard cannot distinguish "the product held" from "the judge stopped measuring."

The measurement stack comes from [[notes-on-llm-as-judge-reliability-the-cohen-s-kappa-every-production-eval-needs-gen-i|the Genαi source]]: kappa tiers of 0.61 for low-stakes checks, 0.81 for release gates, 0.90 with a bootstrap CI for safety contexts, and a stop-ship below 0.40; the sample-size math behind those tiers (roughly 200 paired labels to estimate kappa near 0.60, roughly 400 near 0.40, and around 800 hand-annotated samples stratified to mirror production traffic at roughly a 30/70 positive split with 20% double-labeling for high-stakes work); five failure modes with measured effect sizes (position bias, verbosity bias, self-preference bias, prompt-template sensitivity, judge drift); and the drift-attribution machinery itself: a fixed human-labeled anchor set re-scored at steady intervals, a betting e-process for anytime-valid inference, and a decision function that forces RE-ALIGN on a model-version change, a pass-rate at or above 95% or at or below 5%, or a kappa drop of 0.05 or more, STOP-SHIP below 0.40, and MONITOR between 0.61 and 0.81. Raw rolling z-tests false-alarm on 75% of drift-free streams, so the anchor set is the only trustworthy clock.

That complements [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|the claim-level re-validation note]]: its release gate keys off validation evidence and re-runs the judge whenever the model, prompt, or retrieval drifts, but it never says how many labels a kappa estimate needs, what the bias effect sizes mean, or what the pass-rate fence is. The measured reliability bar is what turns the re-validation cadence into a decision. Two clocks run on every deployment, the candidate model and the judge model, and the anchor set is the fixed reference that separates the two; without it, a regression either way is unattributable, which is what its cadence cannot supply on its own.

Gate every release on a measured kappa and bias bar with a fixed anchor set re-scored on every component change, and treat a stable pass rate or a favorable drift attribution as a monitoring signal, never as a verdict.

## Where it comes from

- [[notes-on-llm-as-judge-reliability-the-cohen-s-kappa-every-production-eval-needs-gen-i|LLM-as-Judge Reliability: The Cohen's Kappa Every Production Eval Needs — Genαi]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]
