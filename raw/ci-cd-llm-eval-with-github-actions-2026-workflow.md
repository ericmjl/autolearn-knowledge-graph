---
type: "raw-source"
title: "CI/CD LLM Eval with GitHub Actions: 2026 Workflow"
url: "https://futureagi.com/blog/ci-cd-llm-eval-github-actions-2026/"
url_aliases: []
url_sha256: "f42554996d8f531b"
fetched_at: "2027-01-01T21:02:34Z"
fetch_status: "ok"
added: "2027-01-01T21:02:34Z"
---

# CI/CD LLM Eval with GitHub Actions: 2026 Workflow

- What this is: Web page from Future AGI, by Nikhil Pareek, dated 2026-03-31.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Q3: does the gate hold for model swaps and is re-validation fast enough (CI gate mechanics)
- Link: <https://futureagi.com/blog/ci-cd-llm-eval-github-actions-2026/>

---

CI/CD LLM Eval with GitHub Actions: The 2026 Workflow
Cheap, fast, statistically significant LLM eval gates in GitHub Actions: classifier cascade, eval CLI exit codes, Welch's t-test, auto-rollback.
On this page
A PR lands at 4:47 pm. The eval workflow runs 247 LLM-as-judge calls across nine rubrics on 200 examples. Four minutes, $3.20, green check. Twelve hours later, the support agent starts refusing valid questions on a class of queries the dataset never covered. Suite Groundedness held at 0.91. Production Groundedness on the affected traffic sat at 0.68 for those twelve hours. The gate fired green because it didn’t ask the right question.
Most CI LLM eval gates are smoke tests in a trench coat. Tiny dataset, mean against a frozen floor, pass on anything short of catastrophe. The dataset isn’t representative, the floor isn’t calibrated against baseline variance, the threshold doesn’t separate signal from judge noise. The green check is theater.
The opinion this post earns: CI eval on every PR has to be cheap, fast, and statistically significant. Pick any two and the gate is theater. A 30-example dataset that runs in 40 seconds for 12 cents fails the third corner. A 2,000-example LLM-judge sweep at $9 per PR fails the first two. The working pattern runs cheap deterministic checks plus a classifier-cascade on every PR, the full LLM-judge sweep nightly against a versioned dataset, and paired-comparison statistical gating with auto-rollback on the canary. The math (not vibes) decides which regressions block.
This guide is the working playbook. The pytest fixture pattern, the fi CLI exit-code partition, the full GitHub Actions YAML with path-scoped triggers and concurrency cancellation, per-route scoping, Welch’s t-test gating, and how to configure Future AGI components for those jobs. Code shaped against Agent Learning Kit (agent-learning-kit on PyPI, Apache-2.0) and its eval CLI (agent-learn eval-cli).
TL;DR: the gate that doesn’t lie
The hard ones are 5 and 6. The rest is plumbing.
What is the cheap-fast-significant triangle?
Three constraints fight for the gate’s budget. Cheap, fast, statistically significant. The instinct is to optimize for one corner and hope the others land. They don’t. They actively trade against each other, and the gate that misses any one is theater.
Cheap. Cents per PR, not dollars. A frontier judge at $0.015 per call against 200 examples and nine rubrics is $27 per PR. Multiply by 12 PRs per day across the team and the eval bill outpaces the model API spend by month three. Somebody quietly disables the gate.
Fast. Under five minutes push to verdict. Above ten, engineers merge and apologize. CI is a queue, and the queue measures the slowest thing on the critical path.
Statistically significant. The gate fails when the regression is real and passes when the variance is judge noise. A 30-example dataset gives a 95 percent confidence interval roughly +/- 0.07 on a 1-5 rubric mean. A 2-point drop sits inside the noise band; the gate firing on it raises false alarms half the time. Teams fire-drilled twice learn to ignore the third.
Classifier cascade fixes cheap. Path scoping plus concurrency cancellation fixes fast. Sample sizing plus delta gating with Welch’s t-test fixes significant. Each lever exists; the design call is wiring all three at once.
How does the triage work?
Three layers, in order of cost and order of decision.
Cheap deterministic + classifier (runs on every PR). JSON schema validation, regex on tool-call structure, exact-match on golden examples, citation existence, and the Scanner classes (JailbreakScanner, CodeInjectionScanner, SecretsScanner, MaliciousURLScanner, InvisibleCharScanner, LanguageScanner, TopicRestrictionScanner, RegexScanner). On top of that, the NLI-backed classifier rubrics (faithfulness, claim_support, rag_faithfulness, factual_consistency) score the semantic axes that pattern-matching can’t see. No API spend per call.
Frontier judge (runs nightly on the full corpus, runs on PR only for cases the classifier can’t decide). This is where Groundedness, ContextAdherence, Completeness, ChunkAttribution, AnswerRefusal, TaskCompletion, EvaluateFunctionCalling earn their bill. The judge runs against the 30-60 examples the classifier flagged as low-confidence, not the 200-example whole. That’s the cascade’s payoff: the cost drops by roughly an order of magnitude without losing signal.
Human review (runs on flagged clusters, not on every example). Error Feed groups trace failures for investigation. Engineers inspect the evidence and proposed fixes, select regression cases, and validate changes before publishing them. Measure the time needed for review on your own workload.
The cascade trap: don’t escalate to a frontier judge on rubrics where the classifier can’t have a target. Helpfulness, tone, brand voice need a judge from the start; faithfulness, citation validity, refusal calibration have a clean target the classifier can hit. Use a cascade where the classifier meets your accuracy threshold on labeled examples.
How does the pytest pattern work?
The pytest fixture pattern that keeps the gate honest. Path-scoped, parameterized per route, calls Evaluator() for in-process parallelism, delegates to the SDK’s distributed runners past the single-host limit.
# tests/test_eval_gate.py
import os
import statistics
import json
from pathlib import Path
import pytest
from scipy import stats
from fi.alk.evals import Evaluator
from fi.alk.evals import (
    Groundedness, ContextRelevance, Completeness,
    ChunkAttribution, AnswerRefusal, FactualAccuracy,
)
from fi.evals.types import BatchRunResult
BASELINE_DIR = Path("evals/baselines")          # rolling 7-day, JSON per route
GOLDEN_DIR   = Path("evals/golden")              # JSONL per route
ROUTES       = ["support-rag", "legal-rag", "sales-agent"]
# Absolute floors (catch catastrophic regressions)
FLOORS = {
    "groundedness":      0.85,
    "context_relevance": 0.80,
    "completeness":      0.75,
    "chunk_attribution": 0.80,
    "answer_refusal":    0.90,
    "factual_accuracy":  0.80,
}
# Per-rubric noise floor (effect size below this is treated as variance)
NOISE_FLOOR = 0.03
# Input keys per template (docs sdk/evals/cloud-evals); FI_API_KEY / FI_SECRET_KEY read from env.
KEYS = {
    "groundedness": ("input", "output", "context"), "context_relevance": ("input", "context"),
    "completeness": ("input", "output"), "chunk_attribution": ("output", "context"),
    "answer_refusal": ("input", "output"), "factual_accuracy": ("input", "output", "context"),
}
def score_rubric(name, cases):
    return [evals.evaluate(name, **{k: c[k] for k in KEYS[name]}, model="turing_flash").score
            for c in cases]
