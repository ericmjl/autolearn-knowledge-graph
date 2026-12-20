---
type: "raw-source"
title: "GitHub - harsha-moparthy/evalgate: Evaluation-driven CI for AI features: tiered golden sets, paired bootstrap significance on per-item score deltas, validated judges, and a PASS/BLOCK/INCONCLUSIVE merge gate that escalates tiers only when it cannot decide. 300 real gemma4 responses, reproducible offline."
url: "https://github.com/harsha-moparthy/evalgate"
url_aliases: []
url_sha256: "99d609d4470e3581"
fetched_at: "2026-12-20T01:02:09Z"
fetch_status: "ok"
added: "2026-12-20T01:02:09Z"
---

# GitHub - harsha-moparthy/evalgate: Evaluation-driven CI for AI features: tiered golden sets, paired bootstrap significance on per-item score deltas, validated judges, and a PASS/BLOCK/INCONCLUSIVE merge gate that escalates tiers only when it cannot decide. 300 real gemma4 responses, reproducible offline.

- What this is: Web page from GitHub, dated 2026-07-31.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: What should the operational policy be when a release-gate trial returns inconclusive: block, re-run, or escalate to a human?
- Link: <https://github.com/harsha-moparthy/evalgate>

---

A merge gate for pull requests that touch prompts, models, or retrieval config: tiered golden sets, paired bootstrap significance on per-item score deltas, judges validated against programmatic truth, and a three-way PASS / BLOCK / INCONCLUSIVE verdict that escalates from a cheap tier to an expensive one only when it cannot decide.
Everything below is reproducible from this repo with no model and no network:
uv sync --extra dev && bash demos/run_all.sh. Every number is re-derived from the
committed artifacts by
scripts/check_readme_claims.py, which CI runs as
a gate — so a stale figure here fails the build rather than quietly misleading you.
Teams change a prompt, ship it, and find out a week later that quality fell. The fix mirrors ordinary software — golden datasets and an evaluation gate in CI, so nothing merges without proof it did not regress — and the interesting part is not the CI plumbing. It is that a naive version of this gate does not work, for reasons that only show up when you build it.
Three of those reasons, each with the measurement that exposed it:
A 20-case golden set has almost no power if you compare the arms wrong. Score variance is dominated by case difficulty — some tickets are hard for every prompt — and that variance is identical in both arms, so it tells you nothing about the change while swamping the answer. Pairing the arms cancels it inside each per-case delta. In the limit where a candidate is uniformly 0.1 worse, the paired interval collapses onto the true effect and blocks, while the unpaired interval on the same numbers spans zero and passes.
Averaging repeats is not a detail. Sampling each case several times and treating those repeats as independent observations triples the apparent sample size, shrinks every interval by roughly √3, and makes the gate confidently block changes it has no evidence against. Repeats must be averaged per case before pairing.
A weighted score lets a broken output contract buy itself back. The model usually gets the labels right even when it wraps them in prose, so an unparseable response can still score ~0.8 on a naive weighted sum — a hard integration failure recorded as a style nit.
- Scores responses programmatically — JSON validity, an enum-constrained schema, and label correctness — so the primary signal never depends on a model's opinion.
- Tiers the golden set: smoke (8 cases) on every PR, full (20) nightly or on
escalation, with smoke a strict subset of full.
- Pairs baseline against candidate on identical cases and bootstraps the per-case deltas, resampling cases as the exchangeable unit.
- Returns three verdicts. INCONCLUSIVE is not indecision — it is the trigger
that escalates a PR from the cheap tier to the expensive one.
- Enforces a format floor that blocks a contract break regardless of score, so format can never be traded against label accuracy.
- Validates its judges against programmatic truth, reporting the false-pass rate separately because that is the error that ships regressions.
- Caps cost per run and reports the marginal generations, tokens, and seconds a PR actually pays.
The rule reads only the confidence interval and the format floor, so any verdict can be re-derived from the numbers in the report:
- BLOCK when ci.high < −block_margin — confidently worse.
- PASS when ci.low > −pass_margin — confidently not worse (non-inferiority).
- INCONCLUSIVE otherwise → escalate from smoke to full, or ask a human.
Non-inferiority rather than strict superiority is load-bearing: a cosmetic PR's true
delta is 0, and requiring ci.low > 0 would block every no-op change forever.
Before any of that, the format floor: if the candidate's JSON-valid rate drops
below 90%, it is blocked regardless of score. The floor is not redundant with the
score's format cliff —
tests/test_gate.py::test_format_floor_blocks_even_when_scores_would_pass
constructs the case where 15% prose keeps the mean score high enough that the
statistical rule alone would not block.
Host: Apple M4 Pro, macOS 26.5, Python 3.12, Ollama gemma4:31b-it-qat
(30.7B, Q4_0), temperature 0.7, 3 repeats per (variant, case) — 300 harvested
responses across 5 prompt variants × 20 golden cases. Harvested once and
committed, so every number below reproduces offline with no model.
Each variant's oracle label was fixed before measurement, from the intent of the edit. 4/4 verdicts match their label:
The two regressions are caught by different mechanisms, which is the point of
having both: no_rules keeps a perfect 100% JSON-valid rate and is caught purely by
the score interval, while chatty is caught by the format floor before its score is
even consulted. Every verdict was reached on the smoke tier (8 cases, 24
generations), so none of these PRs would have paid for the full tier.
results/gate_runs.json; a rendered PR comment is committed at
results/report_no_rules.md.
Catch rate 12/12 = 100%, miss rate 0/12 = 0%, false-block rate
0/8 = 0%, correct-pass rate 8/8 = 100%. The 8 not-worse scenarios include 6 A/A controls whose true effect is
exactly zero — and those controls are only meaningful because they re-draw within
each case; an earlier version drew across cases and gave "no true change" controls
realized deltas as large as a real regression (see
docs/findings.md §7). results/scenarios.json.
Both judges scored against programmatic truth over all 300 responses. The number that decides trust is the false-pass rate — of the responses truth rejects, how many the judge waved through:
80% agreement sounds respectable; the same judge certifies 87% of the responses
truth rejects. That gap is the whole argument for validating a judge instead of
trusting it, and it is why the false-pass rate is the headline rather than accuracy.
results/judge_validation.json.
Verdict stability across 200 bootstrap seeds at the shipped n_resamples=10000:
improved is reported as unstable rather than smoothed over, because the cause is
worth knowing: its CI lower bound lands on exactly −0.02000, the pass margin. Only
3 of 20 cases moved, so the bootstrap distribution is lumpy and the bound sits atop
the threshold — whether it reads > or = flips on resample noise. No amount of
resampling fixes a knife-edge; the honest answer for a PR sitting exactly on the
margin is "inconclusive, look closer". The claim checker distinguishes this from
genuine under-resampling and would fail the build for the latter.
The single-repeat arm quantifies what a cheaper eval buys you: dropping from 3
repeats to 1 makes no_rules flip to inconclusive on 42 of 200 draws (79% modal),
even though the averaged verdict is a confident BLOCK. That is the cost of skipping
repeat averaging, measured rather than asserted. results/flake_and_power.json.
The same data through both estimators. Reported as measured, including the row where pairing loses:
The decisive column is not width, it is verdict: on cosmetic and improved the
paired estimator reaches a verdict where the unpaired one cannot. cosmetic is the
clearest case — every per-case delta is exactly zero, so pairing yields a zero-width
interval and a confident PASS, while the unpaired interval is 0.0700 wide and
straddles the margin. Without pairing, a no-op PR would be stuck at
INCONCLUSIVE and escalated to the expensive tier for nothing.
no_rules at 0.83× is the honest counter-example: with a large uniform effect the
unpaired interval is narrower. It does not change the verdict (both BLOCK), and it
reflects that pairing's advantage is largest when shared case difficulty dominates —
exactly the small-golden-set regime this gate targets.
evalgate/
├── src/evalgate/
│   ├── feature.py       # the AI feature under test + the prompt variants a PR might ship
│   ├── goldens.py       # the tiered golden set, adversarial cases tagged
│   ├── checkers.py      # programmatic scoring; the format cliff
│   ├── stats.py         # paired + unpaired percentile bootstrap
│   ├── scoring.py       # repeats -> per-case scores -> aligned arms
│   ├── gate.py          # the verdict rule, tier escalation, cost caps
│   ├── scenarios.py     # 20 labelled change scenarios + confusion matrix
│   ├── judge.py         # rubric judges and the validation that grades them
│   ├── report.py        # the PR comment
│   ├── providers.py     # OllamaProvider (live) + ReplayProvider (offline)
│   └── cli.py
├── tests/               # incl. the pseudo-replication guard, the format-floor
│                        #   independence case, and A/A false-positive controls
├── scripts/
│   ├── harvest.py             # live recording (resumable)
│   ├── run_scenarios.py       # the 20-scenario matrix
│   ├── validate_judges.py     # judge agreement, kappa, false-pass rate
│   ├── flake_and_power.py     # verdict stability + paired-vs-unpaired power
│   ├── gate_runs.py           # end-to-end verdict per variant + example report
│   ├── make_results.py        # regenerate everything results/ holds
│   └── check_readme_claims.py # re-derives this README's numbers; CI fails on drift
├── goldens/responses.json     # the committed harvested responses
├── results/                   # committed evidence this README cites
└── docs/
    ├── design.md        # the statistics and the decisions that weren't obvious
    └── findings.md      # every measurement that surprised me, with the mistake
