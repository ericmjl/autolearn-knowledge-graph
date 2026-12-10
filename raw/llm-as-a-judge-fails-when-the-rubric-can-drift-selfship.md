---
type: "raw-source"
title: "LLM as a Judge Fails When the Rubric Can Drift · Selfship"
url: "https://selfship.ai/blog/llm-as-a-judge/"
url_aliases: []
url_sha256: "a04d642ed04890af"
fetched_at: "2026-12-10T09:02:42Z"
fetch_status: "ok"
added: "2026-12-10T09:02:42Z"
---

# LLM as a Judge Fails When the Rubric Can Drift · Selfship

- What this is: Web page from Selfship, dated 2026-09-23.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How do you audit judge bias when the eval task itself drifts over time?
- Link: <https://selfship.ai/blog/llm-as-a-judge/>

---

· 6 min read
LLM as a Judge Fails When the Rubric Can Drift
LLM as a judge is a measurement only when the rubric is locked, the score cites evidence, and the scale matches humans. Percent agreement hides the gap.
14-day trial, no credit card.
On this page
An LLM judge can score far more sessions than a human team. Treat its score as a measurement only when the rubric is fixed, each verdict cites evidence from the input, and the scale has been calibrated against human ratings. Raw agreement alone does not establish that.
The production guides stop one step earlier. Lock the rubric, check it against humans, run the same judge on live traces, and let a score drop point you at a span. That is a better dashboard. It is not a fix, and a score that holds still after you ship does not mean the user's job started working. A rubric the model can rewrite is not a measurement, and a judge can be perfectly repeatable and still wrong.
Rubrics a judge can run
What does a rubric have to be before a judge can run it?
A rubric has to be a specification, not a paragraph the model reinterprets on every call. Rulers frames this as criteria transfer: getting a frozen model to apply human criteria the same way twice, with a reason you can check, on the same score boundaries a rater would use. The paper names three ways that transfer fails.
Rubric execution drift. The same criteria come back with different boundaries because the prompt was phrased differently, the criteria were ordered differently, the output format changed, or the model changed.
Unverifiable score attribution. The judge returns a number and a fluent rationale, and nothing in the rationale is required to be a span you can find in the input. A rationale can read as an explanation and still be unfaithful to the text it claims to score.
Human-scale misalignment. The model's notion of a 3 and a rater's notion of a 3 are different distributions. Until you map one onto the other, "the judge said 4" is not yet a grade.
The procedure is inference-time, not a fine-tune. Write each criterion as a check with explicit score boundaries. Require the judge to quote supporting text, reject quotations absent from the input, and compare the scores with a small held-out set labeled by people. Rulers' claim is that each of those three pieces moves agreement, and that prompt wording alone does not. The constraint they set themselves is worth keeping: the judge does not get to rewrite the rubric per example, and it does not get to train on the labels it is being graded against.
The trouble with percent agreement
Why can percent agreement be misleading?
Because some of that agreement is chance, and the headline number does not subtract it. A 2026 evaluation of 21 judges on MT-Bench, JudgeBench, and RewardBench measured the gap. On MT-Bench, exact match overstated Cohen's kappa by between 33.8 and 41.2 percentage points for every judge in the cohort. The judge with the best chance-corrected score on that benchmark, Gemini 3.1 Pro, still sat at 0.849 exact match and 0.511 kappa. An "85% agreement" on this set is a kappa near 0.5.
The size of the lie depends on the label distribution. MT-Bench, with a balanced spread of answers, showed the largest mean deflation, 38.6 points. RewardBench's chosen-versus-rejected pairs showed a mean of 10.4 points. A judge that looks excellent on a balanced public benchmark can look merely ordinary on a production set where almost everything is "fine," and the other way around. Rankings moved by as many as 14 positions across the three benchmarks, so a model you picked because it won one leaderboard is not the model that will win your labels.
Report kappa, or another chance-corrected coefficient, next to exact match. If you only have room for one number, keep the corrected one. Exact match is often the more flattering headline.
The consistency-bias paradox
What is the consistency-bias paradox?
A judge can give the same verdict every time and still be grading the position of the answer rather than the answer. The same study defines the consistency-bias paradox as test-retest reliability above 0.95 sitting together with position bias above 0.10. Two judges landed there. Qwen 3 8B had test-retest reliability of 0.992 and position bias of 0.192, and its kappa on the harder JudgeBench items was among the worst in the cohort. Gemini 2.5 Flash had test-retest reliability of 0.988 and position bias of 0.125. The most reproducible judges were among the least valid.
Position bias here is the absolute gap between the rate at which the first answer wins and a coin flip, measured on pairs shown in both orders. A judge that always prefers whichever completion is shown first is perfectly stable under a re-run. Stability was the check. It passed. Swapping the order is the check that catches it, and a single-pass agreement number never will.
Verbosity, the bias the 2023 writeups warned about, was small in this cohort: under 0.011 for all 21 judges. Position is the bias worth auditing. Temperature still matters in the work they cite — same-verdict rates above 95% at temperature 0, falling toward 70% at temperature 1 — so a consistency number measured at temperature 0 does not travel to a judge you run hot.
Calibrating the judge
How do you calibrate a judge without pretending it is a person?
Freeze the criteria, force every point to cite a span, and fit the raw scores to human boundaries on a set you hold out from the judge's instructions. Do those in that order. Calibrating a drifting rubric just produces a stable map of an unstable rule.
A practical audit, the same three passes as the 21-judge study, needs no new model. Agreement against labels you trust, reported as kappa. Consistency across several runs, with the answers shown in both orders and caching off. Then a bias pass on those same pairs: position flip rate first, length only after.
If the winner flips when you swap order, stop. Prompt polish on a single ordering cannot show you that bug, because it is invisible unless both orderings exist. If kappa holds on yesterday's benchmark and collapses on your labels, the judge was fit to the benchmark's label distribution.
Keep the rubric versioned the way you version a schema. A one-line edit to a score boundary is a new judge.
Judge vs real outcome
Where does a judge disagree with the outcome you actually wanted?
A judge can match a human on "was this answer good" and still miss whether the user got the job done. Answer quality and task outcome come apart in agent sessions all the time: a fluent reply that never called the tool, a clumsy reply that completed the job, a session the user abandoned after an answer a rater would have marked helpful. If the rubric scores the message and the business counts the session, the judge is aligned to the wrong label, and calibration will faithfully reproduce that mistake at scale.
The fix is to judge the outcome you will act on, with boundaries written down before the model sees the session. Resolved, partially resolved, failed, abandoned, escalated — each one needs a rule a second person can apply to the transcript without asking the model what it meant. Selfship uses that fixed session outcome to group repeated failures, attach the affected conversations to a proposed change, and then check whether new sessions resolve after the merge. The judge sorts the evidence. The later count measures the result. Treating the sorter as the measurement is how a well-calibrated rubric still ships a fix that did nothing.
What this does not settle
Both papers grade judges on text benchmarks that already have a human label. Your transcripts are longer, and two careful raters will disagree on abandoned versus failed often enough that kappa against one gold label has a ceiling. Deflation shrinks when labels are unbalanced, so the 34-to-41 point gap is not your error bar. You have to measure yours.
A locked rubric can still ask the wrong question, very consistently. Calibration on last quarter's scores goes stale when the product changes, and the judge will not announce it. A quote check stops a rationale from citing text that is not there. It does not stop the quote from being the wrong sentence. And a judge only scores a session you already had. Counting the same outcome again, on new traffic, is what tells you a change worked.
Write the rubric as a versioned spec with score boundaries a colleague can apply with the model turned off. Run pairwise judgments in both orders, measure the flip rate, and set an acceptable threshold before selection. Then point the surviving judge at the outcome you will actually regress — the session result, not the polish of the prose — and keep a sample of human labels current enough that the calibration still describes this month. That sample is the whole method. The judge is the part you can automate.
Watching your AI talk to customers, but fixing it yourself?
When customers keep hitting the same wall, Selfship finds the exact moment it goes wrong and opens an eval-backed pull request. You review, you merge.
