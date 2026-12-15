---
type: "source-note"
title: "Notes on: Kappa thresholds for LLM judges, and who published each one | LatentEval"
raw: "kappa-thresholds-for-llm-judges-and-who-published-each-one-latenteval"
url: "https://latenteval.ai/research/kappa-thresholds-for-llm-judges"
created_at: "2026-12-15T08:03:10Z"
updated_at: "2026-12-15T08:03:10Z"
---

# Notes on: Kappa thresholds for LLM judges, and who published each one | LatentEval

- Source: [[kappa-thresholds-for-llm-judges-and-who-published-each-one-latenteval]]
- Link: <https://latenteval.ai/research/kappa-thresholds-for-llm-judges>

## What it says

The page surveys five published kappa bands from four sources (Landis and Koch 1977, McHugh 2012, AWS sample-GEDD, Future AGI inter-annotator and judge-to-human) that disagree about what the same number is worth. No standard kappa pass line exists: conventions written for two-human Cohen's kappa do not transfer to judge-vs-human Gwet's AC1 or Fleiss' kappa, no band is published below 0.6 by Future AGI, and the spread of recalibration cadences runs weekly to quarterly. Prevalence, task ambiguity, and the cost of a wrong call all shift what a band means, so the honest reading is a range plus a recorded decision, not one magic number.

## Claims drawn from this source

- **No published kappa mapping is a standard.** Five published bands from four sources exist, and they disagree on the same number; the page prints all five with the author, the date read, and the coefficient each was written for rather than averaging them into a house cutoff.
- **A band for Cohen's kappa does not transfer to Gwet's AC1 or Fleiss' kappa.** The same number gets different readings per coefficient: 0.65 reads substantial on Landis and Koch but moderate on McHugh 2012, and the AWS lookup refuses to lend its Cohen's-kappa wording to a coefficient its author never tested.
- **The same dataset yields two coefficients and two verdicts.** An annotation study reports 95.05 percent raw agreement with Cohen's kappa 0.495 and Gwet's AC1 0.945; Landis and Koch reads the kappa moderate and the AC1 almost perfect while AWS reads the kappa usable and refuses the AC1.
- **A judge that agrees with nothing.** A widely cited worked case has 100 outputs, 95 safe, 90 percent raw agreement, and chance agreement of 90.5 percent, so kappa lands near negative 0.05; Landis and Koch calls it poor, AWS calls it an inverted rubric to fix immediately, and McHugh returns nothing because its scale starts at zero.
- **Recalibration cadence spreads from weekly to quarterly.** Three vendors publish a cadence that none of them agrees with: weekly canary to quarterly full cycle, with five of nine sources stating a sample size, four leaving it unstated, three firing on an event instead of a date, Galileo adding a red-flag signal, and AWS naming a 60-90 day schedule.
- **Bands are unreadable across label mixes.** When one label takes almost every rating, chance agreement climbs and kappa falls for reasons unrelated to the raters, so two equally good panels can land two bands apart.
- **Rubric ambiguity caps agreement.** A rubric that genuinely admits two defensible answers puts a ceiling on agreement no rater training lifts, so a low band on an ambiguous task is a finding about the instructions rather than the judge.
- **Bands cannot know the cost of a wrong call.** A band that reads acceptable for low-stakes automation is written for low-stakes automation and stops being a reading once the judge gates something expensive, so the judgment must be recorded with the threshold, not inherited.
