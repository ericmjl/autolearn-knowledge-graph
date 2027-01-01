---
type: "evergreen"
title: "Sentence-level grounding judges recalibrate on evidence with a stratified golden set"
created_at: "2027-01-01T07:05:08Z"
updated_at: "2027-01-01T07:05:08Z"
inputs: ["notes-on-llm-as-a-judge-still-drifts-calibrating-automated-rag-evaluation", "local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges"]
provenance_urls: ["https://algorithmine.com/learn/llm-judge-calibration-rag-eval", "https://reliablecontext.com/articles/llm-judge-groundedness-calibration-protocol", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What recalibration cadence does a sentence-level grounding judge follow in production, and which drift events actually force a re-run: material judge or generator changes, or time-since-last-calibration?"]
---

# Sentence-level grounding judges recalibrate on evidence with a stratified golden set

Agent synthesis

Sentence-level grounding judges recalibrate on evidence, not on the calendar, and the drift that matters most is silent bias: a judge can hold near-zero variance while reliably preferring certain answers for the wrong reasons. Variance comes from sampling temperature, prompt ordering, model version, and context length, while position, verbosity, and self-preference bias is deterministic and systematic. In [[notes-on-llm-as-a-judge-still-drifts-calibrating-automated-rag-evaluation|the calibration source]], position bias over-weights the top-ranked retrieved chunk even when a lower-ranked one contradicts it, verbosity bias rewards a padding answer over a terse correct one, and self-preference inflates scores when the same model family generates and grades.

The RAG-specific layer compounds that. Retrieved chunks inject noise, and the judge does surface-level support matching, rewarding answers that sound supported by any passage. Unanswerable queries flip the sign entirely: a hallucinated confident answer can outscore an honest refusal, which rewards exactly the behavior that must be eliminated. The calibration fix starts with a stratified golden set of 100-300 examples, covering straightforward, multi-hop, partial-or-contradictory, unanswerable, and adversarial queries, labeled with a binary pass/fail plus a 1-5 ordinal score, with inter-annotator alpha >= 0.7 on a 20-30 example subset. Discrimination (>= 85% pairwise accuracy) and agreement (Cohen's kappa, Spearman) are measured separately because they fail independently.

The two highest-payoff fixes are explicit refusal criteria and evidence citation: state that an honest refusal is a correct answer when context is insufficient, require the judge to quote the passage supporting its verdict or to state that none exists, then decompose the task, normalize length, and order-swap any pairwise comparison. After every change the full matrix is re-measured, since a fix that improves one slice while degrading another is not a fix. The production guard is version control: pin the judge model string, version the prompt with the application code, run the golden set as a CI gate on every generation-stack, retrieval, or prompt change, and sample production traces monthly to compare judge scores against human labels. The work is two to three days up front and a few hours a month after.

This complements [[local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|the local-calibration evergreen]], which demands per-class bounds, Wilson intervals, and a human-review path before a judge may gate a release: that note sets the bar, while [[notes-on-llm-as-a-judge-still-drifts-calibrating-automated-rag-evaluation|the calibration source]] supplies the cadence and the two RAG-specific failure modes to monitor for. Start with the stratified golden set, measure both channels, fix refusal and evidence citation first, and run the CI gate on every stack change. (see: [[local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|local calibration, not headline accuracy, gates sentence-level grounding judges]])

## Where it comes from

- [[notes-on-llm-as-a-judge-still-drifts-calibrating-automated-rag-evaluation|LLM-as-a-Judge Still Drifts: Calibrating Automated RAG Evaluation]]

## What this builds on

- [[local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]]