def regression_gate(current, baseline, alpha=0.05, min_effect=NOISE_FLOOR):
    """Fail only if mean dropped AND change is significant AND effect exceeds floor."""
    delta = statistics.mean(current) - statistics.mean(baseline)
    if delta >= 0:
        return True, f"no regression (delta=+{delta:.3f})"
    _, p = stats.ttest_ind(current, baseline, equal_var=False)
    if p >= alpha:
        return True, f"delta={delta:.3f}, p={p:.3f} (not significant)"
    if abs(delta) < min_effect:
        return True, f"delta={delta:.3f} below effect floor {min_effect}"
    return False, f"regression: delta={delta:.3f}, p={p:.3f}"
def scores_by_template(batch, templates):
    assert all(row.output is not None for row in batch.eval_results), "Evaluation failed"
    return {
        type(template).__name__: [float(row.output) for row in batch.eval_results
                                  if row.name == template.eval_name]
        for template in templates
    }
def load_cases(route):
    with (GOLDEN_DIR / f"{route}.jsonl").open() as fh:
        for line in fh:
            row = json.loads(line)
            yield dict(
                input=row["question"],
                output=row["candidate_response"],
                context="\n\n".join(row["chunks"]),
                expected_response=row.get("expected"),
            )
@pytest.mark.parametrize("route", ROUTES)
def test_pr_gate(route, request):
    if route not in request.config.getoption("--routes").split(","):
        pytest.skip(f"{route} not affected by this PR")
    cases = list(load_cases(route))
    templates = [Groundedness(), ContextRelevance(), Completeness(),
                 ChunkAttribution(), AnswerRefusal(), FactualAccuracy()]
    eval_results = []
    for template in templates:
        for case in cases:
            batch = evaluator.evaluate(eval_templates=template, inputs=case)
            eval_results.extend(batch.eval_results)
    result = BatchRunResult(eval_results=eval_results)
    scores_by_rubric = scores_by_template(result, templates)
    baselines = json.loads((BASELINE_DIR / f"{route}.json").read_text())
    failures = []
    for name, current in scores_by_rubric.items():
        # Floor check (catches catastrophic drops)
        if statistics.mean(current) < FLOORS[name]:
            failures.append(f"{route}.{name}: mean below floor {FLOORS[name]}")
        # Delta check (catches slow drift)
        passed, reason = regression_gate(current, baselines[name])
        if not passed:
            failures.append(f"{route}.{name}: {reason}")
    assert not failures, "\n".join(failures)
