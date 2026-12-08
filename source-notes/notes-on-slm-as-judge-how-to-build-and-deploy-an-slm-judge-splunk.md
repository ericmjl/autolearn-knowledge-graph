---
type: "source-note"
title: "Notes on: SLM-as-Judge: How to Build and Deploy an SLM Judge | Splunk"
raw: "slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk"
url: "https://www.splunk.com/en_us/blog/learn/build-slm-judge.html"
created_at: "2026-12-08T21:05:02Z"
updated_at: "2026-12-08T21:05:02Z"
---

# Notes on: SLM-as-Judge: How to Build and Deploy an SLM Judge | Splunk

- Source: [[slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk]]
- Link: <https://www.splunk.com/en_us/blog/learn/build-slm-judge.html>

## What it says

According to Splunk, building a purpose-built SLM judge is a four-stage job that trades generalization for speed and cost: SME-labeled test data, LoRA fine-tuning, validation against production traffic, then a systems-engineered serving path. The article covers where SLM judges already exist, how the build stages fit together, and where the pattern breaks: domain shift that stays invisible until deployment, confidence miscalibration, and catastrophic forgetting on retraining. The answer it lands on is a hybrid: the SLM handles the known distribution at scale, and the LLM stays behind it for everything outside that envelope.

## Claims drawn from this source

- **An 8B judge can match or beat a frontier model on a narrow question.** Llama Guard 3 (8B) outperforms GPT-4 on safety classification with much lower false positive rates; the Splunk 3B evaluator scores F1 0.95 on context adherence against GPT-4.1's 0.96 at roughly 80x lower cost, and the Agent Observability docs put it at $0.02 per million tokens, about 125x cheaper than GPT-4o, with F1 0.95 against GPT-4o's 0.94 at 152ms against 3,200ms.
- **The test set comes before training data.** The build targets 300-500 SME-labeled test examples, at least 100 of each class, then 1,000-10,000 training examples balanced roughly 50/50 even if production is skewed; LLM-generated synthetic examples expand 1,000 manual labels to 10,000 only with expert verification.
- **A production F1 gap above 3-5% means the training data does not represent production.** Hold out 500+ SME-labeled examples from real production traffic; if production F1 differs from test F1 by more than 3-5%, the training set is unrepresentative. A fine-tuned evaluator lands within five F1 points of the judge it learned from on 300-500 labeled test samples.
- **Predictions at 80% confidence should be right 80% of the time.** Calibration is checked alongside F1 in validation: high confidence on wrong predictions is worse than none.
- **Shadow mode with a disagreement audit is the pre-authoritative gate.** Route all traffic through the new SLM while the existing system stays authoritative, and investigate every disagreement; shadow mode reveals edge cases no test set captures.
- **Serving is systems engineering; request-aware load balancing matters more than teams expect.** Naive round-robin wastes 40-60% of GPU capacity when inference time varies with input size; batching 8-32 requests triples throughput for async monitoring.
- **The pattern: SLMs handle the known distribution, LLMs catch what falls outside it.** Unknown language routes to a multilingual LLM via a language classifier, long context beyond the 2,048-4,096 token training window triggers truncation or escalation, format mismatch is caught by template validation, and novel failures are caught by confidence thresholding with low-confidence cases escalated to the LLM.
- **Models drift, so retraining must be automated and guarded against regression.** Accuracy on historical data does not predict accuracy on future traffic; retraining improves new cases while regressing working ones (catastrophic forgetting), so regression tests are required; and the deployment must decide before launch what happens when it fails, falling back to LLM evaluation, rule-based heuristics, or traffic through with monitoring.
