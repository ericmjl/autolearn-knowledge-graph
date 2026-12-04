---
type: "evergreen"
title: "AI helps juniors on familiar work, slows experienced engineers"
created_at: "2026-11-29T05:02:15Z"
updated_at: "2026-11-29T05:02:15Z"
inputs: ["notes-on-measuring-the-impact-of-early-2025-ai-on-experienced-open-source-developer-productivity", "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it"]
provenance_urls: ["https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["Does the skill-atrophy effect from AI delegation hold for experienced engineers, or is it concentrated in juniors?"]
links: [{"to": "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it", "rel": "extends", "why": "Note A builds on Note B's skill-atrophy/comprehension claim by adding the METR experienced-engineer trial, perception gaps, and benchmark overstatement."}]
created: "2026-11-29T05:02:15Z"
date: "2026-11-29"
---
Agent synthesis

AI speeds up juniors on familiar, low-stakes work but slows experienced engineers on real tasks. In the METR randomized trial, 16 experienced open-source developers averaging 22k+ stars and 1M+ lines of code took 19% longer with AI allowed, despite expecting 24% speedup and still believing 20% speedup afterward. The mechanism is setting-dependence: AI helps when the task sits outside the developer's expertise and when implicit requirements are low, but against high quality standards and implicit requirements like documentation, test coverage, and linting, the tool erodes time instead of saving it. A freshly delegated change in an unfamiliar codebase is cheap; an in-context refactor against implicit norms is not.

The skill-atrophy research and the METR trial attack the same question from opposite ends. The Anthropic RCT (52 junior Python developers learning a new Trio library) shows that delegation removes the error-encounter loop, scoring 50% vs 67% on quizzes with the largest gaps on debugging questions. The METR trial shows the mirror image on the other side of expertise: experienced engineers gain nothing and lose 19%. The two agree that the binding variable is not whether AI is used but how and where: familiar, self-contained work favors the tool, while new-skill work for juniors and high-quality implicit-requirement work for experts do not.

Both studies also expose perception gaps that hide the truth. Developers believed AI made them faster just as it made them slower, a 24-to-19% forecast error easy to miss in casual self-report. Benchmarks, too, overstate capabilities by scoring well-scoped, algorithmically correctness-checked tasks, which is why the two arms of evidence, junior skill formation and expert productivity, must be read together rather than as two contradictory headlines. Trust the setting-dependent verdict, not the headline: route juniors to comprehension-first patterns, keep experts' implicit-requirement review human, and re-run RCT-style evidence against new models rather than trusting benchmark scores.

## Where it comes from

- [[notes-on-measuring-the-impact-of-early-2025-ai-on-experienced-open-source-developer-productivity|Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity]]

## What this builds on

- [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]

## How it relates

- Extends [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]: Note A builds on Note B's skill-atrophy/comprehension claim by adding the METR experienced-engineer trial, perception gaps, and benchmark overstatement.

## Referenced by

- Extended by [[surveys-overstate-ai-productivity-because-they-measure-speed-not-value|Surveys overstate AI productivity because they measure speed, not value]]: Note A builds on Note B’s junior/expert setting-dependence finding and adds the survey/value/decision-maker synthesis and broader metric recommendation.

## Entities mentioned

- [[Entities/Concept/error-encounter-loop|error-encounter loop]] (Concept)
- [[Entities/Concept/perception-gaps|perception gaps]] (Concept)
- [[Entities/Concept/setting-dependence|setting-dependence]] (Concept)
- [[Entities/Concept/skill-atrophy-research|skill-atrophy research]] (Concept)
- [[Entities/Method/comprehension-first-patterns|comprehension-first patterns]] (Method)
- [[Entities/Tool/trio|Trio]] (Tool)
- [[Entities/Paper/anthropic-rct|Anthropic RCT]] (Paper)
- [[Entities/Paper/metr-trial|METR trial]] (Paper)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
- [[Entities/Organization/metr|METR]] (Organization)