Four design calls matter here. Versioned baseline per route (rolling 7-day, JSON in git so the diff is reviewable). Per-route scope in the parametrize plus a --routes CLI flag (skipped routes don’t burn judge tokens). Both a floor check (catches the catastrophic drop) and a delta check with Welch’s t-test (catches slow drift the floor misses). And max_workers=16 so the in-process parallelism saturates the judge provider’s rate limit before the distributed runner has to take over.
The example groups eval_results by template name to build per-example score arrays per rubric for the statistical test. If you only have the means, you can’t run the t-test; the gate then collapses to “did the average drop”, which is the noise-bait pattern the post is arguing against.
The fi CLI exit codes
The fi CLI is the layer that makes the gate wire cleanly into any CI runner without grep heuristics on stdout. Exit codes are the stable contract; log lines reformat between SDK versions.
# evals/fi-evaluation.yaml: native CI assertions
data:
  - "evals/golden/support-rag.jsonl"
  - "evals/golden/legal-rag.jsonl"
evaluations:
  - template: "groundedness"
  - template: "answer_refusal"
  - template: "citation_validity"
assertions:
  - template: "groundedness"
    condition: "p95_score >= 0.78"    # upper percentile of higher-is-better scores, not a worst-case gate
    on_fail: "error"
  - template: "answer_refusal"
    condition: "pass_rate >= 0.95"
    on_fail: "error"
  - template: "citation_validity"
    condition: "pass_rate >= 0.99"
    on_fail: "error"
Run it with agent-learn eval-cli run --check --strict --parallel 16 -c evals/fi-evaluation.yaml. The exit-code partition (verified at src/fi/cli/assertions/exit_codes.py in Agent Learning Kit):
The reason the partition matters: CI policies wire on top of stable exit codes. Hard-fail on 2, retry on 6, alarm on 3, escalate on 7. The moment the gate logic is “grep the stdout for the word ERROR”, a log-line refactor breaks every workflow. Treat the exit code as the contract.
Native assertion conditions cover pass_rate, avg_score, p50_score, p90_score, p95_score, and runtime percentiles. Choose the tail to match metric direction. For higher-is-better scores, p95_score describes high-scoring examples rather than the worst failures; compute a lower-tail gate separately in your CI code.
The full GitHub Actions workflow
The drop-in YAML. Path-scoped triggers, concurrency.cancel-in-progress, sharding via matrix, the fi CLI cheap-rubric gate, the pytest statistical delta gate.
# .github/workflows/eval-pr-gate.yml
name: eval-pr-gate
on:
  pull_request:
    paths:
      - "prompts/**"
      - "evals/**"
      - "src/agent/**"
      - "src/tools/**"
      - ".github/workflows/eval-pr-gate.yml"
