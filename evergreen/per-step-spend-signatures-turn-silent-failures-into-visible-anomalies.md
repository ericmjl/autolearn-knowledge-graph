---
type: "evergreen"
title: "Per-step spend signatures turn silent failures into visible anomalies"
created_at: "2026-12-12T10:11:38Z"
updated_at: "2026-12-12T10:11:38Z"
inputs: ["notes-on-ai-agent-silent-failures-in-production", "zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it"]
provenance_urls: ["https://runcycles.io/blog/ai-agent-silent-failures-why-200-ok-is-the-most-dangerous-response", "https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co"]
refutation_status: "untested"
answers_questions: ["What production signals distinguish silent zero-effect success from genuine progress when an agent's output tool never returns a value?"]
---

# Per-step spend signatures turn silent failures into visible anomalies

Agent synthesis

Per-step spend signatures turn silent failures into visible anomalies. A fabricated tool call commits near-zero cost and near-zero latency, a context-loss handoff shows a sudden drop in token usage, and a looping agent shows monotonically rising per-step cost. In [[notes-on-ai-agent-silent-failures-in-production|the Cycles source]], cost works as a proxy for correctness at the checkpoint, because a healthy run has a predictable spend pattern while a failing run does not.

According to [[zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|the zero-effect success note]], token counts and content length trip the failure after the call returns. In [[notes-on-ai-agent-silent-failures-in-production|the Cycles source]], a pre-execution checkpoint evaluates the call against budget and policy, records the actual outcome, and blocks the action when the spend pattern is already wrong. The difference is placement. The tripwire watches the response the agent produced. The checkpoint watches the spend the agent attempted, so a clean 200 with an empty body never reaches the dashboard without the spend anomaly showing.

Two qualifications matter. No single signal is a guaranteed catch: the anomaly detection and alert thresholds still run in observability logic above the reservation ledger, and the aggregate balance alone does not show how many items crossed a handoff. The fix is application-side: record handoff and item identifiers in telemetry, keep the external outcomes, and compare the records at the boundary. The practical sequence is shadow mode, one high-risk workflow first with per-step budgets, and action authority for sensitive operations. Set the checkpoint on the workflows where a wrong answer has real consequences, and keep the ledger row for every call, not only for the ones that fail.

## Where it comes from

- [[notes-on-ai-agent-silent-failures-in-production|AI Agent Silent Failures in Production]]

## What this builds on

- [[zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|Zero-effect success hides behind HTTP 200, so token counts and content length trip it]]
