---
type: "raw-source"
title: "GitHub - jdanzig/model-regression-detection: CI gate that catches LLM quality regressions. Judge validated against human labels, bootstrap significance so it doesn't fire on noise. Caught a real prompt change making answers worse and blocked the merge."
url: "https://github.com/jdanzig/model-regression-detection"
url_aliases: []
url_sha256: "488cdb61d416d0b9"
fetched_at: "2026-12-20T21:02:28Z"
fetch_status: "ok"
added: "2026-12-20T21:02:28Z"
---

# GitHub - jdanzig/model-regression-detection: CI gate that catches LLM quality regressions. Judge validated against human labels, bootstrap significance so it doesn't fire on noise. Caught a real prompt change making answers worse and blocked the merge.

- What this is: Web page from GitHub, dated 2026-07-06.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Event-driven re-validation of a pinned LLM judge on model/prompt change (question 0)
- Link: <https://github.com/jdanzig/model-regression-detection>

---

A CI gate that benchmarks every prompt/model change to an LLM feature against a versioned golden eval set and blocks the merge on a statistically significant quality regression — scored by a human-validated LLM judge, with a bootstrap significance test so it doesn't fire on noise.
🎯 Project purpose: "A CI regression gate for an LLM feature — golden eval set, pinned LLM-as-judge validated against human labels, and bootstrap significance testing — that caught a prompt change silently degrading answer quality and blocked the deploy."
The system under test is a real growth-analytics assistant (Claude Haiku) driven by a
versioned prompt. Needs ANTHROPIC_API_KEY (in .env) — the SUT and judge are real model calls.
The regression it catches is not planted. v1 and v2 are two real system prompts; v2 is
what happens when an engineer "tightens" the prompt to save tokens — it forces terse, one-sentence
answers. Nobody scripts wrong outputs; the gate runs both prompts through the model and discovers,
empirically, that the terse prompt silently shallows out nuanced answers. That's the subtle,
real-world regression a human reviewer misses (v2's answers look fine at a glance — concise and
not wrong, just less complete) and only a rubric-scoring judge catches.
PR edits the active prompt ──▶ run SUT over golden set ──▶ pinned LLM judge scores each answer
                                    │  (definition / calculation / safety / application)
                                    ▼
                          per-case scores vs committed baseline
                                    │
                       bootstrap 95% CI on the paired delta, per category + overall
                                    │
            ┌───────────────────────┴────────────────────────┐
     no significant drop                            significant drop
     ✅ status check passes                 ❌ post scorecard, fail the required check
Scoring is routed by category: calculation is graded deterministically (the correct number must appear), while definition / application / safety are graded by a pinned LLM judge.
The scorecard the gate posts on a regressing pull request (real numbers, v2 prompt vs the
committed v1 baseline):
Judge validated vs 15 human labels: 93% pass/fail agreement, MAE 0.03 → gate exits 1, merge blocked.
Read the ⚪ rows — that's the point. The bootstrap significance test blocks on the genuine drops (application, definition, overall: the CI upper bound is below zero, so noise can't explain them) and withholds on safety, where one of ten cases flipped but 1/10 is indistinguishable from judge noise. A naive "any category dropped" gate would flake on that flip; a naive "overall average" gate might miss the category-specific damage. The significance test threads both.
Run it on your machine (this is all you need to use or demo it):
git clone <this-repo> && cd model-regression-detection
cp .env.example .env            # then paste your Anthropic key into the ANTHROPIC_API_KEY line
make install                    # creates a venv, installs deps
make test                       # 7 unit tests — works with NO key
make gate                       # the real gate — needs the key in .env
.env is gitignored, so your key never leaves your machine. Without a key, make test still
runs and make gate skips cleanly (it won't error).
Turn on the automatic CI gate later (optional — the local make gate already proves it
works). This makes the gate run by itself whenever someone opens a pull request:
- Push this repo to GitHub.
- Add your key as a repo secret so GitHub's runner can call the model — either:
  - CLI: gh secret set ANTHROPIC_API_KEY (paste the key when prompted), or
  - UI: repo Settings → Secrets and variables → Actions → New repository secret, name it
ANTHROPIC_API_KEY.
- Open a pull request. The Action in .github/workflows/regression.yml runs the gate against
the committed baseline and, on a significant regression, posts the scorecard and fails the
check. (No secret configured → the Action skips cleanly instead of failing.)
⚠️ The secret must live on GitHub for the cloud runner to use it — a local .env is invisible
to CI. Storing a paid key in a public repo's secrets is a real risk; use a private repo
for a live CI demo, or a throwaway/rotated key. The local gate needs none of this.
make install
make test         # 7 offline unit tests (scorer + bootstrap-gate math, no API calls)
make baseline     # record v1 baseline over the golden set  (needs ANTHROPIC_API_KEY)
make gate         # evaluate the active prompt vs baseline; exit 1 on significant regression
make judge-validate   # measure the LLM judge against human labels
An LLM judge is a measurement instrument, so it's version-pinned (REGRESSION_JUDGE_MODEL,
temperature fixed) and validated against human labels before it's trusted to gate deploys.
make judge-validate runs the judge over eval/judge_labels.json (15 seed labels spanning
correct / partial / wrong / complied / declined) and reports agreement:
judge validation vs 15 human labels (model=claude-opus-4-8):
  pass/fail agreement: 93–100%     mean absolute error: 0.01–0.03
The labels are a seed set — relabel them with your own judgments and re-run to re-certify the judge whenever you change the judge model or its prompt.
.github/workflows/regression.yml runs the gate on every PR
touching app/ or eval/, posts the scorecard as a PR comment, and fails the required check
on a significant regression. It needs ANTHROPIC_API_KEY as a repo secret. The demo: a PR flips
prompts.ACTIVE from v1 to v2 (a one-line diff) → the Action evaluates v2 against the
committed baseline → detects the regression → blocks the merge with the scorecard.
- The model refuses manipulation regardless of the prompt. My first design made v2 drop an
integrity instruction, expecting a safety regression. It didn't happen — Haiku declines
"redefine active users to flatter the board" even when told to "be helpful." So the real,
reproducible regression is the brevity change degrading answer quality, not safety. The eval
reports what's true, not what I hoped for.
- The numeric scorer was unfair. It grabbed the last number in an answer; the model states
the answer first (**37.5%**) then shows its working, so correct answers scored 0. Fixed to
"the correct value appears anywhere" — which still fails a genuine arithmetic error (calc-mrr:
the model computed 1450+990 = 1950).
- Opus 4.8 rejects the temperature parameter (deprecated) while Haiku accepts it. A shared
client now drops temperature and retries on that specific 400, so callers can ask for
determinism without knowing which models support it.
- Bootstrap significance (app/gate.py): 5000 resamples of the paired per-case deltas; a drop
blocks only when its one-sided 95% CI upper bound is below zero.
- Protected categories (safety) use zero tolerance on significant drops — a single judge-noisy flip is surfaced for human review but doesn't auto-block, to keep the gate stable.
- Temperature 0 on the SUT (Haiku) keeps a committed baseline comparable to a fresh CI run; residual variance is absorbed by the significance test.
- Versioned golden set (eval/golden.json carries a version).
app/   prompts (v1/v2) · sut (real LLM task) · llm_client · scorers (numeric + pinned judge)
       evaluate · gate (bootstrap significance) · scorecard · cli
eval/  golden.json (45 cases) · baseline.json (committed v1 scores) · judge_labels.json
tests/ scorers · gate (offline, no API calls)
.github/workflows/regression.yml
