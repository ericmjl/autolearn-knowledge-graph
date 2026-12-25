---
type: "evergreen"
title: "Spend ratios and multi-metric alerting, not absolute cost, expose runaway agents"
created_at: "2026-12-25T05:12:53Z"
updated_at: "2026-12-25T05:12:53Z"
inputs: ["notes-on-ai-oncall-what-to-page-on-when-your-system-thinks-tianpan-co", "per-step-spend-signatures-turn-silent-failures-into-visible-anomalies"]
provenance_urls: ["https://tianpan.co/blog/2026/04/17/ai-oncall-alerting-nondeterministic-systems", "https://runcycles.io/blog/ai-agent-silent-failures-why-200-ok-is-the-most-dangerous-response", "https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co"]
refutation_status: "untested"
answers_questions: ["What graph-ingestion defenses stop perturbation-triple poisoning in KG-RAG, and how do you re-check an inference chain before trusting the answer?"]
---

# Spend ratios and multi-metric alerting, not absolute cost, expose runaway agents

Agent synthesis

AI systems fail green: green dashboards, zero errors, and a $47,000 bill. A per-step spend signature is the first ripple, and it needs a ratio-deviation trigger, a second metric, and a hard cap that outlives the pager.

In [[notes-on-ai-oncall-what-to-page-on-when-your-system-thinks-tianpan-co|the AI-oncall source]], the GetOnStack incident is the ratio example: context accumulation grew token usage from 5,000 to 80,000+ tokens per session step, a 16x rise, while the absolute cost still looked unremarkable at the time. Six or more months of threshold tuning separate a quality alert from noise. Multi-metric alerting across response quality, engagement proxies, and session length cuts false positives by roughly 40% versus any single signal. A session on step 47 of an 8-step task is almost certainly in trouble. Alert on the ratio of actual to expected tokens, not on the bill.

In [[per-step-spend-signatures-turn-silent-failures-into-visible-anomalies|the spend-signatures note]], the budget checkpoint records the attempted spend before the action commits. The oncall mechanics complete the chain: alert at 70% of session budget and kill at 100% with the kill enforced below the application layer, so it fires with no human at 2 AM. The pre-execution reservation, the ratio and multi-metric alerts, and the hard cap turn the signature into an action instead of a dashboard row.

Run multi-metric confirmation before paging, reserve spend at the checkpoint, and keep the 100% cap in code the application cannot override. Alert on deviation from expected consumption and never on the bill.

## Where it comes from

- [[notes-on-ai-oncall-what-to-page-on-when-your-system-thinks-tianpan-co|AI Oncall: What to Page On When Your System Thinks - TianPan.co]]

## What this builds on

- [[per-step-spend-signatures-turn-silent-failures-into-visible-anomalies|Per-step spend signatures turn silent failures into visible anomalies]]