concurrency:
  group: eval-pr-gate-${{ github.head_ref }}
  cancel-in-progress: true
permissions:
  contents: read
  pull-requests: write
jobs:
  detect-routes:
    runs-on: ubuntu-latest
    outputs:
      routes: ${{ steps.affected.outputs.routes }}
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 2 }
      - uses: actions/setup-python@v5
        with: { python-version: "3.11", cache: pip }
      - id: affected
        run: |
          ROUTES=$(python evals/affected_routes.py)
          echo "routes=$ROUTES" >> "$GITHUB_OUTPUT"
  pr-gate:
    needs: detect-routes
    if: needs.detect-routes.outputs.routes != '[]'
    runs-on: ubuntu-latest
    timeout-minutes: 8
    strategy:
      fail-fast: false
      matrix:
        route: ${{ fromJson(needs.detect-routes.outputs.routes) }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11", cache: pip }
      - uses: actions/cache@v4
        with:
          path: .eval_cache
          key: evals-${{ hashFiles('evals/rubrics/**', 'evals/golden/**') }}
      - run: pip install -r requirements.txt
      # Layer 1: cheap-rubric gate via fi CLI assertions
      - name: Cheap-rubric gate
        env:
          FI_API_KEY: ${{ secrets.FI_API_KEY }}
          FI_SECRET_KEY: ${{ secrets.FI_SECRET_KEY }}
        run: |
          agent-learn eval-cli run --check --strict --parallel 16 \
            -c evals/routes/${{ matrix.route }}.yaml
      # Layer 2: statistical delta gate (Welch's t-test vs 7-day baseline)
      - name: Statistical delta gate
        env:
          FI_API_KEY: ${{ secrets.FI_API_KEY }}
          FI_SECRET_KEY: ${{ secrets.FI_SECRET_KEY }}
        run: |
          pytest tests/test_eval_gate.py -n auto \
            --routes=${{ matrix.route }} \
            --json-report --json-report-file=eval-report-${{ matrix.route }}.json
      - if: always()
        uses: actions/upload-artifact@v4
        with:
          name: eval-report-${{ matrix.route }}-${{ github.sha }}
          path: eval-report-${{ matrix.route }}.json
      - if: failure()
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const r = JSON.parse(fs.readFileSync(
              'eval-report-${{ matrix.route }}.json', 'utf8'));
            const body = `### Eval gate: \`${{ matrix.route }}\` failed\n\n` +
                         '```json\n' + JSON.stringify(r.tests, null, 2) + '\n```';
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner, repo: context.repo.repo, body,
            });
