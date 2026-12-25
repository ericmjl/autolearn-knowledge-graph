---
type: "source-note"
title: "Notes on: Onus: Guilty Until Proven Better — Self-Improving Tool-Using Agents Without Verifiers"
raw: "onus-guilty-until-proven-better-self-improving-tool-using-agents-without-verifiers"
url: "https://arxiv.org/html/2612.21080"
created_at: "2026-12-25T08:03:00Z"
updated_at: "2026-12-25T08:03:00Z"
---

# Notes on: Onus: Guilty Until Proven Better — Self-Improving Tool-Using Agents Without Verifiers

- Source: [[onus-guilty-until-proven-better-self-improving-tool-using-agents-without-verifiers]]
- Link: <https://arxiv.org/html/2612.21080>

## What it says

Onus is a training-free method for frozen-model tool-using agents, where a jury of judges from different vendors reads the agent's runs and proposes package changes from failures at least two judges agree on, but a change is kept only if its test flips fail-to-pass and a pre-registered paired evaluation shows a statistically supported gain on the cases it targets while matched negative controls hold. The authors evaluate it on 126 paired evaluations of 78 package changes to chip-design agent runs: the naive keep-best-scoring rule accepts pure noise in 30% of single-candidate comparisons (58% for the best of eight), while Onus accepts noise in 0.07% (0.81%). Under the uniform re-test, the layout suite shows a proven gain of +34 points (95% CI [+11,+63]), but with each change as the unit no suite is proven; 1 of 12 reported gains with raw data survives the full rule, and 9 of the 12 rest on fewer than six differing pairs, too few for an exact paired test at any effect size.

## Claims drawn from this source

- **Reward proposes, measurement disposes.** A multi-vendor jury of LLM judges reads agent runs and proposes general package changes from failures at least two judges agree on, paired with a test that fails without the change; the change is kept only if its test flips, CI is green, and a pre-registered paired evaluation shows a gain on the staged cases with negative controls holding.
- **Naive keep-the-best accepts noise often.** On 30 raw experiments resampled from the recorded base arm, the naive rule keeps pure noise in 30% of single-candidate comparisons, 51% for best of four, and 58% for best of eight; the Onus rule accepts noise in 0.07%, 0.45% and 0.81% respectively.
- **Interval alone is not conservative.** The interval-only rule cuts false wins to 1.7%, 4.5% and 6.7% at best-of-k (1, 4, 8), but in split-half comparisons a bootstrap lower bound above zero accepts 12% of noise; adding the permutation test drops it to 0.20%.
- **Layout suite is the only pooled proven gain.** Under the uniform rule, a proven gain appears in 1 of 6 suites: layout (+34 points, 95% CI [+11,+63]); with each change as the unit the number is 0, and layout alone (+22.8 mean gain, 5 changes, p=0.0625) cannot reach p<0.025.
- **Few reported gains survive a strict null test.** Of 12 reported gains with raw data, the uniform rule accepts 1 and reads the other 11 as not proven; in 9 of the 12 the gain rests on fewer than six differing pairs, too few for an exact sign-flip test at any effect size (smallest attainable p reaches 2^{-n}).
- **RRSI-style noise tolerance beats Onus at these sample sizes.** Adapting RRSI (a gain must exceed half-split base-arm noise, median 16 points) accepts noise in 0.01%, 0.04% and 0.07% at k=1,4,8 and retains 8 of the 12 reported gains, but it has no control check and is zero when all base repetitions agree.
- **No platform experiment used a prospectively held-out set.** In 51 of the 126 experiments the review text states finding cases were written after the failure was seen; controls and pre-existing cases provide the closest comparison, but none of the platform experiments used a prospectively held-out set.
- **Protocol adherence is loose.** Registration earlier than the run start is shown for only 11 of 126 experiments; 100 record at least one amendment; 38 report a checker or scorer defect; 34 of 78 changes ran more than once.
