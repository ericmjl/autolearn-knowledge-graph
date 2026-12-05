---
type: "source-note"
title: "Notes on: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity"
raw: "measuring-the-impact-of-early-2025-ai-on-experienced-open-source-developer-productivity"
url: "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
created_at: "2026-11-29T05:01:31Z"
updated_at: "2026-11-29T05:01:31Z"
created: "2026-11-29T05:01:31Z"
date: "2026-11-29"
---
- Archived full text: [[measuring-the-impact-of-early-2025-ai-on-experienced-open-source-developer-productivity|Full archived text, with credits]]
- Link: <https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/>

## What it says

METR ran a randomized controlled trial of 16 experienced open-source developers (repositories averaging 22k+ stars and 1M+ lines of code, worked on for multiple years) with 246 real issues assigned randomly to allow or disallow AI. Developers took 19% longer with AI allowed (primarily Cursor Pro with Claude 3.5/3.7 Sonnet), despite expecting 24% speedup and still believing 20% speedup after the fact. Five factors likely contribute, including high-quality-standard and implicit-requirement settings. Benchmarks overestimate capabilities (scoped algorithmic tasks), self-reports are inaccurate and overoptimistic, and the setting may understate learning effects that appear after hundreds of hours of tool use.

## Claims drawn from this source

- **Experienced developers take 19% longer with AI allowed.** In the RCT, developers take 19% longer to complete issues when AI tools are allowed (246 real issues, averaging two hours each, developers averaging 22k+ stars and 1M+ lines of code).
- **Perceived and actual speedup diverge sharply.** Developers expected AI to speed them up by 24% before the study, and after experiencing the slowdown they still believed AI had sped them up by 20%.
- **Experimental artifacts are ruled out.** Developers used frontier models, complied with treatment assignment, did not drop issues differentially by condition, and submitted similar quality PRs with and without AI.
- **Five factors likely contribute to the slowdown.** Among the 20 potential factors investigated, five likely contribute; the slowdown persists across outcome measures, estimator methodologies, and subsets.
- **The slowdown is most relevant in high-quality-standard, implicit-requirement settings.** METR suggests AI capabilities may be comparatively lower in settings with very high quality standards, or with many implicit requirements such as documentation, testing coverage, or linting/formatting that take humans substantial time to learn.
- **Benchmarks and anecdotal reports are both misleading.** Benchmarks sacrifice realism for scale and overestimate capabilities on well-scoped, algorithmically scorable tasks; self-reports/estimates of speed-up can be very inaccurate and overoptimistic.
- **Learning effects beyond the study window remain possible.** Strong learning effects for AI tools like Cursor may only appear after several hundred hours of usage; the developers typically used Cursor for only a few dozen hours before and during the study.
- **AI may still be useful in other settings.** METR notes AI tools could be useful for less experienced developers, or for developers working in an unfamiliar codebase.

## Entities mentioned

- [[Entities/Concept/benchmarks|Benchmarks]] (Concept)
- [[Entities/Concept/high-quality-standard-settings|high-quality-standard settings]] (Concept)
- [[Entities/Concept/learning-effects|learning effects]] (Concept)
- [[Entities/Concept/self-reports|self-reports]] (Concept)
- [[Entities/Method/randomized-controlled-trial|randomized controlled trial]] (Method)
- [[Entities/Tool/claude-3.5-3.7-sonnet|Claude 3.5/3.7 Sonnet]] (Tool)
- [[Entities/Tool/cursor-pro|Cursor Pro]] (Tool)
- [[Entities/Dataset/246-real-issues|246 real issues]] (Dataset)
- [[Entities/Organization/metr|METR]] (Organization)
