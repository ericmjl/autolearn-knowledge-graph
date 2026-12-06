---
type: "source-note"
title: "Notes on: LLM Eval Judge Model Drift Detection: Build a Control System You Can Trust | QASkills.sh"
raw: "llm-eval-judge-model-drift-detection-build-a-control-system-you-can-trust-qaskills-sh"
url: "https://qaskills.sh/blog/llm-eval-judge-model-drift-detection"
created_at: "2026-12-06T18:02:44Z"
updated_at: "2026-12-06T18:02:44Z"
---

# Notes on: LLM Eval Judge Model Drift Detection: Build a Control System You Can Trust | QASkills.sh

- Source: [[llm-eval-judge-model-drift-detection-build-a-control-system-you-can-trust-qaskills-sh]]
- Link: <https://qaskills.sh/blog/llm-eval-judge-model-drift-detection>

## What it says

The guide treats an LLM judge as a test instrument and argues that judge drift must be detected as a change in the instrument, not a change in the score. The method is a frozen, versioned anchor set with human labels, paired runs of the old and candidate judge on identical inputs, label-flip and slice-level agreement measurement, and predeclared promotion gates, with scheduled sentinel runs for provider drift and shadow mode before cutover.

## Claims drawn from this source

- **Judge drift must be isolated as a change in the measuring instrument, not the system under test.** A dashboard score can move because the candidate app, the traffic sample, the judge, the post-processing code, or the rubric changed; a credible drift test freezes everything except the judge dimension under investigation. Without that separation, a team can celebrate an improvement created entirely by a more lenient judge.
- **The anchor set's greatest value comes from boundary cases, not obvious passes.** An anchor set is a frozen, versioned collection of inputs, candidate outputs, context, and adjudicated labels, built from production failures, known-good outputs, synthetic mutations with one controlled defect, and adjudicated judge-human disagreements. Fifty redundant easy passes are less useful than ten carefully reviewed boundary cases.
- **Slice analysis exposes drift that aggregate accuracy hides.** A judge can retain 95 percent overall agreement while becoming unreliable on a small but critical safety slice; after a provider migration, overall agreement can fall only two points while the billing-policy slice drops sharply. Slices are created for language, domain, answer length, safety sensitivity, retrieval quality, and label.
- **Paired comparison of old and candidate judges on identical records is the sensitive measurement.** Both judges are run on the same ordered anchor records, and a label flip rate is computed from old versus new decisions. Flip rate is an alarm, not a verdict: a high flip rate can be beneficial if the judge is being corrected, and a low flip rate can still be dangerous if the few changes are severe false passes.
- **Repeatability must be measured separately from calibration.** A judge may agree with humans on average yet return different labels when asked twice, so repeated trials on anchor records report unanimous rate and per-case label distributions. Repeatability on obvious passes inflates stability; boundary cases carry the signal.
- **Scheduled sentinel runs detect provider drift without a repo change.** A hosted model behind a floating identifier can change even when the repository does not, so a scheduled sentinel job reuses the frozen anchor subset and compares with the accepted baseline, alerting rather than rewriting the baseline automatically.
- **Promotion gates should be multidimensional, not a single global accuracy target.** A candidate judge passes a gate defined before results are inspected: schema validity, no increase in severe false passes on critical cases, overall agreement within declared tolerance, per-slice agreement, repeatability, and cost and latency. A single 90 percent agreement gate invites negotiation and can miss catastrophic behavior in a rare slice.
- **Candidate judges should be shadowed before release decisions change.** After offline calibration passes, the candidate runs in shadow mode on the same stored inputs, never controlling deployment, and paired decisions are compared by day and slice with disagreements sampled for blinded human review. Promotion should be reversible, with the prior judge configuration preserved for rollback.
