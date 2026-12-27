---
type: "raw-source"
title: "Quarantine Queues Let Flaky Tests Sneak Back In, Agents Too"
url: "https://itestbdd.dev/cicd/how-quarantine-queues-let-flaky-tests-re-enter-suites-unreviewed/"
url_aliases: []
url_sha256: "a3d3e645c46c525a"
fetched_at: "2026-12-27T21:02:04Z"
fetch_status: "ok"
added: "2026-12-27T21:02:04Z"
---

# Quarantine Queues Let Flaky Tests Sneak Back In, Agents Too

- What this is: Web page from Itestbdd, dated 2026-08-21.
- Topics it supports: [[Agent security]]
- Why you kept it: How should a flake quarantine path decide when a case is promoted back into the merge gate after a rubric fix?
- Link: <https://itestbdd.dev/cicd/how-quarantine-queues-let-flaky-tests-re-enter-suites-unreviewed/>

---

Quarantine Queues Let Flaky Tests Sneak Back In, Agents Too
Quarantining a flaky test is meant to be temporary: take it out of the blocking suite, investigate, fix it, and bring it back. In many pipelines the "bring it back" part has no rules at all. A test passes a few times in the non-blocking job, someone removes the tag, and it is trusted again, with no record of why it was quarantined or what changed.
That gap gets wider when coding agents work on the suite. An agent asked to "clean up quarantined tests" or "get the nightly job green" can remove quarantine tags, tweak the tests until they pass a handful of times, and propose the lot for merge. Each change looks reasonable. Together they turn the quarantine queue into an amnesty programme, and the tests that were unreliable last month are gating releases again without anyone deciding they should.
This article explains why quarantine queues leak, builds a promotion gate with a registry, stability criteria and named approval, covers the mistakes that undermine it, and shows how to keep promotion a human decision when agents are proposing the changes.
Securely manage keys for 60+ AI providers in one encrypted vault instead of juggling them across apps.
The Quarantine Queue as an Unintended Amnesty Program
A quarantine queue is a tagged subset of your test suite that runs in a non-blocking job. The intent is triage: remove the noise, investigate the root cause, re-stabilize, then promote back. In practice, most implementations store only two bits of state per test — quarantined or active — with no provenance about why a test was quarantined, who approved it, or what evidence justified re-entry. That's not a queue; it's a list with no memory.
In a modern test architecture, the quarantine queue sits between your test runner and your merge gate. It interacts with your production pipeline's synthetic checks, your flakiness metrics store (typically a time-series in Grafana or Datadog), and your test reporting layer. When it has no promotion logic, it becomes the weakest link in the chain — the place where a test can quietly graduate from "known unstable" back to "trusted signal" without anyone signing off.
Building a Promotion Gate That Actually Enforces Re-Entry Criteria
The minimum viable promotion gate requires three things: a stability window (N consecutive passes over M days), a human approval step tied to a named owner, and a CI enforcement check that blocks promotion if either condition is unmet. Here is a Pytest-based quarantine registry using a YAML manifest as the source of truth:
# quarantine_registry.yaml
quarantined_tests:
  - id: "tests/checkout/test_payment_flow.py::test_3ds_redirect"
    quarantined_since: "2025-11-14"
    owner: "payments-team"
    reason: "Intermittent 502 from Stripe sandbox"
    promotion_criteria:
      min_consecutive_passes: 20
      min_days_stable: 7
      requires_approval: true
      approved_by: null          # null blocks promotion
The CI job reads this manifest and fails if any test marked approved_by: null appears in the active suite. That single check closes the timer-based re-entry hole. The enforcement script is intentionally small:
# check_quarantine_gate.py  (runs in GitHub Actions before test collection)
import pathlib
import sys
import yaml
registry = yaml.safe_load(pathlib.Path("quarantine_registry.yaml").read_text())
active_ids = set(pathlib.Path("active_suite.txt").read_text().splitlines())
blocked = [
    t["id"] for t in registry.get("quarantined_tests", [])
    if t["promotion_criteria"].get("approved_by") is None and t["id"] in active_ids
]
if blocked:
    print(f"BLOCKED: {len(blocked)} unapproved test(s) in active suite:")
    for test_id in blocked:
        print(f"  {test_id}")
    sys.exit(1)
Wire this into your GitHub Actions workflow before the test collection step:
# .github/workflows/ci.yml (excerpt)
jobs:
  gate-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Enforce quarantine promotion gate
        run: python check_quarantine_gate.py
      - name: Run active suite
        run: pytest --ignore=quarantined/ -n auto
