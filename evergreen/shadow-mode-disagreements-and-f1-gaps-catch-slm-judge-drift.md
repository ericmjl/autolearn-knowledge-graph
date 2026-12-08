---
type: "evergreen"
title: "Shadow-mode disagreements and F1 gaps catch SLM judge drift"
created_at: "2026-12-08T21:14:03Z"
updated_at: "2026-12-08T21:14:03Z"
inputs: ["notes-on-slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk", "purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria"]
provenance_urls: ["https://www.splunk.com/en_us/blog/learn/build-slm-judge.html", "https://www.splunk.com/en_us/blog/learn/llm-judges-vs-slm-judges.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What monitoring signal detects when a purpose-built SLM judge drifts out of its trained envelope, and does the LLM have to stay in the loop continuously or can it be sampled?"]
---

# Shadow-mode disagreements and F1 gaps catch SLM judge drift

Agent synthesis

Purpose-built SLM judges drift out of their trained envelope quietly, so the signal that catches it is a shadow-mode disagreement audit plus an F1-gap check on held-out real traffic, not a fixed re-training schedule. That is the pattern in [[notes-on-slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk|the new source note]]: accuracy on historical training data does not predict accuracy on future traffic, so the trained envelope is a dated claim, not a property of the model. Shadow mode routes all traffic through the new SLM while the incumbent stays authoritative, and every disagreement gets investigated before anything goes authoritative; the audit reveals edge cases no test set captures.

Hold out 500+ SME-labeled examples from real production traffic. A production F1 gap above 3-5% means the training data stopped representing production. Calibration gets checked on the same line: predictions at 80% confidence should be right 80% of the time, because high-confidence wrong predictions are worse than none. Low-confidence cases escalate to the LLM, the same pattern [[notes-on-slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk|the new source note]] reports for every out-of-envelope failure: unknown languages route to a multilingual LLM, conversations beyond the 2,048-4,096 token training window get truncated or escalated, prompt-format mismatches get caught by template validation, and novel failure modes get caught by confidence thresholding. The pattern is the SLM handles the known distribution and the LLM catches what falls outside it.

According to [[purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|the sampled SLM-judge note]], the decision rule is volume above 10K judgments per day plus criteria stable for 2+ months, with LLM escalation as the hybrid fallback. According to [[notes-on-slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk|the new source note]], the operational half of that rule: a 300-500 SME-labeled test set, 1,000-10,000 balanced training examples, shadow mode before anything is authoritative, request-aware load balancing instead of naive round-robin that wastes 40-60% of GPU capacity, and an explicit failure fallback of LLM evaluation, rule-based heuristics, or traffic through with monitoring. The decision rule never says what fires the check; [[notes-on-slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk|the build guide]] never says what keeps the judge honest after launch. What the combination adds is the loop: shadow mode and the F1-gap test make drift visible, confidence thresholding makes the escape automatic, and regression tests keep retraining from regressing the working cases. The LLM does not have to run continuously; it sits behind the threshold and the audit.

Run shadow mode before any SLM goes authoritative, keep 500+ SME-labeled real-traffic examples held out for the F1-gap check, check calibration on the 80% line, and let the LLM take over only where the signal points.

## Where it comes from

- [[notes-on-slm-as-judge-how-to-build-and-deploy-an-slm-judge-splunk|SLM-as-Judge: How to Build and Deploy an SLM Judge | Splunk]]

## What this builds on

- [[purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]]
