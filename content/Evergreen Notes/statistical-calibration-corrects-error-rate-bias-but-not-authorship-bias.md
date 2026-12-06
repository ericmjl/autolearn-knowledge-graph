---
type: "evergreen"
title: "Statistical calibration corrects error-rate bias but not authorship bias"
created_at: "2026-12-04T02:03:26Z"
updated_at: "2026-12-04T02:03:26Z"
inputs: ["notes-on-how-to-correctly-report-llm-as-a-judge-evaluations", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does self/other-label bias in LLM judges persist after calibration pipelines, and does judge independence hold when outputs are produced by the same underlying model as the judge?"]
links: [{"to": "self-and-other-labels-not-output-quality-drive-llm-judge-bias", "rel": "extends", "why": "Note A builds on Note B's authorship-label mechanism and adds the orthogonal error-rate/calibration channel."}]
created: "2026-12-04T02:03:26Z"
date: "2026-12-04"
---
Agent synthesis

Statistical calibration corrects error-rate bias in LLM judge scores but leaves authorship bias untouched: a judge that marks its own output right still inflates those scores. The two inputs describe two distinct channels. The label-bias note shows that under matched quality and blind evaluation, a judge still inflates self-labeled selections and deflates other-labeled ones, and that an independent judge call is not full protection because the judge's own label alone shifts scores. The calibrated-reporting note shows that the raw score fraction of responses judged correct is biased whenever the judge is imperfect, overestimating low accuracy and underestimating high accuracy, and that the trap closes by estimating the judge's sensitivity and specificity from a human-labeled calibration set and reporting a corrected score with an interval that accounts for both test and calibration uncertainty. The two channels are orthogonal. Calibration targets the average error rate of judging behavior, a property of the judge and the tasks; it has no lever over the authorship cues in the scoring prompt. A pipeline that strips authorship, keeps the judge call separate, and reports calibrated scores with intervals closes both channels at once; one that does either alone leaves the other open. In Chatbot Arena-style reporting the calibrated score tracks the human baseline across models, which is exactly the evidence that error-rate bias is the part calibration fixes, while the matched-quality blind-control evidence is what tells you the authorship channel needs a different fix. Report calibrated scores with intervals, and strip the authorship signal from the judging call, both at the same time.

## Where it comes from

- [[notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|How to Correctly Report LLM-as-a-Judge Evaluations]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]

## How it relates

- Extends [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]: Note A builds on Note B's authorship-label mechanism and adds the orthogonal error-rate/calibration channel.

## Entities mentioned

- [[Entities/Concept/authorship-bias|authorship bias]] (Concept)
- [[Entities/Concept/error-rate-bias|error-rate bias]] (Concept)
- [[Entities/Concept/statistical-calibration|Statistical calibration]] (Concept)
- [[Entities/Dataset/human-labeled-calibration-dataset|human-labeled calibration dataset]] (Dataset)
- [[Entities/Metric/calibrated-score|calibrated score]] (Metric)
- [[Entities/Metric/sensitivity-and-specificity|sensitivity and specificity]] (Metric)
