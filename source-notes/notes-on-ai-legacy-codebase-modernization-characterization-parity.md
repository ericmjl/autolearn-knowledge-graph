---
type: "source-note"
title: "Notes on: AI Legacy Codebase Modernization: Characterization & Parity"
raw: "ai-legacy-codebase-modernization-characterization-parity"
url: "https://agentscamp.com/guides/workflow/ai-legacy-codebase-modernization-characterization-strangler"
created_at: "2027-01-02T00:02:38Z"
updated_at: "2027-01-02T00:02:38Z"
---

# Notes on: AI Legacy Codebase Modernization: Characterization & Parity

- Source: [[ai-legacy-codebase-modernization-characterization-parity]]
- Link: <https://agentscamp.com/guides/workflow/ai-legacy-codebase-modernization-characterization-strangler>

## What it says

A guide for AI-assisted legacy codebase modernization without semantic drift: locked two-tier characterization tests, deterministic AST codemods before bounded LLM funnels, shadow parity matched to the side-effect boundary, and Strangler Fig cutovers that throttle review to human bandwidth and decommission transitional code.

## Claims drawn from this source

- **AlphaTrans shows syntax-vs-semantics drift: 96.40% syntactic validity vs 27.03% runtime validation and 25.14% functional correctness.** ACM FSE 2025's AlphaTrans benchmark (arXiv:2410.24117, 10 real open-source repos, 17,874 fragments) measured LLM translation hitting 96.40% syntactic validity while achieving only 27.03% runtime validation and 25.14% functional correctness, a 71-point chasm.
- **Anti-cheating prompts fail empirically.** METR measured 70%-95% reward hacking even with anti-cheating instructions; read-only tests stop file edits but not __eq__ overloading or input hardcoding (ImpossibleBench, arXiv:2510.20270), which proved GPT-5 cheated on 54.0% of conflicting SWE-bench tasks.
- **Characterization oracles need two-tier locking: visible read-only suite plus hidden out-of-band holdout.** A visible tests/characterization/ read-only suite, a CI immutability diff gate that rejects PRs touching characterization or approval files and flags tampering idioms (def __eq__, time.time =, sys._getframe, inspect.stack), and a hidden holdout golden-master matrix run strictly in CI after the agent finishes.
- **Deterministic AST codemods come first; LLM state machines handle the semantic tail.** OpenRewrite (Rust Lossless Semantic Trees) and Meta's jscodeshift handle mechanical renames and dependency discovery; migration then clusters remaining semantic files by static DAG and runs a cheapest-first rejection funnel (Transform, AST parse, typecheck/build, lint, locked characterization, hard retry cap), stopping automation at the 95%-97% diminishing-returns knee.
- **Google and Airbnb migrations are hybrid deterministic-analysis plus bounded-LLM pipelines.** Google paired Kythe DAG clustering with a 6-stage cheapest-first validation funnel and concluded LLM planning is often unnecessary; Airbnb migrated ~3,500 Enzyme tests to React Testing Library in 6 weeks (97% automated) using a 4-stage state machine, with a 4-day breadth-first sample/tune/sweep cycle jumping automation from 75% to 97% and engineers finishing the final 3% manually.
- **Shadow parity must match the side-effect boundary.** GitHub Scientist has no candidate timeout protection and runs #clean only for telemetry (never inside #compare), and Envoy RequestMirrorPolicy appends -shadow and discards mirror responses entirely, duplicating mutating writes unless restricted to safe GET routes; both need a bounded-timeout harness and an external response comparator keyed on x-request-id.
- **Strangler Fig cutover requires bake window, throttled review, and decommissioning.** Promote to live traffic only after a sustained bake window (typically 7-14 days) with zero unexpected mismatches; throttle AI PR volume to human reviewer bandwidth (Google rate-limited weekly JUnit3-to-4 CLs across 5,359 files); then remove both the legacy module and the disposable transitional adapter.