Everything except harvest needs no model and no network:
uv sync --extra dev
uv run pytest -q                                 # the suite, incl. negative controls
uv run evalgate goldens                          # golden-set composition and tiers
uv run evalgate gate   --candidate no_rules      # the merge gate; exit 1 on BLOCK
uv run evalgate report --candidate no_rules      # the PR-comment markdown
uv run python scripts/run_scenarios.py           # the 20-scenario confusion matrix
uv run python scripts/validate_judges.py         # judge validation
uv run python scripts/flake_and_power.py         # flake control + pairing power
uv run python scripts/check_readme_claims.py     # re-derive every number above
bash demos/run_all.sh                            # all of it end to end
Re-harvesting from a live model (the only step that needs Ollama; resumable, so a slow generation mid-run continues rather than restarting):
OLLAMA_TIMEOUT=600 uv run python scripts/harvest.py --repeats 3 --temperature 0.7
- One feature, fully checkable. Ticket triage was chosen because its contract is programmatically verifiable, which is what lets judges be validated against truth instead of trusted. A feature with no programmatic ground truth (summary quality, tone) cannot use this validation strategy, and that is the harder case.
- The judges are scripted, not LLM calls. LlmRubricJudge exists and is wired to
the live provider, but the committed validation runs two deterministic rubrics — a
lenient substring one and a strict parse-checking one. That is enough to show the
harness distinguishes a trustworthy judge from a dangerous one, which is the
contribution; it is not a claim about how good a real LLM judge would be.
- Regressions are induced, not stumbled upon. The prompt variants are real edits of the kind engineers ship, but they were written to regress. The scenario mixtures are synthetic blends at graded severity, disclosed as such rather than dressed up as observed drift.
- 20 golden cases is small, deliberately: it is the regime where the estimator choice matters, which is the point being made. A production set would be larger, and the pairing advantage would shrink as case count grows.
- Cost is measured in generations, tokens, and seconds, not dollars, because the
model is local. A hosted model would substitute a price per 1k tokens in
GateConfig; the accounting structure is the same.
- One host, one model. Every number reproduces from this repo on comparable hardware; none of it is a claim about AI features in general.
Every claim in this README is backed by a committed artifact under results/ or a
test that fails when the claim breaks. The gate is checked in both directions —
the degraded prompts must BLOCK and the cosmetic no-op must not — because a gate
that blocks everything would pass a one-sided check, and the claim checker fails the
build if every not-worse scenario gets blocked. Where a measurement was unflattering
or a design assumption turned out wrong, it is recorded in
docs/findings.md with the mistake intact, including two bugs
(pseudo-replication in the bootstrap, and a format failure earning partial credit)
that were live in working, green-tested code before being measured out.
