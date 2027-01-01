---
type: "evergreen"
title: "Weighted multi-metric convergence catches silent LLM degradation days before complaints"
created_at: "2027-01-01T04:04:07Z"
updated_at: "2027-01-01T04:04:07Z"
inputs: ["notes-on-why-your-llm-alerting-is-always-two-weeks-late-tianpan-co", "a-weekly-online-eval-refresh-turns-user-drift-into-a-pageable-alert"]
provenance_urls: ["https://tianpan.co/blog/2026/04/20/llm-alerting-two-weeks-late", "https://learnaiengineering.dev/series/llm-evaluation/chapter/online-eval-and-regression", "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["What signals should an online-eval alert actually use to distinguish user drift from model drift before a five-point drop pages someone?"]
---

# Weighted multi-metric convergence catches silent LLM degradation days before complaints

Agent synthesis

Silent LLM degradation hides behind green dashboards: HTTP 200s, 180ms p50, $0.04 per request, while a model loses 23 points of task accuracy over 30 days, and the lag between degradation onset and user complaints averages 14 to 18 days. In [[notes-on-why-your-llm-alerting-is-always-two-weeks-late-tianpan-co|the TianPan alerting source]], token length distribution drift (rolling 7-day baseline, 25-token bins, KL divergence over 0.15) fires about 11 days before complaints at roughly $0.02 per day, embedding cosine drift against a known-stable baseline (below 0.82) catches the same-words-different-meaning failure, and a weighted fusion of four signals (token KL 0.3, embedding 0.4, LLM-as-judge 0.2, refusal-rate change 0.1) reaches about 0.93 AUC with few spurious alerts.

In [[a-weekly-online-eval-refresh-turns-user-drift-into-a-pageable-alert|the online-eval refresh note]], the golden set re-anchors weekly from live traffic and an 8% drop against a baseline of 0.82 on a 1% online sample fires the page. The convergence rule binds the two layers: token KL and schema conformance compute synchronously, embedding drift and LLM-as-judge defer to a background process that keeps latency off the user path, and the alert fires only when two or more independent signals agree, so a single noisy metric cannot page the team on its own.

Each root cause carries a distinct metric signature. Provider-side updates show refusal-rate changes and schema-conformance drops first, in a step function; input distribution shift shows embedding drift first while token length and schema conformance lag by days; retrieval degradation shows faithfulness and entity-extraction accuracy drops while latency, token length, and refusal rates stay stable; prompt regressions show schema, refusal, and structure changes sharply after deploy, with an obvious timestamp correlation. That routing is what separates a pageable drop from a silent sag: the alert must say which failure mode fired, not just that the score fell.

Start with token KL divergence and schema conformance rate as the cheap first layer, add embedding drift and LLM-as-judge once traffic volume makes sampling practical, and re-anchor the golden set on the convergence trip, not on the calendar alone.

## Where it comes from

- [[notes-on-why-your-llm-alerting-is-always-two-weeks-late-tianpan-co|Why Your LLM Alerting Is Always Two Weeks Late - TianPan.co]]

## What this builds on

- [[a-weekly-online-eval-refresh-turns-user-drift-into-a-pageable-alert|A weekly online-eval refresh turns user drift into a pageable alert]]
