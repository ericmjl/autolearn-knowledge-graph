---
type: "evergreen"
title: "Escalation bands re-derive from stored decisions and the escalate share"
created_at: "2026-12-17T01:13:55Z"
updated_at: "2026-12-17T01:13:55Z"
inputs: ["notes-on-confidence-routing-milliseconds-ai-documentation", "escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps"]
provenance_urls: ["https://docs.milliseconds.ai/patterns/confidence-routing", "https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/", "https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How should a confidence-based router's escalation band be re-derived when underlying models improve, without a human reading every shift?"]
---

# Escalation bands re-derive from stored decisions and the escalate share

Agent synthesis

Escalation bands re-derive from stored probability, confidence, and the chosen band, not from a re-trained classifier. The mechanism is record-and-watch: the four bands are starting points, not measurements, and a threshold belongs to the action. [[notes-on-confidence-routing-milliseconds-ai-documentation|The confidence-routing documentation]] uses that frame, and every request stores probability, confidence, and the chosen band while the team watches the escalate share in Monitoring.

Confidence is 1 minus normalized entropy, so a clear winner reads as 1 and a flat distribution reads as 0. One classify call over three texts: two results land in act, while a third scores 0.632 for the winner with 0.364 for billing, and its confidence of 0.378 routes that result to escalate. The rate call returns level as argmax and can flip on a 0.001 gap, so the router scores and then gates with confidence.

The record turns re-derivation into a monitoring step, not a nightly re-train. A rise in escalate share flags the moved input; a wrong auto-action that costs more raises the act band, and a review queue that grows faster than people clear it lowers the review band. One number moves at a time.

According to [[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|the escalation evergreen]], the band is a live setting re-derived whenever the model or traffic changes, without the instrument that makes the change visible. According to [[notes-on-confidence-routing-milliseconds-ai-documentation|the new source note]], the per-decision record and the escalate-share trend fill that gap. The synthesis: the escalation loop is the policy, the record and the trend are the alarm, and the re-derivation cadence becomes an observable trend instead of a calendar. (see: [[escalation-thresholds-come-from-measured-error-rates-per-score-band|escalation thresholds come from measured error rates per score band]])

Instrument every decision, watch the escalate share, and treat any move past tolerance as a trigger to re-derive one number, not a cue to re-train the classifier.

## Where it comes from

- [[notes-on-confidence-routing-milliseconds-ai-documentation|Confidence routing | milliseconds.ai documentation]]

## What this builds on

- [[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|Escalation on a confidence threshold survives traffic shift and model swaps]]
