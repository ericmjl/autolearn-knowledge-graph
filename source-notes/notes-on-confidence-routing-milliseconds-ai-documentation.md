---
type: "source-note"
title: "Notes on: Confidence routing | milliseconds.ai documentation"
raw: "confidence-routing-milliseconds-ai-documentation"
url: "https://docs.milliseconds.ai/patterns/confidence-routing"
created_at: "2026-12-17T01:01:55Z"
updated_at: "2026-12-17T01:01:55Z"
---

# Notes on: Confidence routing | milliseconds.ai documentation

- Source: [[confidence-routing-milliseconds-ai-documentation]]
- Link: <https://docs.milliseconds.ai/patterns/confidence-routing>

## What it says

The milliseconds.ai confidence-routing documentation describes a two-axis routing pattern: the label says what to do, and confidence says who does it. A single router function applies ordered bands with the first match winning, and the bands are treated as starting points, not measurements. Confidence is derived as 1 minus normalized entropy over the scores, so it is 1 for a clear winner and 0 for a flat distribution. The page spells out a concrete record-keeping requirement (store probability, confidence, and the chosen band with every decision) and a monitoring rule (a rise in the escalate share means the inputs changed), and it instructs moving one number at a time: raise act when a wrong auto-action costs more, lower review when the queue grows faster than people clear it.

## Claims drawn from this source

- **Confidence is the second routing axis.** The label says what to do; the confidence says who does it. Most systems use only the label axis.
- **Confidence is 1 minus normalized entropy.** It is 1 for one clear winner and 0 for a flat distribution. Only classify and rate return it.
- **Bands run in order, first match wins.** The four bands are starting points, not measurements, and a threshold belongs to the action.
- **Log probability, confidence, and band per decision.** You cannot tune without that record.
- **Rising escalate share means the inputs changed.** Watch the escalate share in Monitoring; a rise means the inputs changed.
- **Move one number at a time.** Raise act when a wrong auto-action costs more. Lower review when the queue grows faster than people clear it.
- **Rate can flip on 0.001.** rate returns level as argmax, so it can flip on a 0.001 gap; route on score and gate with confidence instead.
