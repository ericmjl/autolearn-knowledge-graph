---
type: "source-note"
title: "Notes on: CleanScore: Black-Box Benchmark Audits with Negative Controls and Sensitivity Bounds"
raw: "cleanscore-black-box-benchmark-audits-with-negative-controls-and-sensitivity-bounds"
url: "https://arxiv.org/html/2609.22183"
created_at: "2026-12-12T08:04:53Z"
updated_at: "2026-12-12T08:04:53Z"
---

# Notes on: CleanScore: Black-Box Benchmark Audits with Negative Controls and Sensitivity Bounds

- Source: [[cleanscore-black-box-benchmark-audits-with-negative-controls-and-sensitivity-bounds]]
- Link: <https://arxiv.org/html/2609.22183>

## What it says

CleanScore is a black-box audit of a public benchmark that needs only a correct-or-incorrect answer per form, not training data or weights. Each parent item keeps one public form and two independently written fresh forms with the same numbers, facts and answer, and the audit reports an interval for the public-form advantage instead of a verdict. A never-public control bank supplies the ordinary form gap, wrapped in an explicit transport radius whose understatement collapses coverage, so the conclusion is reported across a grid of radii. A registered run of five open models on 200 GSM8K and 200 ARC-Challenge items finds no exposure-consistent advantage, with four pairs bounded to about five points at the upper end. Registered positive controls show the limit of that null: four models each leaked 100 items gained 25 points on the leaked wording and 19 points on paraphrases they never saw, so a paraphrase audit sees only about six points, and 76% of the effect is invisible to it.

## Claims drawn from this source

- **A matched-form audit uses only scored outputs, not training data or weights.** Each benchmark question becomes a parent item with one public form and two fresh forms that keep the same numbers, facts and answer; the estimator is the difference in mean correctness between public and fresh forms, and needs only a correct-or-incorrect score for each form.
- **The audit reports an interval for the public-form advantage, not a verdict.** The public-form advantage Delta splits into exposure-related part tau and ordinary form gap b; CleanScore estimates Delta with conservative and finite-population intervals side by side, plus a guardrail that makes the distribution-free bound primary when fewer than 200 parents are audited or fewer than 30 have a nonzero gap.
- **A never-public control bank plus a transport radius bounds ordinary form mismatch.** The control bank carries no audited model that can have memorized it, and the sensitivity interval assumes |b_B minus b_C| <= rho over a pre-registered grid of radii; understating rho collapses coverage (0.445 at true mismatch 0.05 with assumed radius 0), and it widens the interval when honest.
- **A registered five-model audit of GSM8K and ARC-Challenge finds no exposure-consistent advantage.** Five open models, 200 sampled parents per benchmark, GSM8K scored from generated text and ARC from option log probabilities, with mechanical checks of answer preservation and option integrity; for four of ten model-benchmark pairs the upper end of the interval is about five points or less and for none is it above 21 points, and two reruns declared before they were run leave the conclusion unchanged.
- **Registered positive controls show a paraphrase audit is blind to most of a leak.** Four models from four families, four seeds each, 100 leaked items each, gained 25 points on the leaked wording over unleaked items and 19 points on paraphrases the model never saw; the pooled transferred share is 76% (95% interval 50% to 113%), so a paraphrase audit sees only about six points of a 25-point leak.
- **The registered claim rule flags far less than the primary interval.** The pre-registered rule requires both the primary interval and the sensitivity interval at rho*=0.02 to exclude zero; it flags a planted ten-point advantage in only 5% to 11% of audits, so a positive result is a much stronger event than a gap inside the interval suggests.
- **On ARC a memorized answer string survives stem-only rewrites intact.** The ARC rewrites keep the four options and the key verbatim, so the blindness there is for a different reason than on GSM8K: a memorized answer string survives the rewrite exactly, and the same positive-control blindness holds.
- **A null bounds surface-form inflation, not total contamination, and a positive result cannot name a developer.** A null from a paraphrase audit bounds surface-form inflation tightly and total contamination much more weakly; a positive result cannot show that a named developer trained on the benchmark, because a model can train on paraphrases and pass the audit; and releasing the forms means those forms should be treated as used.