The gate does not make tests better faster; it forces someone to look at stability data before a test regains blocking status, and that alone stops most unreviewed re-entries. The key insight: the gate does not need to be smart. It needs to be mandatory. Pair it with a dashboard that surfaces each quarantined test's rolling pass rate over the last 30 days, and the approval conversation becomes data-driven rather than intuition-driven.
Where Senior Engineers Still Get Burned by Quarantine Logic
The most common mistake is threshold-only promotion: a test passes 10 times in a row in the quarantine job and is automatically re-activated. This ignores the fact that the quarantine job often runs against a reduced fixture set, a stubbed third-party dependency, or a lower-concurrency runner. A test that passes 10 times in isolation can still fail regularly under full-suite parallelism. The fix is to require at least one full-suite dry run — where the test is included but non-blocking — before it earns blocking status again. This is the same principle behind canary deployments; don't skip it for tests just because the cost feels low.
The second mistake is ownership rot. Quarantine registries without a mandatory owner field become orphaned within two sprints. The engineer who filed the quarantine ticket leaves the team or moves to another service, and the test sits indefinitely. Teams that also rely on self-healing test mechanisms sometimes assume the AI layer will eventually fix the underlying locator or assertion — it won't fix a race condition in your event bus. Enforce owner rotation in the manifest schema: if the quarantined_since date is more than 30 days old and approved_by is still null, the CI check should page the owner's team, not silently continue.
Keeping promotion a human decision when agents propose it
Agents are useful in quarantine work. They can read the failure history of every quarantined test, group them by likely cause, and propose fixes. What they should not do is approve their own work. The registry already has the field that matters, approved_by; the job is to make sure only a person can fill it.
Three controls cover it. First, route every change to the registry through the owning team with GitHub's CODEOWNERS, so a pull request that edits quarantine_registry.yaml needs their review. Second, tell agents in the repository instruction file (for example .github/copilot-instructions.md or CLAUDE.md) that they may propose promotions with evidence but must never set approved_by, remove a test from the registry, or delete a quarantine marker. Third, fail the build when the rule is broken:
# .github/workflows/ci.yml (excerpt)
- name: Approval must come from a person
  if: github.event_name == 'pull_request'
  run: |
    git fetch origin "${{ github.base_ref }}"
    if git diff "origin/${{ github.base_ref }}...HEAD" -- quarantine_registry.yaml \
         | grep -E '^\+\s*approved_by:\s*[^n ]' > /dev/null; then
      case "${{ github.event.pull_request.user.login }}" in
        *"[bot]") echo "::error::approved_by set in a bot-authored PR"; exit 1 ;;
      esac
    fi
This catches the obvious case of an agent-authored pull request setting an approval; branch protection and code-owner review cover the rest. Ask agents to attach the evidence a reviewer needs to each promotion they propose: the test's pass count in full-suite runs since quarantine, the change believed to fix it, and the run links. Approving then becomes a quick, informed decision rather than a guess. For the retry behaviour that often hides the original problem, see how retry-then-fail CI hides flake root causes.
Myths That Keep Quarantine Queues Broken
Myth 1: Quarantine is a temporary state. In practice, tests often spend months in quarantine before being fixed or deleted, not days. Treating it as temporary leads teams to skip the governance scaffolding — no manifest, no owner, no gate. The honest framing is that quarantine is a permanent classification until proven otherwise; build the tooling accordingly. This also intersects with documentation debt: if your team uses BDD scenarios as living specifications, a quarantined scenario is a spec that's no longer verified — stakeholders should know that.
Myth 2: Flakiness is always a test problem. A significant fraction of quarantined tests are stable tests exposing real intermittent infrastructure issues — Kafka consumer lag, schema drift between environments, or timing bugs in async workflows. Treating every quarantined test as a test-quality problem causes teams to rewrite assertions instead of fixing the underlying system. Before rewriting, instrument the failure: capture the full OpenTelemetry trace on failure, check whether the failure correlates with deployment events, and only then decide whether the fix belongs in the test or the service. Misattributing the cause is how you spend two weeks hardening a test that was correct all along.
The quarantine queue is only as trustworthy as its promotion gate. Implement the YAML manifest pattern, enforce it in CI before test collection, and require a named approval before any test re-enters the blocking suite. Once that's in place, the next metric worth tracking is mean time in quarantine by team — it surfaces which services have systemic instability that no amount of test rewriting will fix. That's where the real investigation starts. For teams also evaluating AI-assisted test generation, measure what generated tests cost to keep before adding more volume to a pipeline that still has a leaky quarantine queue.
Note: This article is for informational purposes only and is not a substitute for professional advice. If you need guidance on specific situations described in this article, consider consulting a qualified professional.
