---
type: "evergreen"
title: "Production judges drift silently, so detection and recalibration run on evidence"
created_at: "2026-11-25T11:01:49Z"
updated_at: "2026-12-07T07:05:04Z"
inputs: ["notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co", "notes-on-closing-the-loop-production-drift-detection-for-llm-evals", "eval-suites-stay-honest-when-production-failures-feed-back-into-them", "judges-need-recalibration-when-their-model-prompt-or-product-changes"]
provenance_urls: ["https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression", "https://aitechconnect.in/tips/production-drift-detection-llm-evals", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4"]
refutation_status: "mixed"
answers_questions: ["How often should claim-level faithfulness judges be re-validated, and what does the literature say about re-validation cadence?", "How often must a calibrated LLM judge be re-checked in production, and what does the cheapest reliable re-check cadence look like?", "How do teams detect when a production agent's judge prompt or model has drifted, and what should trigger a re-calibration?"]
links: [{"to": "claim-level-judges-need-repeated-re-validation-not-one-time-calibration", "rel": "contradicts", "why": "A explicitly rejects Cohen's kappa for agreement, while B prescribes Cohen's kappa for chance-correction."}]
status: "disputed"
status_reason: "A keeps the gold set stable for regression deltas, while B refreshes the golden set every two to four weeks."
status_at: "2026-12-08T08:41:44Z"
disputed_with: ["a-shadow-set-surfaces-drift-the-green-gold-set-cannot-see"]
---

# Production judges drift silently, so detection and recalibration run on evidence

Agent synthesis

Production judges drift silently, and a launch-time calibration does not survive contact with real traffic. The mechanism is a layered filter: stratified sampling of live traffic scored against a frozen baseline, a statistical test that separates a real regression from sampling noise, and PSI on key input features that flags golden-set coverage aging while scores still look flat. In [[notes-on-closing-the-loop-production-drift-detection-for-llm-evals|the new drift source]], drift happens with zero code changes: a provider can swap the model behind a stable alias, traffic can shift away from the golden set, context rots as the product grows around the model, and a dependency can change under a byte-identical prompt, and the judge that scored fine at launch can drift quietly on all four axes.

According to [[notes-on-closing-the-loop-production-drift-detection-for-llm-evals|the drift source]], re-calibration triggers on evidence, not on the calendar: re-run the judge against the frozen human-labelled calibration set on a schedule and watch Cohen's kappa move, pin and log the judge model's exact snapshot ID with every production score, and refresh the golden set every two to four weeks while pruning at quarterly audits so it does not accumulate dead weight. Stratified sampling over new intents, low-confidence outputs, and recently changed code paths keeps rare failures from hiding inside an aggregate that looks healthy, and the first question to ask after any score shift is whether the judge's own snapshot changed on that date. [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|The sampled eval-loop evergreen]] supplies the complementary half: confirmed production failures promote into the regression suite, and the judge calibration rerun that accompanies changes is what turns the gate into a living instrument rather than a launch-week photograph.

[[judges-need-recalibration-when-their-model-prompt-or-product-changes|The recalibration evergreen]] records the event side: any change in judge model, prompt, or product triggers a fresh human-labeled sample and a re-check, so cadence is a property of the trigger, not of the week. Together the inputs close the loop: PSI and the two-proportion test decide when to look, the frozen calibration set and kappa decide whether the judge itself works, and the two-to-four-week cadence with quarterly pruning keeps the golden set honest. Pin judges by snapshot ID, log the judge snapshot beside every score, and let a falling kappa or a rising PSI fire the re-calibration, not a date on a calendar.

## Where it comes from

- [[notes-on-llm-as-judge-best-practices-in-2026-calibration-bias-and-cost|LLM-as-Judge Best Practices in 2026: Calibration, Bias, and Cost]]
- [[notes-on-llm-as-judge-drift-when-your-evaluator-upgrades-and-all-your-numbers-move-tianpan-co|LLM-as-Judge Drift: When Your Evaluator Upgrades and All Your Numbers Move - TianPan.co]]
- [[notes-on-closing-the-loop-production-drift-detection-for-llm-evals|Closing the Loop: Production Drift Detection for LLM Evals]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]
- [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]]
- [[judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]]

## How it relates

- Contradicts [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]: A explicitly rejects Cohen's kappa for agreement, while B prescribes Cohen's kappa for chance-correction.
