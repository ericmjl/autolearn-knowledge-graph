---
type: "raw-source"
title: "GitHub - Gjusev/reliagate: Your agent passed CI once. That proves nothing. pass^k, paired McNemar and an exit-coded CI gate for AI agents evaluated with repeated runs. Pure Python, zero dependencies."
url: "https://github.com/Gjusev/reliagate"
url_aliases: []
url_sha256: "9c02ce7b8cac8639"
fetched_at: "2027-01-01T22:01:38Z"
fetch_status: "ok"
added: "2027-01-01T22:01:38Z"
---

# GitHub - Gjusev/reliagate: Your agent passed CI once. That proves nothing. pass^k, paired McNemar and an exit-coded CI gate for AI agents evaluated with repeated runs. Pure Python, zero dependencies.

- What this is: Web page from GitHub, dated 2026-11-11.
- Topics it supports: [[Loop engineering]], [[Evals and agent quality]]
- Why you kept it: How should pass^k gates be set per task difficulty — is a single threshold the right unit, or per-task with CI gates?
- Link: <https://github.com/Gjusev/reliagate>

---

Your agent passed CI once. That proves nothing.
Reliability metrics and statistically sound CI gates for AI agents evaluated with repeated runs.
  
  
Watch the 30-second film. Every number in it is real output of this repo's example files.
Most agent evals run each task once and gate CI on a score threshold. Agents are stochastic, so the same commit can pass on Monday and fail on Tuesday, and you get false alarms and false all-clears.
reliagate treats the task as the unit of evidence:
- Run every task k times and ask whether it is solved consistently, not just once.
- Measure reliability, not luck: pass^k, unbiased pass@k, consistency classes, Wilson and task-level bootstrap intervals.
- Gate on a paired statistical test between two versions (McNemar, with Wilcoxon and a Newcombe interval alongside), with exit codes your CI can trust.
Pure Python, zero dependencies, 148 offline tests.
The film above uses the two files in examples/: the same 40 tasks, 4 runs each, before and after a change.
pass@4 says nothing changed. In fact 9 tasks that used to pass every run now fail some of the time, and only 1 went the other way:
$ reliagate gate --base examples/base.jsonl --new examples/new.jsonl
gate decision: REGRESSION (exit 2)
  consistently solved: base 34/40 -> new 26/40
  gained (b)=1  lost (c)=9  b-c=-8  test=mcnemar_exact  p=0.02148
  ...pip install reliagatefrom reliagate import read_jsonl, pass_k, pass_at_k, compare, gate
v1 = read_jsonl("examples/base.jsonl")   # one line per trial: {"task_id", "attempt", "success"}
v2 = read_jsonl("examples/new.jsonl")
pass_at_k(v2, k=4)                        # 1.0   solved at least once in 4
pass_k(v2, k=4).value                     # 0.65  solved in all 4
pass_k(v2, k=4, ci="wilson_indicator").ci # (0.495, 0.779)
r = compare(v1, v2)                       # paired McNemar on "consistently solved"
r.b, r.c, r.p_value                       # (1, 9, 0.02148)
gate(v1, v2, max_regression=0.05).exit_code   # 2: significant regression
Trials are {"task_id": "checkout", "attempt": 0, "success": true}. success: null means the trial abstained or hit an infrastructure error. It stays in the denominator and is never counted as a failure.
- run: pip install reliagate
- run: reliagate gate --base evals/main.jsonl --new evals/pr.jsonl --max-regression 0.05
Full recipe, including how to size the run with plan() and stop early with SPRT: docs/ci-gate.md.
docs/results/first-study.md applies reliagate to real tau-bench retail trajectories, regenerated deterministically by scripts/first_study.py with no LLM calls. On 494 tasks at k=2, pass^2 = 0.907 (Wilson 95% CI [0.878, 0.930]). With k=4, the pass@k minus pass^k gap reaches +0.20 for one gating policy. All five paired policy comparisons come out null and underpowered, and the study says so instead of rounding them into a win.
Issues and PRs are welcome. Read CONTRIBUTING.md first: the core stays stdlib-only and every claim must be backed by a test or a rerunnable script. If you use reliagate in research, please cite it (CITATION.cff).
MIT © 2026 Youssef Ouhaghi
