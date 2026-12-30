---
type: "evergreen"
title: "Span-level output validation turns silent failures into visible anomalies"
created_at: "2026-12-30T19:05:34Z"
updated_at: "2026-12-30T19:05:34Z"
inputs: ["notes-on-how-to-detect-silent-failures-in-ai-agent-responses", "zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it"]
provenance_urls: ["https://prefactor.tech/blog/detecting-silent-failures-in-agent-responses", "https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co"]
refutation_status: "untested"
answers_questions: ["What are the concrete detection signals for silent zero-effect success, and how does the token-count tripwire work in production harnesses?"]
---

# Span-level output validation turns silent failures into visible anomalies

Agent synthesis

Span-level output validation turns silent failures into visible anomalies that a completed span hides. A span that closes with an empty body is a failure, not a success. On August 22, 2025, Zenodo documented a regression in Claude Opus 4.6 where the model returned zero-byte responses in 900 of 900 test cases: no errors, no refusals, no safety blocks, only empty strings. The span closed, the status stayed 200, and downstream systems received nothing.

In [[notes-on-how-to-detect-silent-failures-in-ai-agent-responses|the new source]], three checks run at each span. Presence asks whether the model returned anything at all. Schema conformance asks whether required fields exist with the right types before the next step runs. Semantic plausibility comes later, via a scoring layer such as a secondary model call or a rule-based check against the task's constraints. A response that passes presence but fails schema still corrupts every downstream step that reads the fields.

An activity schema tells the instrumentation layer when an empty answer is legitimate: an extraction task allows empty only when the target field was absent from the source document, and any other empty response gets flagged for review. Distribution tracking catches what per-span checks miss. A model that once returned populated output for 98% of a prompt class and now returns 60% is regressing even if each empty response is individually explainable, so the score distribution for a task must be compared against a baseline over time, not judged span by span. Silent tool failures run 3% to 15% of the time in production agents, and 73% of enterprise deployments see reliability failures within their first year.

According to [[zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|the zero-effect note]], token counts and content length trip on HTTP 200 success. Span-level output validation extends that from the count to the content, checking what was produced rather than what the log line says. The two together close the blind spot where the agent reports success and processes nothing (see: [[zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|token counts and content length trip silent success]]).

Pick one business-critical task, add presence and schema checks to its output spans this week, and compare the score distribution against a baseline over 48 hours.

## Where it comes from

- [[notes-on-how-to-detect-silent-failures-in-ai-agent-responses|How to detect silent failures in AI agent responses]]

## What this builds on

- [[zero-effect-success-hides-behind-http-200-so-token-counts-and-content-length-trip-it|Zero-effect success hides behind HTTP 200, so token counts and content length trip it]]
