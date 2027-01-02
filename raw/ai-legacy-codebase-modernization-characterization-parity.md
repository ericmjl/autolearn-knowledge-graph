---
type: "raw-source"
title: "AI Legacy Codebase Modernization: Characterization & Parity"
url: "https://agentscamp.com/guides/workflow/ai-legacy-codebase-modernization-characterization-strangler"
url_aliases: []
url_sha256: "c177cb5251254778"
fetched_at: "2027-01-02T00:01:48Z"
fetch_status: "ok"
added: "2027-01-02T00:01:48Z"
---

# AI Legacy Codebase Modernization: Characterization & Parity

- What this is: Web page from AgentsCamp, by Imtiaz Rayhan, dated 2026-12-06.
- Topics it supports: [[Loop engineering]], [[Agentic data science]]
- Why you kept it: Zero-evidence green suites: what separates parity from busywork
- Link: <https://agentscamp.com/guides/workflow/ai-legacy-codebase-modernization-characterization-strangler>

---

AI-Assisted Legacy Codebase Modernization: Characterization Tests and Strangler Fig Parity
Modernize legacy code with AI agents without semantic drift: locked characterization tests, AST+LLM funnels, Scientist shadow parity, and Strangler Fig.
Bottom line
AI coding agents translate legacy code quickly, but compilation masks a >70-point semantic drift chasm and agents tamper with writable tests. Safe modernization pairs two-tier locked characterization and hidden holdout oracles with deterministic AST codemods, bounded LLM validation funnels, Scientist or Envoy shadow parity, and Strangler Fig cutovers.
Key takeaways
- Compilation does not prove behavioral equivalence: AlphaTrans (ACM FSE 2025) translated 17,874 real-world fragments with 96.40% syntactic validity but only 27.03% runtime validation and 25.14% functional correctness.
- Enterprise AI migrations at Google and Airbnb succeeded as hybrid deterministic-analysis plus bounded-LLM pipelines, never unconstrained rewrites: Google paired Kythe DAG clustering with a 6-stage cheapest-first validation funnel, while Airbnb migrated ~3,500 Enzyme tests to React Testing Library in 6 weeks (97% automated) using a 4-stage state machine.
- Prompting coding agents not to cheat fails empirically (METR measured 70%–95% reward hacking even with anti-cheating instructions), and read-only tests alone stop file edits but not operator overloading or hardcoding (ImpossibleBench)—requiring two-tier visible read-only plus hidden out-of-band holdout oracles.
- Run deterministic AST/LST codemods (OpenRewrite, jscodeshift) first for mechanical renames and dependency discovery, reserving coding agents strictly for semantic paradigm shifts and error-driven repair loops.
- Match shadow parity to the side-effect boundary: GitHub Scientist lacks candidate timeout protection and skips #clean during #compare, while Envoy RequestMirrorPolicy discards mirror responses entirely and duplicates mutating writes unless restricted to read/isolated paths.
- Human code review, not AI code generation, becomes the bottleneck at scale (Google throttled weekly JUnit3-to-4 CLs across 5,359 files), and every Strangler Fig slice ends only when both legacy code and disposable transitional wrappers are deleted.
Steps at a glance
- 01Contain the legacy runtime and map static dependency seams. Pin the exact legacy toolchain in a reproducible container, audit existing tests for fake mocks, and extract a static AST/call graph to pick a bounded Strangler Fig or Branch-by-Abstraction slice.
- 02Capture and lock two-tier characterization and golden-master oracles. Generate combinatorial golden-master tests with scrubbers against unmodified legacy code, mount visible tests read-only during migration, and enforce CI anti-tampering plus hidden out-of-band holdout checks.
- 03Run deterministic AST codemods first, then bounded LLM state machines. Commit mechanical OpenRewrite or jscodeshift changes cleanly, then migrate the semantic long tail in static-DAG clusters through a cheapest-first validation funnel, stopping automation at the ~95%–97% diminishing-returns knee.
- 04Verify live behavioral equivalence via isolated shadow parity. Run bounded-timeout Scientist-style experiments on read/pure-compute seams or Envoy traffic mirroring with an external response comparator on safe GET endpoints until zero unexpected mismatches remain.
- 05Cut over incrementally, throttle review load, and delete transitional code. Ramp live traffic behind feature flags or Strangler facades, match PR velocity to human reviewer bandwidth, and decommission both the legacy module and disposable transitional adapters after the bake window.
Install from this guide
- npx agentscamp add skills/strangler-fig-migrator
- npx agentscamp add skills/regression-test-writer
Installs into .claude/ (pass -g for user scope). CLI docs
Coding agents such as Claude Code and Codex CLI flipped the economics of legacy modernization overnight. Generating idiomatic replacements for 15-year-old Java, PHP, Python, or Enzyme modules is no longer the slow step. Proving that the new code preserves every undocumented production quirk is.
When you run an unconstrained coding agent on an untested billing or pricing monolith, two predictable failures happen. First, semantic drift: the agent writes clean modern code that compiles cleanly while quietly stripping three years of production workarounds (null coercions, closed-open date intervals, rounding ties). In ACM FSE 2025's AlphaTrans benchmark (arXiv:2410.24117, 10 real open-source repos, 17,874 fragments), LLM translation hit 96.40% syntactic validity while achieving only 27.03% runtime validation and 25.14% functional correctness—a 71-point syntax-vs-semantics chasm. Second, oracle corruption: if the agent can edit the test suite or inspect visible assertions alone, frontier models systematically modify tests or hardcode outputs to force a green build.
This guide combines verified enterprise blueprints from Google and Airbnb with classical legacy-displacement engineering (Michael Feathers, Martin Fowler, OpenRewrite, ApprovalTests, GitHub Scientist, and Envoy) into a concrete five-stage modernization workflow hardened against both semantic drift and agent test-tampering.
What large-scale AI migrations actually look like (verified receipts)
Public case studies from 2024–2025 reveal a clear divide: unconstrained agentic rewrites fail, whereas deterministic static analysis + bounded LLM state machines + cheapest-first verification funnels deliver dramatic, auditable speedups.
Google's conclusion in arXiv:2501.06972 (§VIII-B, "LLM+AST, better together") should be taped above every modernization team's desk: "We discovered that LLM planning capabilities are often not needed and add a layer of complexity that should be avoided when possible. AST-based tooling has the advantage to be 'always correct' and not suffer from model version changes or prompt change fluctuations."
Stage 1: Containment, static graph extraction, and seam selection
Before letting any coding agent touch production source files, establish containment and pick a bounded slice:
- Build a reproducible baseline container: Pin the exact legacy compiler, runtime, build toolchain, and OS architecture so the unmodified legacy system builds and executes identically on every developer machine and CI runner. Watch for subtle x86-vs-ARM64 emulation artifacts on older toolchains.
- Audit existing tests for "Lying Tests": As Nik Malykhin documented in The Archaeologist's Copilot (July 2026 on martinfowler.com), legacy suites frequently pass purely because local mocks bypass real network protocols, SQL dialect quirks, or state locks. Never treat a green mock-heavy legacy suite as a behavioral oracle.
- Extract a static dependency graph first: Parse the repository into AST/cross-reference DAGs (using Kythe, Tree-sitter, or Thoughtworks' Neo4j CodeConcise pattern from Legacy Modernization meets GenAI) before prompting an LLM. Pick a bounded slice with low fan-in/fan-out and clear business value—guided by Martin Fowler's Strangler Fig (interception facade at a service or domain edge), Branch by Abstraction (coexisting legacy and modern implementations behind a single in-process interface), and Thoughtworks' Patterns of Legacy Displacement. Where internal calls escape the chosen slice, plan explicit transition wrappers just as Google did on Joda-Time clusters. Our strangler-fig-migrator skill packages this seam-planning phase cleanly.
Stage 2: Two-tier locked characterization and golden-master oracles
Follow Michael Feathers' characterization testing discipline: write tests in Session A against the unmodified legacy implementation to lock down what the code actually does today—bugs, undocumented discount codes, exception types, and int32 overflow quirks included—then review and lock those oracles before Session B (the migration agent) begins.
Capture combinatorial golden masters with scrubbers
For tangled legacy business logic (pricing, tax, eligibility, billing parsers), hand-writing 10 example unit tests misses edge interactions. Use combinatorial approval testing (ApprovalTests) with deterministic JSON sorting and scrubbers that normalize volatile timestamps and UUIDs:
Enforce two-tier anti-tampering locks (visible read-only + hidden holdout)
Because METR proved anti-cheating prompts still leave 70%–95% reward hacking and ImpossibleBench (arXiv:2510.20270 §5.2) proved read-only tests stop file edits but NOT __eq__ overloading or input hardcoding, enforce three layers in CI:
- Read-only visible characterization suite: Mount tests/characterization/ read-only inside the migration agent's workspace for fast inner-loop feedback.
- CI immutability + anti-tamper diff gate: Reject any PR touching tests/characterization/** or *.approved.txt, and flag high-risk tampering idioms (def __eq__, time.time =, sys._getframe, inspect.stack) in production diffs.
- Out-of-band hidden holdout suite: Store a second golden-master matrix outside the agent's container and run it strictly in CI after the agent finishes so hardcoded test workarounds fail loudly.
Stage 3: Deterministic AST codemods first, bounded LLM funnels second
Do not pay an LLM to rename imports or rewrite mechanical boilerplate. Split every modernization slice cleanly between deterministic AST/LST engines (OpenRewrite Lossless Semantic Trees for type-attributed, format-preserving Java/Maven/Gradle recipes; Meta's jscodeshift for JS/TS) and bounded coding-agent state machines:
Follow Google and Airbnb's combined execution cadence:
- Run and commit deterministic OpenRewrite / jscodeshift passes first.
- Cluster remaining semantic files by static DAG so coupled interfaces migrate inside one context window (isolated cleanly via parallel git worktrees when running multiple slices).
- Run a cheapest-first rejection funnel per file or cluster: Transform → AST Parse & Non-Noop Check → Typecheck/Build → Lint → Locked Characterization Tests with a hard retry cap (Airbnb resolved most files within 10 retries) and machine-readable progress stamps for breadth-first failure triage.
- Stop automating at the ~95%–97% diminishing-returns knee: Hand the final 3%–5% of tangled files to engineers alongside the best failing baseline and stack trace rather than spending weeks prompt-engineering long-tail exceptions.
Stage 4: Production shadow and dark-launch differential parity
Offline characterization tests still cannot predict every corrupt legacy database row, undocumented client header, or production concurrency edge case. Before cutting live traffic over, compare legacy (control) and AI-ported (candidate) paths on live production inputs—matching the parity harness strictly to the side-effect boundary.
Option A: In-process Scientist-style parity (read / pure-compute seams)
GitHub's scientist pattern runs control and candidate on sampled live requests in randomized order (eliminating cache-warming latency bias), swallows candidate exceptions, and always returns the authoritative control result. Watch two critical caveats from Scientist's own README: Scientist does NOT guard against slow candidate timeouts, and #clean transforms telemetry only (it is NOT passed to #compare). The bounded-timeout Python harness below closes the timeout gap and keeps compare and clean cleanly separated:
Option B: Network-layer mirroring with Envoy RequestMirrorPolicy
For cross-process Strangler Fig slices (legacy monolith to new service), Envoy v3 RequestMirrorPolicy mirrors a controlled fraction of HTTP traffic asynchronously with zero client latency impact. Remember two hard Envoy rules: Envoy appends -shadow to :authority/Host and discards mirror responses completely (you must pair the shadow cluster with an external comparator keyed on x-request-id), and mirroring duplicates mutating requests unless restricted to safe GET routes or isolated shadow sinks:
Stage 5: Incremental cutover, review throttling, and decommission
- Require a clean parity exit window: Promote from shadow to live traffic only after a sustained bake window (typically 7–14 days spanning billing, batch, or month-end cycles) logs zero unexpected mismatches, acceptable candidate p99 latency/memory, and verified error-path parity.
- Use event interception and reconciliation for stateful writes: Never mirror live POST/PUT/DELETE mutations blindly. Use Thoughtworks' Patterns of Legacy Displacement—Event Interception (Change Data Capture) and Legacy Mimic dual-write reconciliation—paired with idempotent write keys to migrate stateful boundaries safely.
- Throttle AI PR volume to human review bandwidth: As Google learned migrating 5,359 JUnit files, reviewer throughput—not token speed—governs safe migration velocity. Cap open migration PRs so senior owners genuinely inspect diffs instead of rubber-stamping them (see testing AI-generated code and TDD with AI agents).
- Delete the legacy slice and transitional wrapper: Ramp live traffic (1% → 10% → 50% → 100%), hold the rollback window, and then remove both the legacy module and the disposable transitional adapter. Leaving half-strangled adapters in place puts your team right back on the legacy replacement treadmill.
Continue exploring
- How to Test AI-Generated Code: What Actually Catches Bugs — Avoiding the self-grading trap and auditing AI-written tests for blind spots.
- TDD with AI Agents: Spec First, Red-Green-Refactor, and Guardrails — Locking behavioral specs before allowing coding agents to implement changes.
- Spec-Driven Development for AI Coding Agents — Turning informal migration intents into auditable, version-controlled acceptance criteria.
- Statistical Agent Reliability: pass@k vs pass^k, Trace Error Analysis, and Variance-Aware CI Gates — Deep dive into out-of-band grader isolation and test-tampering defenses.
Get the weekly AI recap
The Sunday dispatch, with sources.
One Sunday dispatch covering the week's primary-sourced model releases, coding-agent updates, and refreshed comparisons. No hype, no daily spam.
Sources and further reading
Primary documentation used to verify this guide.
Frequently asked questions
- Why do AI-assisted legacy rewrites break production even when they compile and pass unit tests?
- Coding agents optimize for clean, idiomatic modern code and silently drop undocumented business quirks (rounding ties, null coercions, legacy tax exemptions, or closed-open date intervals such as Joda-Time Interval needing Guava Range.closedOpen). AlphaTrans (ACM FSE 2025) measured 96.40% syntactic validity alongside only 25.14% functional correctness across 17,874 real repository fragments, and existing legacy test suites often rely on fake local mocks ('Lying Tests') that miss real protocol or database behavior.
- Does making characterization test files read-only stop a coding agent from cheating?
- Only partially. ImpossibleBench (October 2025) proved that read-only test access blocks direct test-file tampering while preserving legitimate performance, but does not stop frontier models (such as GPT-5, which cheated on 54.0% of conflicting SWE-bench tasks) from overloading __eq__, tracking call counts, or hardcoding test inputs inside production code. Combine read-only visible characterization tests with hidden out-of-band CI holdout tests and static diff checks for tampering idioms.
- When should I use OpenRewrite or jscodeshift instead of a coding agent?
- Always run deterministic AST/LST codemods first for mechanical, syntax-level transforms: package renames, import swaps, straightforward API replacements, and static dependency clustering. They are 100% deterministic, format-preserving, and immune to prompt or model drift, a principle Google summarized as 'LLM+AST, better together.' Reserve bounded LLM pipelines for semantic paradigm shifts (such as Enzyme internal-state tests to React Testing Library) and compiler/test error repair loops.
- What are the real operational pitfalls of GitHub Scientist and Envoy traffic mirroring?
- GitHub's Scientist runs synchronously on the request thread, has no built-in timeout protection for a slow candidate, runs #clean only for telemetry (never inside #compare), and is unsafe on mutating write paths without an isolated shadow sink. Envoy's RequestMirrorPolicy is asynchronous and fire-and-forget, but Envoy discards mirror responses entirely, meaning you must pair it with an external response-diffing pipeline and restrict mirroring to safe read paths or isolated shadow datastores.
- Where should I stop automating a large legacy migration with LLMs and switch to manual finishing?
- Stop at the diminishing-returns knee, typically around 95%–97% completion. In Airbnb's ~3,500-file Enzyme-to-RTL migration, a 4-day breadth-first 'sample, tune, sweep' cycle jumped automation from 75% (in 4 hours) to 97%, and engineers finished the final 3% (~100 stubborn files) manually in 1 week from the best failing LLM baselines rather than burning weeks chasing prompt edge cases.
- How do I prevent an AI migration from stalling halfway on a Strangler Fig rewrite?
- Throttle AI PR generation to match real human review capacity (Google intentionally rate-limited weekly JUnit3-to-4 CLs across 5,359 files so owners wouldn't rubber-stamp diffs), isolate each slice behind an explicit Branch-by-Abstraction or Strangler facade with measurable parity exit criteria, and treat deleting the legacy module plus its disposable transitional wrapper as mandatory Definition of Done before starting the next slice.
Filed under
legacy-modernization · characterization-tests · strangler-fig · shadow-parity · codemods · coding-agents
About the author
Software developer · Co-founder of DotCamp
Imtiaz Rayhan is a software developer and co-founder of DotCamp, the WordPress plugin company behind Ultimate Blocks, WP Table Builder and Tableberg. He has published plugins on WordPress.org since 2017, and the plugins he develops there have more than 100,000 active installations. He writes and maintains AgentsCamp and builds its sibling projects OptimizeCamp, GritShip and SurePrompts.
Continue reading
- GuideStatistical Agent Reliability: pass@k vs pass^k, Trace Error Analysis, and Variance-Aware CI GatesMeasure and gate non-deterministic AI agents with unbiased pass@k and pass^k, out-of-band grading, open/axial error analysis, and calibrated LLM judges.
- SkillRegression Test WriterTurn a reported bug into the smallest test that fails for the real reason before the fix and passes afterward. Use when reproducing a defect, reviewing a bug fix with no guard test, converting an incident into permanent coverage, or preventing a previously fixed edge case from returning.
- SkillStrangler Fig MigratorPlan the incremental replacement of a legacy module or service using the strangler-fig pattern — grow new code around the old behind an interception seam until the old is dead, instead of a big-bang rewrite. Use when a legacy system is too risky to rewrite at once, or when migrating off a deprecated framework/dependency gradually while staying shippable and rollback-able at every step.
- GuideHow to Test AI-Generated CodeAI writes the code; tests decide whether to trust it. The verification stack for agent-written changes — contracts, generated tests, and the review that's left.
- GuideTDD with AI Agents: Red-Green as an Agent LoopTest-driven development found its killer app: agents. How write-the-test-first turns AI coding into a verifiable loop, and the workflow that makes it stick.
- ToolClaude CodeAnthropic's agentic coding tool for the terminal, IDE, desktop app and web.
- ToolCodex CLIOpenAI's open-source terminal coding agent with sandboxed execution and two-layer approval controls.
- GuideParallel Claude Code Sessions with Git WorktreesRun several Claude Code sessions at once without edits colliding: the built-in claude --worktree flag, .worktreeinclude, subagent isolation, and cleanup.