Five habits help you control which checks run and inspect their results. Path-scoped triggers so a CSS-only PR doesn’t burn judge tokens. concurrency.cancel-in-progress: true keyed on github.head_ref so three rapid pushes don’t fan out into three concurrent suites. Matrix sharding by route so a multi-route monorepo’s PRs scale linearly with the change surface, not with the route count. actions/cache@v4 keyed on rubric and dataset SHAs so reruns on unchanged code hit cache. And an eval report artifact per route on every run; reviewers can inspect the evidence for a borderline regression.
A separate schedule: cron: "17 7 * * *" workflow runs the full nightly sweep across every route on the larger corpus (500-2,000 examples) and posts the daily baseline back into Observe. That keeps the rolling 7-day window fresh.
Statistical gating: Welch’s t-test and bootstrap CI
This is the section most CI eval guides skip. It’s the one separating a working gate from theater.
A green check should mean “this PR did not introduce a statistically significant regression,” not “mean Groundedness on 30 examples sat above 0.85.” The two statements look identical and aren’t.
Two thresholds, both calibrated, neither absolute alone:
- Absolute floor per rubric. Catches the catastrophic regression. Starting floors: Groundedness >= 0.85, ContextRelevance >= 0.80, Completeness >= 0.75, ChunkAttribution >= 0.80, citation validity >= 0.99 (compliance work). Tune per workload.
- Delta gate against the trailing 7-day rolling baseline. Welch’s t-test on per-example score arrays (continuous rubrics). Two-proportion z-test on pass rates (binary rubrics). Fail when p < 0.05 AND the effect size exceeds the rubric’s noise floor (~0.03 on a 0-1 scale).
Two extensions help on long-tail products. First, gate on the lower tail for higher-is-better scores, or the upper tail for higher-is-worse error metrics, rather than relying on avg_score; implement that aggregation and comparison in your CI code. Second, use a paired-comparison bootstrap CI when the same eval examples run through the candidate and the baseline; the paired test has tighter variance than the independent two-sample test, so the gate detects smaller effect sizes at the same sample budget.
def paired_bootstrap_ci(candidate, baseline, n_boot=10_000, alpha=0.05):
    """Bootstrap CI on the paired delta. Same examples through both pipelines."""
    import numpy as np
    paired = np.array(candidate) - np.array(baseline)
    boot = [np.random.choice(paired, len(paired), replace=True).mean()
            for _ in range(n_boot)]
    lo, hi = np.percentile(boot, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return paired.mean(), (lo, hi)
If the 95 percent CI for the paired delta sits entirely below zero, the regression is real. If it straddles zero, the change is variance. The bootstrap doesn’t assume a parametric distribution, which matters because rubric scores are often bimodal (cluster at 1 and near the floor, sparse in the middle).
The gate lives by one rule: the baseline is a rolling 7-day production observation, not a frozen number. Models drift, prompts drift, datasets drift. The gate drifts with them or it starts catching ordinary movement instead of regressions.
Per-route scoping: only eval what the PR touched
A 200-example suite multiplied across 8 routes is a 1,600-example sweep on every PR. The gate prices itself out by month two unless every PR runs only the suites it actually affects.
The pattern: tag each golden-set example with its route, expose a --routes CLI flag to pytest, and run a small affected_routes.py script that reads the PR diff and emits the matching route list as a GitHub Actions step output. The matrix shard above consumes that list.
# evals/affected_routes.py
import json
import subprocess
ROUTE_PATHS = {
    "support-rag":  ["src/agent/support/", "prompts/support_agent",
                     "evals/golden/support-rag.jsonl"],
    "legal-rag":    ["src/agent/legal/", "prompts/legal_agent",
                     "evals/golden/legal-rag.jsonl"],
    "sales-agent":  ["src/agent/sales/", "prompts/sales_agent",
                     "evals/golden/sales-agent.jsonl"],
}
def affected():
    diff = subprocess.check_output(
        ["git", "diff", "--name-only", "HEAD~1", "HEAD"], text=True).splitlines()
    hits = set()
    for route, paths in ROUTE_PATHS.items():
        if any(d.startswith(p) for d in diff for p in paths):
            hits.add(route)
    # Shared paths: rerun every route
    shared = ["src/shared/", "evals/rubrics/", ".github/workflows/eval-pr-gate.yml"]
    if any(d.startswith(p) for d in diff for p in shared):
        hits = set(ROUTE_PATHS.keys())
    return sorted(hits)
if __name__ == "__main__":
    print(json.dumps(affected()))
The shared-paths bucket is the trap most teams hit. A change to evals/rubrics/ or to a shared library affects every route, and a per-route filter would miss it. The script falls back to “rerun every route” when shared paths land in the diff. That’s the right default; the cost of a full sweep on a rubric change is the price of keeping the gate honest.
For datasets above a few thousand examples per route, the SDK provides distributed runners (Celery, Ray, Temporal, Kubernetes) that parallelize across a worker pool past the single-host limit. The cheap path is Evaluator() saturating the judge provider’s rate limit; the distributed runners take over when one CI runner stops keeping up.
Application-owned canary rollback
The PR gate proves the change doesn’t regress on the curated golden set. The canary proves the change doesn’t regress on the live traffic distribution, which is the only distribution that pays the bill.
The pattern sends a team-selected sample of production traffic to a new prompt while the rest stays on the incumbent. Your application chooses the prompt before calling the Agent Command Center gateway. Conditional routing is unavailable in this release, including self-hosted config.yaml conditional routes. The hosted Agent Command Center has no shadow-experiment flow. Your application must select cohorts and prompt versions; your team owns promotion and rollback. Configure span-attached scoring with EvalTag and traceAI, and validate input mappings for each population before using the scores in a decision.
The workflow below is an application-owned skeleton, not an Agent Command Center canary API. You must implement register_canary.py, score_canary.py, and canary_decision.py for your own application and rollout store. register_canary.py changes application configuration; it must not attempt to register conditional routes or shadow experiments in the gateway. For any separate supported Future AGI control-plane write, use an Owner or Admin user key pair in X-Api-Key and X-Secret-Key. Member keys and gateway inference keys cannot authorize those writes.
# .github/workflows/eval-canary.yml
name: eval-canary
on:
  workflow_dispatch:
    inputs:
      candidate_prompt: { required: true }
      ramp_percent:     { default: "5" }
jobs:
  canary:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11", cache: pip }
      - run: pip install -r requirements.txt
      - name: Configure application-owned canary
        env:
          FI_API_KEY: ${{ secrets.FI_API_KEY }}
          FI_SECRET_KEY: ${{ secrets.FI_SECRET_KEY }}
        run: python scripts/register_canary.py \
              --prompt ${{ inputs.candidate_prompt }} \
              --percent ${{ inputs.ramp_percent }}
      - name: Sample canary traces and score
        env:
          FI_API_KEY: ${{ secrets.FI_API_KEY }}
          FI_SECRET_KEY: ${{ secrets.FI_SECRET_KEY }}
        run: python scripts/score_canary.py --window 30m
      - name: Promote or roll back
        env:
          FI_API_KEY: ${{ secrets.FI_API_KEY }}
          FI_SECRET_KEY: ${{ secrets.FI_SECRET_KEY }}
        run: python scripts/canary_decision.py
Your application-owned decision script reads scores for the captured canary and incumbent inputs, runs the paired-comparison bootstrap CI on the canary versus the incumbent rolling mean, and either ramps to the next stage (5 → 25 → 100 percent) or rolls back to the incumbent. The gateway emits response headers from available request metadata (cost, latency, model used, fallback used, routing strategy, guardrail triggered); routing strategy is present only when a strategy ran. The canary script must handle missing headers and unavailable or unpriced cost data alongside the eval scores. A shared rubric does not guarantee score parity: check evaluator versions, field mappings, sampling, and workload differences before comparing your runs.
Anti-patterns the team usually hits
- Running on every commit instead of every PR. Pulls the team into ignoring red builds, blows the judge token budget, and floods the dataset with churn. PRs only, with a paths: filter and concurrency.cancel-in-progress.
- No baseline. Treating each run as standalone means you can’t tell a noise-floor flake from a real regression. The rolling 7-day JSON committed to git is the cheapest fix.
- No per-rubric scoring. Aggregating to a single “LLM quality 0.84” number hides which rubric regressed. The per-rubric vector with per-rubric floors is the working pattern.
- Floor without delta gate. Slow regressions slip under the floor for months. The delta gate with Welch’s t-test catches the drift the floor misses.
- 30-example dataset, mean-based gate. Variance wider than the regressions you’re catching. Grow to 100-200 per route and add an application-owned tail gate appropriate to the score direction.
- LLM-as-judge at the base. The most expensive layer running on every PR on every example. Engineers disable the gate by month two. Classifier cascade first; the frontier judge only on disagreement.
- No notification on nightly drift. The cron job runs, the artifact uploads, nobody looks. A Slack webhook on failure is the bare minimum.
- No rollback path on canary. Without a scripted promote-or-rollback step, the canary becomes a slow-motion deploy that no one knows how to abort.
- Static dataset frozen at launch. A 2024 set evaluating a 2026 product is a benchmark, not a regression suite. Engineers can review Error Feed weekly and select failing traces for the regression dataset.
Using Future AGI components in a CI gate
Use the SDK and the fi CLI for code-defined gates. Assess Platform scoring, trace instrumentation, failure review, and gateway configuration separately. Your application owns cohort assignment and your team owns rollout decisions.
- Agent Learning Kit SDK. EvalTemplate classes including RAG metrics (Groundedness, ContextAdherence, ContextRelevance, Completeness, ChunkAttribution, ChunkUtilization, FactualAccuracy) plus AnswerRefusal, TaskCompletion, EvaluateFunctionCalling, PromptInjection, DataPrivacyCompliance. Scanner classes for the deterministic base (JailbreakScanner, CodeInjectionScanner, SecretsScanner, MaliciousURLScanner, InvisibleCharScanner, LanguageScanner, TopicRestrictionScanner, RegexScanner). NLI-backed local rubrics (faithfulness, claim_support, rag_faithfulness, factual_consistency) for the classifier tier. Distributed runners (Celery, Ray, Temporal, Kubernetes) for batch regression. RailType.INPUT/OUTPUT/RETRIEVAL plus AggregationStrategy.ANY/ALL/MAJORITY/WEIGHTED for ensemble rubrics.
- Eval CLI (agent-learn eval-cli). agent-learn eval-cli init --template rag|basic|safety|agent scaffolds fi-evaluation.yaml. agent-learn eval-cli run --check --strict --parallel 16 evaluates assertions on pass_rate, avg_score, p50/p90/p95_score, and runtime percentiles, with CI-distinct exit codes (0/1/2/3/4/5/6/7) as a hard contract. --mode hybrid routes between local classifier rubrics and cloud judges; --offline runs classifier-only when the network is down.
- Future AGI Platform. Author rubrics and run evaluations, including classifier-backed evals. Engineers review human feedback, edit criteria explicitly, and validate revised evaluators before use. Measure the cost of reruns on your workload.
- traceAI (Apache-2.0). Instrumentation for supported Python, TypeScript, Java, and C# frameworks. Install the package, call register(), and initialize the instrumentor. Configure semantic conventions and EvalTag field mappings explicitly; measure instrumentation and scoring overhead in your application.
- Error Feed. Groups trace failures for investigation. Engineers review the evidence and proposed fixes, select regression cases, and validate changes before use.
- Agent Command Center. OpenAI-compatible gateway for configured providers, keys, guardrails, fallbacks, budgets, request logs, and analytics. Response caching is off on the hosted gateway. On a self-hosted gateway, the operator must enable caching and the organization must opt in; eligible non-streaming chat and text-completion responses can be cached, and streaming responses bypass the cache. Gateway MCP and A2A are off on the hosted gateway in this release; they are available only where enabled on a self-hosted gateway. Check deployment and contractual requirements separately.
- Agent Learning Kit’s optimize engine — optimizers (ProTeGi, GEPA, MetaPrompt, BayesianSearch, RandomSearch, PromptWizard) for prompt regression triage on green PRs.
The pieces are independent. Drop Agent Learning Kit and its eval CLI into your CI this afternoon. Bring traceAI, Error Feed, and the Platform online as the program matures.
Ready to wire a CI gate that doesn’t lie? Run pip install agent-learning-kit, then agent-learn eval-cli init --template rag, point the data paths at your real eval set, set FI_API_KEY and FI_SECRET_KEY in CI secrets, and add agent-learn eval-cli run --check --strict to your pull-request workflow. Your next regression has somewhere to land.
