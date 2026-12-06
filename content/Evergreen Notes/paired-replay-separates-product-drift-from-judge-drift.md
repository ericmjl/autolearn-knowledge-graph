---
type: "evergreen"
title: "Paired replay separates product drift from judge drift"
created_at: "2026-12-06T11:03:08Z"
updated_at: "2026-12-06T11:03:08Z"
inputs: ["notes-on-ai-evaluation-drift", "frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see"]
provenance_urls: ["https://www.systemdesigner.net/genai/ai-evaluation-drift", "https://arize.com/glossary/evaluation-drift/", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What does a judge-drift re-calibration loop look like in practice: cadence, cost, and rollback?"]
created: "2026-12-06T11:03:08Z"
date: "2026-12-06"
---
Agent synthesis

Product drift and judge drift share one symptom, a moved score, but they need different fixes. A five-point drop can come from a changed prompt or tool, a changed evaluator, a changed traffic mix, or a broken measurement path, and treating each as model drift sends the team to the wrong remedy. The fix is paired comparison, not a bigger dashboard: replay identical outputs through frozen and current judges to detect evaluator movement on stable anchors, score baseline and candidate with one frozen judge to isolate application behavior, and reweight or match traffic slices to estimate the effect of population mix. Only then can a release act on the signal.

The mechanism needs versioned evidence at four steps: observe the top-line delta, replay the same outputs through both judges, score baseline and candidate with one frozen judge, then reweight or match the traffic slices and inspect versioned traces before choosing a rollback target. Each step holds one source of change still while another moves. The evidence chain stores five identity-carrying stores (golden and holdout sets, production samples, evaluation runs, change ledgers, decision logs), so a score change can be tied back to the right versioned input before the team responds.

Sampling design changes what the verdict means. Random sampling reflects volume; stratified and risk-weighted sampling spends evidence on protected slices, and sparse evidence in a rare slice should cap exposure, not convert uncertainty into approval. Slice metrics must be reported directly or with sampling weights, never blended into a natural production average. The release gate then runs on a fixed cadence: stable golden and hidden holdout sets against the candidate and known-good baseline, slices compared with counts and uncertainty, a frozen judge for product comparison and stable anchors for judge calibration, and the old judge preserved for paired replay. Sparse evidence pauses expansion; a high-impact, attributable failure rolls back.

The combination the inputs do not state alone is operating drift as a bounded release control rather than a dashboard: replay movement, hold the paired comparison, cap exposure on sparse slices, and add validated failures to a new regression-set version while preserving the hidden holdout (see: frozen replay and falling human agreement catch judge drift the score cannot see). Run stable anchors against both judges on every behavior-changing release, gate exposure on slice counts and uncertainty, and never treat an unreplayed score delta as proof of a product regression.

## Where it comes from

- [[notes-on-ai-evaluation-drift|AI Evaluation Drift]]

## What this builds on

- [[frozen-replay-and-falling-human-agreement-catch-judge-drift-the-score-cannot-see|Frozen replay and falling human agreement catch judge drift the score cannot see]]

## Entities mentioned

- [[Entities/Concept/ai-evaluation-drift|AI Evaluation Drift]] (Concept)
