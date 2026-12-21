---
type: "evergreen"
title: "A judge survives a ranking only after controlled order-swap, length-match, and identity mask"
created_at: "2026-12-21T14:13:19Z"
updated_at: "2026-12-21T14:13:19Z"
inputs: ["notes-on-llm-as-a-judge-bias-and-the-tests-that-catch-it-latenteval", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://latenteval.ai/research/llm-as-a-judge-bias", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How can a deployed independent judge be kept from inheriting the Q&A call's framing and authorship signal?"]
---

# A judge survives a ranking only after controlled order-swap, length-match, and identity mask

Agent synthesis

A judge that scores 85% on the average can still misorder the close pairs a ranking turns on, so a pairwise judgment should survive an order swap, and on close pairs a length match and an identity mask, before it is allowed to gate anything.

In [[notes-on-llm-as-a-judge-bias-and-the-tests-that-catch-it-latenteval|the bias-corrections source]], the 85% agreement figure averages lopsided easy pairs where the stronger answer wins regardless of order; systematic bias concentrates on the close pairs that decide the leaderboard. Style formatting is the largest measured bias, 0.10 to 0.76 across models, above position bias for every judge, so a plain-versus-formatted pass is mandatory. Position bias is the cheapest test to run: show the judge the same pair in both orders and keep only the verdicts that hold both ways. Length-control after the fact is the correction with the strongest published backing, lifting Spearman correlation with LMSYS Chatbot Arena from 0.94 to 0.98.

Self-preference is the bias at the center of [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|the self-label note]]: the judge's own label and the label of the answer's originator, not the quality of the text, decide what the judge likes. According to [[notes-on-llm-as-a-judge-bias-and-the-tests-that-catch-it-latenteval|the corrections source]], GPT-4 rated its own answers 10% higher and Claude-v1 25% higher, a magnitude too uncertain to settle an argument. The correction runs by design rather than by magnitude: strip provenance from the candidates, prefer a judge from a different family than the systems under test, hold the Q&A call and the grading call apart, and use a jury of different-family judges so no single model's self-preference decides the outcome.

The missing piece is a reporting rule. Bias is systematic, so more runs only estimate it more precisely; a controlled perturbation is what removes it. A corrected ranking should be reported with a bootstrap interval over items and runs, and pairs where the corrected and uncorrected verdicts disagree should route to a tie, a jury, or a human, not silently stand. The profile drifts too, so a calibration that passed once must be re-run when the judge model changes. A judge either survives the swap, the length match, and the mask, or it does not earn the comparison; anything that moves goes to a pricier instrument.

## Where it comes from

- [[notes-on-llm-as-a-judge-bias-and-the-tests-that-catch-it-latenteval|LLM-as-a-judge bias, and the tests that catch it | LatentEval]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]
