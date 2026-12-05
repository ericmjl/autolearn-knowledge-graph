---
title: "corrected estimator"
---

The corrected estimator is a Rogan-Gladen-corrected estimate of an LLM judge's sensitivity and specificity from a small human-labeled calibration dataset, reported with confidence intervals.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]] — "prove the corrected estimator stays unbiased under distribution shift between test and calibration data"

## Relations

- contrasts with [[Entities/Method/prediction-powered-inference|prediction-powered inference]] — "prove the corrected estimator stays unbiased under distribution shift between test and calibration data, unlike prediction-powered inference and related alternatives" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- depends on [[Entities/Dataset/calibration-set|calibration set]] — "The judge's sensitivity q1 and specificity q0 are estimated from a calibration set where both the human label and the LLM judgment are observable; with the true values known, the corrected estimator is unbiased" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- evaluated on [[Entities/Dataset/chatbot-arena|Chatbot Arena]] — "on Chatbot Arena, the corrected estimator reduces bias toward zero for six models and improves ranking recovery." ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- improves on [[Entities/Concept/naive-estimator|naive estimator]] — "with the true values known, the corrected estimator is unbiased, and with estimated values it still beats the naive estimator for sufficiently large calibration sets." ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- measured by [[Entities/Metric/bias|bias]] — "the corrected estimator reduces bias toward zero for six models" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])
- measured by [[Entities/Metric/ranking-recovery|ranking recovery]] — "the corrected estimator reduces bias toward zero for six models and improves ranking recovery" ([[Source Notes/notes-on-how-to-correctly-report-llm-as-a-judge-evaluations|Notes on: How to Correctly Report LLM-as-a-Judge Evaluations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
