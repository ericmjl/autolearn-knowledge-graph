---
type: "source-note"
title: "Notes on: Verifier Debt: How Tests, Eval Harnesses, LLM Judges and AGENTS.md Files Go Stale, and How to Re-Validate Them"
raw: "verifier-debt-how-tests-eval-harnesses-llm-judges-and-agents-md-files-go-stale-and-how-to"
url: "https://orangepro.ai/blog/verifier-debt"
created_at: "2027-01-02T16:02:43Z"
updated_at: "2027-01-02T16:02:43Z"
---

# Notes on: Verifier Debt: How Tests, Eval Harnesses, LLM Judges and AGENTS.md Files Go Stale, and How to Re-Validate Them

- Source: [[verifier-debt-how-tests-eval-harnesses-llm-judges-and-agents-md-files-go-stale-and-how-to]]
- Link: <https://orangepro.ai/blog/verifier-debt>

## What it says

The article calls the decay of tests, eval harnesses, LLM judges and instruction files verifier debt and collects four recent measurements of that drift. Benchmarks need re-repair after red-teaming: Terminal-Bench 2.0 got 28 of 89 tasks fixed, lifting agent accuracy by over 10 points with five tasks jumping from 15% or less to over 50%. Test-harness changes flip many labels: a V-JEPA 2 revision flipped 214 of 506 test labels while headline accuracy rose, and a majority-verdict gate missed 69 of the 214 changes including 43 regressions. Stale instruction files cost real work: across 732 runs two models followed stale guidance, and in 19 of 40 stale runs the first check of a fix ran zero tests while reporting success. Judges are calibrated for one version of the agent: a recalibrated judge jumped from 0.16 to 0.51 on 17 held-out diffs from the current workflow but lost to the old judge on 16 older diffs, so calibration has a shelf life. The author's prescription: keep harness, judge prompt and instruction files in version control, diff verdicts per test on change, re-run reference solutions and known-bad changes on a schedule, and put a last-validated date next to every pass rate.

## Claims drawn from this source

- **A red-teamed benchmark still needed 28 of 89 tasks repaired.** Buchanan, Zhou, Linderman and Ré audited Terminal-Bench 2.0 and repaired 28 of its 89 tasks in Terminal-Bench 2.1; re-running 19 agents on the repaired version raised accuracy by over 10 points, with five tasks going from a pass rate of 15% or less to over 50%.
- **A harness change flipped 214 of 506 test labels while accuracy went up.** Huo, Wan, Mao and Ginde revised a V-JEPA 2 harness twice; the second revision flipped 114 tests regressed and 100 improved (214 of 506) while headline accuracy rose 2.6 points, and a check watching only majority verdicts missed 69 of the 214 changes including 43 regressions.
- **Stale instruction files cause agents to report success on empty test runs.** Mehtiyev, Tadesse, Arkoh and Assunção ran 732 maintenance tasks with stale, corrected or removed instruction-file lines; in 19 of Claude Sonnet 5.5's 40 stale runs the first check of its own fix was a test run that ran zero tests, though the bug still got fixed nearly every run.
- **An LLM judge is calibrated for one version of the agent.** Shahidi and colleagues built AutoRefine to re-tune a judge prompt from workflow outcomes; on a held-out set it raised Scott's pi from 0.36 to 0.60, and on a deployed agent the recalibrated judge went from 0.16 to 0.51 on 17 held-out diffs, while the previous judge stayed ahead on 16 diffs from older workflows.
- **A self-written check can be green from the start while measuring the wrong thing.** A deck-building agent compared its output to the client's real decks over eight rounds and declared its version better, then the author opened one and found slides out of place, overlapping text and wrong headshot names; the metrics checked whether content changes made it into the deck, not how the deck looked.
- **By 2028, release reviews will ask when a check was last re-validated.** The author expects a second question next to did-it-pass: when was this check last re-validated, and against what; the practice is versioning harness, judge prompt and instruction files with the code, diffing verdicts per test on change, re-running reference solutions and known-bad changes on a schedule, and putting a last-validated date next to every pass rate.
