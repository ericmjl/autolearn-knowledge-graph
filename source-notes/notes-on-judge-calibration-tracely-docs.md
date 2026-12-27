---
type: "source-note"
title: "Notes on: Judge calibration — Tracely docs"
raw: "judge-calibration-tracely-docs"
url: "https://doc.tracely-ai.com/product/calibration"
created_at: "2026-12-27T02:03:19Z"
updated_at: "2026-12-27T02:03:19Z"
---

# Notes on: Judge calibration — Tracely docs

- Source: [[judge-calibration-tracely-docs]]
- Link: <https://doc.tracely-ai.com/product/calibration>

## What it says

Tracely's docs describe a human calibration loop for LLM judges before they are allowed to block a merge. Reviewers pick an evaluator and label runs pass or fail (P or F) in the queue, with the judge's verdict hidden until they decide, so the verdict cannot sway them. Labels keep the verdict they were made against, so re-grading later does not rewrite history. The numbers split into two error modes: missing failures (the rubric is too coarse) and flagging good runs (the rubric is too strict). When both occur, the advice is to try another level, since a judge that sees one step cannot know how the conversation ended. Until the numbers improve, the evaluator stays advisory.

## Claims drawn from this source

- **Label judge decisions yourself before letting it block a merge.** An LLM judge can be wrong, so reviewers label some of its recent decisions yourself and read agreement before it is allowed to gate a merge.
- **Hide the judge verdict until the reviewer decides.** The queue keeps the judge's verdict hidden until a reviewer picks pass or fail (P or F), so the verdict cannot sway their call.
- **Labels are tied to the verdict they were made against.** Each reviewer has their own labels, and a label keeps the verdict it was made against, so grading the run again later does not change the history.
- **Two error modes, two fixes.** Missing failures mean making the rubric more specific about what counts as one; flagging good runs means saying what is acceptable, with an example.
- **Escalate the judge level when both error modes appear.** If the judge both misses failures and flags good runs, try another level: a judge that sees one step cannot know how the conversation ended.
- **Keep the evaluator advisory until the numbers improve.** The docs instruct marking the evaluator advisory until the numbers improve.
