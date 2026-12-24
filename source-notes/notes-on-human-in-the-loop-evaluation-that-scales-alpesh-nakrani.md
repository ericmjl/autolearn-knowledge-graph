---
type: "source-note"
title: "Notes on: Human-in-the-Loop Evaluation That Scales | Alpesh Nakrani"
raw: "human-in-the-loop-evaluation-that-scales-alpesh-nakrani"
url: "https://alpeshnakrani.com/blog/human-in-the-loop-evaluation/"
created_at: "2026-12-24T17:03:58Z"
updated_at: "2026-12-24T17:03:58Z"
---

# Notes on: Human-in-the-Loop Evaluation That Scales | Alpesh Nakrani

- Source: [[human-in-the-loop-evaluation-that-scales-alpesh-nakrani]]
- Link: <https://alpeshnakrani.com/blog/human-in-the-loop-evaluation/>

## What it says

Alpesh Nakrani argues that human-in-the-loop evaluation scales only when people review the flagged tail, not every output. An automated layer scores each item with a confidence signal and a stakes label, ships the high-confidence low-stakes majority, and routes the low-confidence, high-stakes, and adversarial slice to a human. The piece covers blinding (strip model names, randomize order, withhold the running pass rate), chance-corrected inter-rater agreement (Cohen's kappa, Krippendorff's alpha), reviewer calibration (seeded gold cases, monthly re-blinding, load caps), and the cost arithmetic of reviewing 5% versus 100% of traffic.

## Claims drawn from this source

- **Review the flagged tail, not every output.** The automated layer ships the high-confidence, low-stakes majority and routes only the low-confidence, high-stakes, and adversarial slice to a person.
- **Confidence is a derived signal, not raw token probability.** Derived signals include agreement between an LLM judge run twice, the margin in a pairwise comparison, a retrieval-grounding check, or a small ensemble that disagrees.
- **Routing 6% to humans catches most missed errors.** Priya, on a clinical-summary tool, had her judge flag about 6% of outputs; routing that 6% to two clinicians caught 91% of the errors her old random-sample QA had been missing.
- **Unblinded review overstates preference.** Marcus's unblinded thumbs-up showed 78% of reviewers preferred the new model; the same comparison blinded fell to 51%, a coin flip.
- **Disagreement maps rubric ambiguity, not reviewer error.** When experienced reviewers disagree on a third of the cases, the problem is almost never the people; read the disputed cases, sharpen the criteria, and re-measure.
- **Reviewers need the same calibration discipline as the model.** Seed gold cases into the queue, re-blind monthly, and cap daily load and rotate the panel; automation bias turns a tired reviewer into a rubber stamp.
- **Cost arithmetic separates routable review from full review.** At $90/hr and 4 minutes per review, 10,000 outputs a day at 100% costs about 667 reviewer-hours (north of 80 FTEs); routing 5% costs about 33 reviewer-hours (four or five people).
- **Thresholds drift and need permanent re-tuning.** Set the threshold too loose and confident-wrong outputs ship under a green light; too tight and the bottleneck returns. The loop is an AI observability and monitoring problem, never set-and-forget.
