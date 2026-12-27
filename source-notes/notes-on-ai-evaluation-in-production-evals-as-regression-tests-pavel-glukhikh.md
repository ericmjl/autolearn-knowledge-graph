---
type: "source-note"
title: "Notes on: AI evaluation in production: evals as regression tests | Pavel Glukhikh"
raw: "ai-evaluation-in-production-evals-as-regression-tests-pavel-glukhikh"
url: "https://iampavel.com/ai/evaluating-ai-systems-in-production/"
created_at: "2026-12-27T06:02:35Z"
updated_at: "2026-12-27T06:02:35Z"
---

# Notes on: AI evaluation in production: evals as regression tests | Pavel Glukhikh

- Source: [[ai-evaluation-in-production-evals-as-regression-tests-pavel-glukhikh]]
- Link: <https://iampavel.com/ai/evaluating-ai-systems-in-production/>

## What it says

Pavel Glukhikh describes an AI evaluation program as regression testing for behavior: version-controlled golden sets that gate releases in CI, calibrated LLM-as-judge scoring, production sampling with drift trends, human review in three roles (weekly calibration, 100% flagged review, change surges), and incident thresholds decided while calm. It argues that evals watch whether the system is right, where observability watches whether it is up.

## Claims drawn from this source

- **AI systems fail silently.** Latency stays fine, error rate stays zero, dashboards stay green, and the answers quietly get worse. Observability watches whether the system is up; evals watch whether it is right.
- **Golden sets are the executable specification.** 50 to 500 version-controlled input cases with expected outputs or grading criteria, covering representative traffic, known failures, edge/adversarial cases, and policy probes. Cases are added by pull request with a rationale, failing cases are never deleted to pass a release, and the set is refreshed quarterly from production sampling.
- **Judge calibration is a standing discipline.** LLM-as-judge stays honest through anchored-rubric grading (not 1-to-10), pairwise comparison of old versus new for release decisions, pinned judge model versions, randomized answer position, and recurring human calibration on a sample. When judge-human agreement sags below roughly 80% on binary criteria, the dashboard should be distrusted and the rubric fixed.
- **Pairwise regression is the one check worth keeping.** A release gate records pass criteria as policy, and the pairwise no_regression check (pairwise loss rate <= 0.05 versus main) is called the one to keep if forced: absolute scores drift as judges and rubrics evolve, while a loss-rate-against-main number is a release conversation with teeth.
- **Production evaluation catches what pre-release evals cannot.** Sample a random slice of production request/response pairs with the same judges and rubrics, trend scores rather than single bad days, segment before averaging across intent and corpus, and watch human-override, regeneration, and escalation rates as proxy signals that need no grader.
- **Human review has three deliberate roles.** Calibration (a fixed weekly random sample, double-graded against the judge, agreement tracked), adjudication (100% review of flagged cases), and surge (temporarily elevated sampling after any model, prompt, or index change, tapering as confidence returns). Together these land around 1 to 5 percent random plus targeted review, and the random slice matters most because targeted-only review confirms failures you already suspected.
- **Incident thresholds get decided before they are needed.** At what eval score, override rate, or complaint volume the team rolls back is written down while calm, wired into the same paging as other production incidents, owned by a commander, and followed by a postmortem whose action items always include new golden-set cases.
- **Four artifacts make a program real.** The golden set in the repo with its change history, the rubrics with anchored examples, the thresholds with rationale, and the calibration log showing judge-human agreement over time.
