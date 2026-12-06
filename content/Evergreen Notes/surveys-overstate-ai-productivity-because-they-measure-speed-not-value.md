---
type: "evergreen"
title: "Surveys overstate AI productivity because they measure speed, not value"
created_at: "2026-12-01T09:02:01Z"
updated_at: "2026-12-01T09:02:01Z"
inputs: ["notes-on-measuring-the-self-reported-impact-of-early-2026-ai-on-technical-worker-productivity", "ai-helps-juniors-on-familiar-work-slows-experienced-engineers"]
provenance_urls: ["https://metr.org/blog/2026-05-11-ai-usage-survey/", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["Does the AI productivity gap for experienced engineers hold for frontier models released after the METR trial, and what interventions close it?"]
links: [{"to": "ai-helps-juniors-on-familiar-work-slows-experienced-engineers", "rel": "extends", "why": "Note A builds on Note B’s junior/expert setting-dependence finding and adds the survey/value/decision-maker synthesis and broader metric recommendation."}]
created: "2026-12-01T09:02:01Z"
date: "2026-12-01"
---
Agent synthesis

Surveys of AI productivity overstate value gains because respondents conflate speed with value and cannot see the counterfactual. METR's 2026 survey of 349 technical workers reports a median 3x self-reported speed change against a median 1.4-2x value change, and even that is optimistic: METR staff report the lowest gains of any subgroup, and qualitative review of the seven responses claiming at least 10x value found the headline numbers overstated. The mechanism is task substitution, where a speed measure captures raw time saved on cheap tasks while value captures what a team or leadership would actually count as worth having, and AI users re-sort their work into tasks that look fast but are not worth the value.

The sampled expert-productivity note shows the same blind spot from the experimental side. Experienced developers in the METR trial took 19% longer with AI allowed, despite expecting 24% speedup, and both junior and expert findings expose a perception gap where people believe AI makes them faster just as it makes them slower. The survey note's skepticism (respondents overestimate AI's effect on time by 40 percentage points on average, per the early-2025 trial) and its recommendation (survey managers and productivity researchers, not individual contributors, and distinguish value from speed) close the loop. Speed questions, asked naively, produce the headline numbers the literature over-relies on; value questions, asked of people who own the decisions, produce a harder but more useful read.

The synthesis point none of the inputs says alone: perceived uplift and realized value diverge in opposite directions across expertise. Juniors on familiar work gain time; experts on implicit-requirement work lose time. And surveys of both report the gains, because the question feels easy to answer. The usable metric is value, asked of decision-makers, validated against experiments rather than self-report. (see: AI helps juniors on familiar work, slows experienced engineers). Before trusting a survey, separate value from speed, ask managers who own the call, and check the largest estimates against public outputs.

## Where it comes from

- [[notes-on-measuring-the-self-reported-impact-of-early-2026-ai-on-technical-worker-productivity|Measuring the Self-Reported Impact of Early-2026 AI on Technical Worker Productivity]]

## What this builds on

- [[ai-helps-juniors-on-familiar-work-slows-experienced-engineers|AI helps juniors on familiar work, slows experienced engineers]]

## How it relates

- Extends [[ai-helps-juniors-on-familiar-work-slows-experienced-engineers|AI helps juniors on familiar work, slows experienced engineers]]: Note A builds on Note B’s junior/expert setting-dependence finding and adds the survey/value/decision-maker synthesis and broader metric recommendation.

## Entities mentioned

- [[Entities/Concept/ai-productivity|AI productivity]] (Concept)
- [[Entities/Concept/perception-gaps|perception gaps]] (Concept)
- [[Entities/Concept/speed|speed]] (Concept)
- [[Entities/Concept/task-substitution|task substitution]] (Concept)
- [[Entities/Metric/value|value]] (Metric)
- [[Entities/Organization/metr|METR]] (Organization)
