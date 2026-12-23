---
type: "evergreen"
title: "PR outcomes replace stopwatch timing once AI is the baseline"
created_at: "2026-12-23T18:13:01Z"
updated_at: "2026-12-23T18:13:01Z"
inputs: ["notes-on-metr-s-follow-up-to-its-ai-coding-slowdown", "the-unassisted-control-condition-is-the-hardest-data-point-to-collect"]
provenance_urls: ["https://deniz.in/metr-s-follow-up-to-its-ai-coding-slowdown-study-faltered-when-developers-refuse", "https://pipelinemag.ai/posts/metr-broken-control-group-ai-coding-dependency/", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["What evidence exists on how refusal rates in the METR follow-up (developers resisting the unassisted arm) change the honest way to measure AI productivity gains?"]
---

# PR outcomes replace stopwatch timing once AI is the baseline

Agent synthesis

Stopwatch timing stops being a fair yardstick once AI is the baseline behavior, and PR outcomes like merged, dropped, and reverted changes become the honest evidence.

In [[notes-on-metr-s-follow-up-to-its-ai-coding-slowdown|the new source note]], 57 developers across 143 repositories and more than 800 tasks ran the August 2025 follow-up, published February 2026, with enough refusals to lose the no-AI control condition: between 30% and 50% of joined participants said they were withholding tasks rather than be run unassisted, pay fell from $150 to $50 an hour, and developers running several agents at once made per-task timing ambiguous. METR called the dataset unreliable; the returning-dev estimate was -18% (CI -38% to +9%), the newly recruited estimate -4% (CI -15% to +9%), both crossing zero. A survey of 349 technical workers (87 software engineers) run February to April 2026 reported a median 3x speed gain and a median 29% salary sacrifice, which METR itself flags as weak, while participants in the 2025 trial had overestimated the effect on task time by about 40 percentage points.

In [[the-unassisted-control-condition-is-the-hardest-data-point-to-collect|the control-condition evergreen]], the missing counterfactual is the hardest data point to collect. What survives instead is outcome-level tracking: merged, dropped, and reverted pull requests, which measure value through the review gate rather than through a clocked task. The honest reading is that neither the original 19% slowdown nor the new estimates pin down the effect, and the only measurements that remain meaningful are outcome-based. (see: [[the-unassisted-control-condition-is-the-hardest-data-point-to-collect|a control group that never forms cannot price the AI that is already the default]])

Track merged, dropped, and reverted PR rates as the durable productivity signal, and stop quoting stopwatch-based uplift numbers from a trial whose unassisted arm no longer forms.

## Where it comes from

- [[notes-on-metr-s-follow-up-to-its-ai-coding-slowdown|METR's follow-up to its AI coding slowdown…]]

## What this builds on

- [[the-unassisted-control-condition-is-the-hardest-data-point-to-collect|The unassisted control condition is the hardest data point to collect]]
