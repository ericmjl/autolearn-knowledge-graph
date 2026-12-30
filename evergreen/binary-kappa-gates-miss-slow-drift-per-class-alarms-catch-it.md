---
type: "evergreen"
title: "Binary kappa gates miss slow drift; per-class alarms catch it"
created_at: "2026-12-30T20:04:51Z"
updated_at: "2026-12-30T20:04:51Z"
inputs: ["notes-on-why-cohen-s-kappa-drifts-week-to-week-and-what-to-do-about-it", "a-weekly-meta-evaluation-gate-with-rotated-different-family-judges-keeps-calibration"]
provenance_urls: ["https://dev.to/maya_andersson_dev/why-cohens-kappa-drifts-week-to-week-and-what-to-do-about-it-2alh", "https://dev.to/gabrielanhaia/a-review-of-100-public-ai-incident-postmortems-here-are-the-6-mistakes-that-keep-showing-up-16b0", "https://selfship.ai/blog/llm-as-a-judge/", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["Does a binary kappa gate on a weekly judge re-calibration miss slow calibration drift between weeks, and what triggers re-check between the weekly gates?"]
---

# Binary kappa gates miss slow drift; per-class alarms catch it

Agent synthesis

Slow calibration drift hides inside a binary kappa gate, and per-class alarms are the fix. Kappa is Po minus Pe over one minus Pe, so it only moves when expected agreement moves, and a judge can drift for weeks while the weekly check passes.

In [[a-weekly-meta-evaluation-gate-with-rotated-different-family-judges-keeps-calibration|the weekly gate note]], the audit runs 200 labeled traces per rubric each week and treats any judge below 0.7 Cohen's kappa as broken. The check reads one pooled number, so it cannot see drift that stays under the threshold between checks.

According to [[notes-on-why-cohen-s-kappa-drifts-week-to-week-and-what-to-do-about-it|the new source]], the usual cause of a kappa move with unchanged labellers is the marginal label mix in the calibration set: a 70/25/5 split versus a 50/40/10 split shifts expected agreement even when the labellers keep the same work. The fix is a rolling 4-week window stratified by time bucket, per-class precision and recall reported next to kappa, and Wilson confidence intervals on per-class precision when the set holds under 100 traces.

A single pooled number catches gross breakage; per-class channels catch the slow drift between weeks. Keep the weekly re-check for breakage, add per-class alarms and the rolling window as the between-week tripwire, and treat kappa as a point estimate only on sets large enough to support one.

## Where it comes from

- [[notes-on-why-cohen-s-kappa-drifts-week-to-week-and-what-to-do-about-it|why Cohen's kappa drifts week to week (and what to do about it)]]

## What this builds on

- [[a-weekly-meta-evaluation-gate-with-rotated-different-family-judges-keeps-calibration|A weekly meta-evaluation gate with rotated different-family judges keeps calibration honest]]
