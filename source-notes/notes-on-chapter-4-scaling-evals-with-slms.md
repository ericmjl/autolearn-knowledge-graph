---
type: "source-note"
title: "Notes on: Chapter 4: Scaling Evals with SLMs"
raw: "chapter-4-scaling-evals-with-slms"
url: "https://permi.tech/eval-engineering-book/scaling-evals-with-slms/"
created_at: "2027-01-01T11:02:16Z"
updated_at: "2027-01-01T11:02:16Z"
---

# Notes on: Chapter 4: Scaling Evals with SLMs

- Source: [[chapter-4-scaling-evals-with-slms]]
- Link: <https://permi.tech/eval-engineering-book/scaling-evals-with-slms/>

## What it says

Chapter 4 of an eval-engineering book covers production SLM judges: the cost and latency economics that force the switch from LLM judges, the build and validation discipline, and the operational loop that keeps a deployed judge honest. The chapter's core operational claims are the shadow-mode gate, the held-out production validation set, the 3-5% F1-gap trigger, calibration on the 80% line, continuous distribution-shift monitoring, and automated retraining that fires when metrics degrade.

## Claims drawn from this source

- **SLM judges close the cost and latency gap.** The chapter's fintech example moves from a $30,000/day 94%-accurate LLM judge at 1-3s latency with 1% sampling to a $600/day SLM at 15-150ms with 100% coverage; NVIDIA Research reports 10-30x cost reduction and 5-10% accuracy gains after fine-tuning.
- **Drift is invisible in training-time metrics.** Accuracy on test data does not predict accuracy on future data; training data comes from historical traffic while production evolves through new products, behavior shifts, and emerging edge cases, so continuous monitoring for distribution shift is essential.
- **Held-out production examples are the validation gate.** Hold out 500+ SME-labeled examples from actual production traffic; if production F1 differs from test F1 by more than 3-5%, the training data does not represent production.
- **Calibration is checked on the 80% line.** Predictions outputting 80% confidence should be correct 80% of the time; a high-confidence wrong prediction is dangerous.
- **Shadow mode runs all traffic before anything goes authoritative.** Route all traffic through the new SLM while keeping the existing system authoritative, compare outputs, and investigate every disagreement; shadow mode reveals production edge cases no test set captures.
- **Retraining fires on degraded metrics, not a calendar.** Automated pipelines monitor performance, trigger retraining when metrics degrade, validate new models, and deploy safely; manual retraining is error-prone and often neglected.
- **Retraining regresses old working cases.** Retraining on new data causes the model to forget previously learned patterns, so comprehensive regression tests are maintained.
- **Failure modes each get a named detector and fallback.** Unknown languages get a language-detection classifier routed to a multilingual LLM, long contexts (over 2,048-4,096 tokens) get a token-count check with truncation or escalation, format mismatches get template validation, and novel failures get confidence thresholding that escalates low-confidence cases to the LLM.
