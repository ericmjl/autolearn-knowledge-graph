---
type: "raw-source"
title: "Judge calibration — Tracely docs"
url: "https://doc.tracely-ai.com/product/calibration"
url_aliases: []
url_sha256: "bb443c926145ad54"
fetched_at: "2026-12-27T02:02:31Z"
fetch_status: "ok"
added: "2026-12-27T02:02:31Z"
---

# Judge calibration — Tracely docs

- What this is: Web page from Tracely.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: What does judge re-calibration look like when a model refresh moves the MCC pass line?
- Link: <https://doc.tracely-ai.com/product/calibration>

---

Judge calibration
An LLM judge can be wrong. Label some of its recent decisions yourself and see how often you agree, before you let it block a merge.
Label some runs
Pick an evaluator. Read each run in the queue and choose pass or fail, or press P or F. The judge’s verdict stays hidden until you decide, so it can’t sway you. Choose the same answer again to undo it.
Each reviewer has their own labels. A label keeps the verdict it was made against, so grading the run again later doesn’t change your history.
Read the numbers
If the judge is off
- Missing failures: make the rubric more specific about what counts as one.
- Flagging good runs: say what is acceptable, with an example.
- Both: try another level. A judge that sees one step can’t know how the conversation ended.
Mark the evaluator advisory until the numbers improve.
You need at least one LLM judge, which needs an OpenRouter key.
