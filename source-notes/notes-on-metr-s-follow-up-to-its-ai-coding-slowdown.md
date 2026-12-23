---
type: "source-note"
title: "Notes on: METR's follow-up to its AI coding slowdown…"
raw: "metr-s-follow-up-to-its-ai-coding-slowdown"
url: "https://deniz.in/metr-s-follow-up-to-its-ai-coding-slowdown-study-faltered-when-developers-refuse"
created_at: "2026-12-23T18:03:57Z"
updated_at: "2026-12-23T18:03:57Z"
---

# Notes on: METR's follow-up to its AI coding slowdown…

- Source: [[metr-s-follow-up-to-its-ai-coding-slowdown]]
- Link: <https://deniz.in/metr-s-follow-up-to-its-ai-coding-slowdown-study-faltered-when-developers-refuse>

## What it says

The dev.to post by Deniz Genc reports that METR's February 2026 follow-up to its 2025 AI coding slowdown trial produced a dataset the lab itself called unreliable: developers refused to join and withheld tasks rather than work unassisted, pay dropped from $150 to $50 an hour, and parallel-agent workflows blurred per-task timing. The follow-up still produced weak, zero-crossing estimates, and the post argues the failed replication itself is the finding - stopwatch-style measurement is eroding as AI becomes embedded, and outcome-level tracking (merged, dropped and reverted PRs) is closer to honest evidence.

## Claims drawn from this source

- **The original 2025 trial: 16 experienced maintainers, $150/hour, 246 real issues, tasks took 19% longer with AI (95% CI +2% to +39%), after which participants still believed AI saved ~20%.** In early 2025, METR recruited 16 experienced open-source maintainers, paid them $150 an hour, and had them resolve 246 real issues in large repositories; when AI was permitted, tasks took 19% longer, with a confidence interval between +2% and +39%, and participants had predicted a 24% speedup before the study and still believed AI had made them roughly 20% faster after it ended.
- **The follow-up lost its no-AI control group.** The second experiment began in August 2025 at a larger scale - 57 developers, 143 repositories and more than 800 tasks - and METR published its findings in February 2026, concluding its own dataset could not reliably estimate the current productivity effect of AI coding tools.
- **Recruitment failure: 30-50% of participants withheld tasks rather than complete them unassisted.** METR reported a sharp rise in developers declining to take part specifically because they did not want to work without AI, and among those who did join, between 30% and 50% said they were withholding tasks they preferred not to do unassisted; METR believes both effects push its estimates toward understating AI's benefit.
- **Pay drop introduced a selection effect.** Pay dropped from $150 to $50 an hour, which METR suspects introduced an additional selection effect.
- **Parallel-agent workflows make per-task timing ambiguous.** Developers who run several AI agents at once made per-task timing difficult to interpret, since it is unclear how to clock a task delegated to a background agent.
- **Follow-up estimates lean the other way but cross zero.** Returning developers showed a speedup of -18% with a confidence interval from -38% to +9%; newly recruited developers showed -4% with an interval from -15% to +9%; on METR's scale a negative figure means tasks took less time with AI, so both results lean opposite to the 2025 finding, though both intervals cross zero.
- **Self-reported gains are unreliable and the skepticism is concentrated in METR staff.** A survey run February to April 2026 over 349 technical workers (87 software engineers) reported a median 3x speed gain and a 1.4x to 2x median gain in the value of their work, with a median salary-sacrifice figure of 29%; participants in the 2025 trial had overestimated AI's effect on task time by about 40 percentage points on average.
- **Outcome-level tracking may outlast stopwatch measurement.** The post argues that the failed replication matters more than any single estimate; a randomized trial needs participants willing to work without the treatment, and that willingness is drying up as AI assistants become embedded; the author suggests teams track outcomes that survive review, such as merged, dropped and reverted pull requests, and notes that as of mid-October 2026 no newer METR trial supersedes either estimate.
