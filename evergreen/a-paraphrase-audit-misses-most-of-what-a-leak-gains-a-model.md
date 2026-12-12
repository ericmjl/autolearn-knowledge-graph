---
type: "evergreen"
title: "A paraphrase audit misses most of what a leak gains a model"
created_at: "2026-12-12T08:12:26Z"
updated_at: "2026-12-12T08:12:26Z"
inputs: ["notes-on-cleanscore-black-box-benchmark-audits-with-negative-controls-and-sensitivity-bounds", "contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model"]
provenance_urls: ["https://arxiv.org/html/2609.22183", "https://arxiv.org/abs/2607.20911", "https://arxiv.org/html/2606.12344v2", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What audit methods actually verify task-side contamination resistance in rewritten benchmarks, like whether rewritten tasks can still be memorized or replayed?"]
---

# A paraphrase audit misses most of what a leak gains a model

Agent synthesis

A paraphrase audit misses most of what a leak gains a model, so a clean null bounds surface-form inflation, not total contamination.

The mechanism is what a matched-form audit compares. In [[notes-on-cleanscore-black-box-benchmark-audits-with-negative-controls-and-sensitivity-bounds|the new source]], each parent item keeps one public wording and two fresh forms that preserve the numbers, facts and answer, and the audit reports an interval for the public-form advantage rather than a verdict. The registered five-model audit on 200 GSM8K and 200 ARC-Challenge items found no exposure-consistent advantage, with four pairs bounded to about five points at the upper end. The positive controls expose what that null leaves out: four models from four families, each fine-tuned on the public wording of 100 audited items under four seeds, gained 25 points on the leaked wording and 19 points on paraphrases the model never saw, a pooled transferred share of 76% with a 95% interval of 50% to 113%. A paraphrase audit sees only the difference, about six points, and at the top of the interval nothing at all.

The audit wraps that gap in honesty devices. A never-public control bank stands in for the ordinary form gap b, and a sensitivity interval over a transport radius rho separates the exposure-related component from ordinary form mismatch; understating rho collapses coverage, from 0.445 with a radius of zero to 0.9997 when the radius matches the true 0.05 mismatch, and the placebo-label identity checks the scoring pipeline by assigning pseudo-original roles at random. Dual intervals (a conservative bound and a finite-population Wald estimate) carry the sampling noise, with the distribution-free bound primary when fewer than 200 parents are audited.

This is the audit-side mirror image of [[contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|the sampled contamination note]]. That note treats the rewrite as the fix that must be verified before a benchmark launches. [[notes-on-cleanscore-black-box-benchmark-audits-with-negative-controls-and-sensitivity-bounds|The new source]] treats the audit as the instrument that watches a launched benchmark, and its positive controls show the instrument is nearly blind to the effect it is built to catch. Both verdicts must carry their blindness attached, and the released forms should be treated as used by later models.

Measure a paraphrase audit as an interval on surface-form advantage with a sensitivity radius, not as a verdict, and read its null as a statement about wording only. Report the interval, the transport radius, and the share of the effect the audit cannot see, and never quote a null as proof that a model is uncontaminated.

## Where it comes from

- [[notes-on-cleanscore-black-box-benchmark-audits-with-negative-controls-and-sensitivity-bounds|CleanScore: Black-Box Benchmark Audits with Negative Controls and Sensitivity Bounds]]

## What this builds on

- [[contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]]
