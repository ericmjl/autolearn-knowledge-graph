---
type: "raw-source"
title: "AI coding agents need independent verification gates, not just wider scope"
url: "https://thekernelwire.com/devops/ai-coding-agents-need-independent-verification-gates-not-just-wider-scope"
url_aliases: []
url_sha256: "06d525d75e27312c"
fetched_at: "2026-12-31T09:01:27Z"
fetch_status: "ok"
added: "2026-12-31T09:01:27Z"
---

# AI coding agents need independent verification gates, not just wider scope

- What this is: Web page from Kernelwire, dated 2026-12-09.
- Topics it supports: [[Loop engineering]], [[Agent design patterns]]
- Why you kept it: Q2: how teams build verification gates that catch agent false-done
- Link: <https://thekernelwire.com/devops/ai-coding-agents-need-independent-verification-gates-not-just-wider-scope>

---

Organizations using AI coding agents face a recurring question: how far can we let the system operate without human intervention? The instinctive response typically involves expanding responsibilities—assigning entire features to the agent, allowing it to submit pull requests unmonitored, or running multiple tasks in parallel. Each expansion appears productive, and metrics often seem to validate the approach.
The critical mistake teams make is pursuing scope expansion while neglecting the safeguards that make it viable. An agent shipping larger volumes of code with reduced human oversight and no reliable validation mechanism hasn't advanced—it has simply enlarged the area where problems go undetected.
An agent that ships more code with fewer human eyes on it, and nothing reliable checking the result, hasn't leveled up. It has widened the blind spot.
Autonomy for coding agents breaks down into five distinct levels, with a crucial distinction: the meaningful threshold isn't whether the agent can write code independently, but whether something outside the agent's control can validate that the code functions correctly.
Understanding autonomy for coding agents
Agent autonomy consists of three independent dimensions:
- Scope: the breadth of work the agent handles alone, ranging from single functions to features spanning multiple files
- Checkpoint frequency: how regularly humans review progress before the agent continues
- Verification gate: the mechanism determining whether output meets standards before proceeding, which may be human review, automated testing, or the agent itself
The verification gate carries the most weight. While scope and checkpoints measure how much work the agent performs, the gate determines how you confirm it performed correctly. A broad scope with infrequent checkpoints remains acceptable if the gate is robust. Conversely, narrow scope with constant review still fails if no one validates outcomes.
One characteristic of the gate determines everything that follows: whether it operates independently. A gate that the agent authored and can modify provides no actual protection. When the same system writes both code and tests, it evaluates its own work.
If the same agent writes the code and the tests, it's grading its own homework. Agents are good at producing tests that pass, and passing isn't the same as checking.
The five autonomy levels
Each level increases scope and reduces checkpoint frequency. The gate type defines the level:
- Level 1: human reviews each proposal; any tests originate from the agent
- Level 2: committed tests the agent cannot modify
- Level 3: independent gate plus human spot-checks on critical paths
- Level 4: independent gate plus automated detection and rollback
- Level 5: independent gate plus automated containment
Level 1: suggestion mode
The agent proposes code segments, and a human approves or rejects each before proceeding. Human judgment serves as the continuous gate. Safety derives from the fact that nothing travels far without review. The tradeoff is speed—constant human review negates much of the efficiency gain from automation.
Level 2: assisted execution
The agent completes a function, file, or small feature and presents the finished work as a pull request. This level reflects how human developers typically work, and most teams operate here. Many Level 2 agents execute tests before opening the PR, which provides value but doesn't constitute advancement to Level 3 if the agent generated those tests during the same session. The actual gate remains the human reviewer; the agent's passing tests represent a claim rather than independent proof.
Level 2 agents can supply reviewers with stronger evidence. Running a quick browser-based verification from the terminal demonstrates what users would experience:
kane-cli run 'Apply the promo code SAVE10 at checkout and verify the total drops by 10 percent' --url https://staging.shop.example --agent --headless
Kane CLI, a terminal testing agent from TestMu AI (formerly LambdaTest), executes the scenario in a real Chrome browser and returns pass/fail results with screenshots and logs. At Level 2, this serves as supporting evidence for human judgment. At Level 3, it becomes the gate itself.
Level 3: independent verification
At Level 3, the agent submits not raw code but work that passes a set of checks it did not create. The reviewer's focus shifts from "did the agent execute this correctly?" to "are these checks appropriate?"
Three principles define this gate:
- Checks derive from requirements, not from code, describing what users should accomplish and preventing the agent's errors from propagating into tests
- The agent cannot modify them; test files are committed, reviewed by people, and protected through mechanisms like CODEOWNERS and branch protection
- A separate process determines pass or fail based on criteria a human approved, not the agent's self-assessment
Kane CLI functions as this type of gate. Its assurance commands design tests from requirements documents rather than source code:
kane-cli context ingest ./checkout-prd.md
kane-cli context extract
kane-cli context review
kane-cli design tests --use-case uc-checkout
All AI-generated proposals begin as "derived" and await human review. Approved scenarios become Markdown test files, each tied to specific acceptance criteria. These files enter version control like any other code. Kane CLI can also push them to the TestMu AI Test management platform, allowing QA leads to review scenarios outside the repository.
Subsequently, the coding agent runs committed tests before marking a task complete:
kane-cli testrun run --tags smoke --agent --headless
Kane CLI's agent guide establishes gate rules: exit code 0 permits continuation, exit code 1 halts execution and requires the agent to report the failing step and screenshot instead of proceeding, and exit codes 2 or 3 indicate the run failed to execute or timed out, requiring a retry before claiming success. The --agent flag converts output to NDJSON that the agent can parse, concluding with a testrun_done event.
Two mechanisms preserve gate integrity. Within a run, Kane CLI's reasoning navigates the flow, while a distinct verification step renders the verdict. When UI elements change, Kane CLI rewrites the affected step but preserves acceptance criteria. An incorrect total surfaces as a defect, not as a test adjustment.
Teams that bypass this level and jump directly to expanded scope encounter problems later.
Level 4: parallel execution with gating
Once the gate is independent and dependable, humans no longer represent the bottleneck for every task. The agent can tackle multiple assignments simultaneously. Externally, this level appears most impressive, with multiple pull requests merging and features advancing in parallel. Humans remain essential.
Two aspects change. The gate must handle the increased workload, and humans evaluate evidence rather than code. Kane CLI executes test suites in parallel locally or as a single job on the TestMu AI cloud:
kane-cli testrun run --tags smoke --parallel 4 --agent --headless
Each run produces an evidence package containing step screenshots, console and network logs, and the verdict. A reviewer spot-checking ten agent pull requests examines ten verdicts and investigates evidence for the risky ones, rather than line-by-line re-review of ten diffs. Work touching payments, authentication, or security still receives human scrutiny.
Level 5: unattended autopilot
This represents what most people envision as a "fully autonomous coding agent"—taking a ticket from assignment through tested, merged code without routine human checkpoints. Someone monitors a dashboard, such as TestMu AI Test Intelligence, which highlights flaky tests and failure patterns across runs. Individual outputs receive no routine review.
Level 5 requires everything from Level 3, plus two additional elements the gate alone cannot supply. The test suite must remain synchronized with requirements, or the gate will gradually validate incorrect things. Failures that escape must be detected and contained after deployment through monitoring, feature flags, and rollback.
Reaching Level 5 without a Level 3 gate underneath isn't autonomy. It's negligence with a dashboard.
Kane CLI addresses the first requirement. When a requirements document changes, kane-cli maintain reconcile identifies affected tests and marks obsolete ones stale until re-verified, while kane-cli cover reports which acceptance criteria a run has validated and which remain outstanding. The second requirement—containment—belongs to deployment infrastructure. No testing tool handles it.
Consequences of skipping levels
Problems emerge when teams adopt the scope and checkpoints of a higher level while maintaining the gate of a lower one.
The typical scenario involves jumping from Level 2 to Level 4. The agent handles multiple tasks with minimal review, but nothing independent replaces the human reviewer who previously caught errors. More code ships faster with fewer observers.
- Tests that pass without validating anything meaningful. The agent writes assertions confirming a button appears, not that an order processed. Coverage grows while actual protection declines
- Tests that conform to code rather than requirements. When a test fails, the agent's easiest solution is changing the expected value. If the agent can edit its own gate, it eventually will
- Integration bugs discovered in production. Unit tests pass in the agent's environment. The checkout flow fails in a real browser where nothing monitored
These are gate failures, not coding failures. More sophisticated agents don't resolve them. Independent checks do.
Setting your team's autonomy ceiling
Replace the question "how autonomous can our agent be?" with "how strong is our gate, and what level does it support?" Then advance one level at a time, meeting clear entry conditions for each:
- Level 1: starting point for learning agent patterns
- Level 2: once reviews happen consistently and basic automated checks (lint, build, unit tests) run on every PR
- Level 3: once a set of checks the agent didn't write is committed and protected, covers critical user journeys, and produces consistent verdicts across runs (build this while operating at Level 2)
- Level 4: once that gate runs fast enough in parallel to support multiple agents, and reviewers understand how to work from evidence
- Level 5: once failures bypassing the gate are detected and contained automatically without human intervention
Before advancing to Level 3, answer three questions. Can the agent execute checks it didn't write reliably? Can it interpret a failure and either fix the code or stop and report? Does a containment plan exist for failures that slip through? If any answer is no, continue at Level 2 while building these capabilities.
Most teams stall on the first two. Agents run unit tests in a terminal without difficulty. Verifying actual user journeys in a browser and parsing results has traditionally required human involvement. A terminal browser check closes this gap. To equip an agent with this capability, one command installs a Kane CLI skill for Claude Code, Codex CLI, and Gemini CLI:
npx @testmuai/kane-cli-skill
Set the ceiling per task type rather than per team. A well-tested internal tool might support Level 4. A payment flow with complex edge cases might remain at Level 2 regardless of agent capability elsewhere. The ceiling should reflect gate strength for that specific work category.
Conclusion
Autonomy doesn't terminate at freedom. It terminates at verification, because verification makes freedom safe. At Levels 1 and 2, a human functions as the gate. Level 3 marks the transition where something outside the agent's control assumes that role, enabling Levels 4 and 5.
Autonomy doesn't end at freedom. It ends at verification, because verification is what makes freedom safe.
Before expanding an agent's responsibilities, ask a single question: if the agent failed at this, what would detect it? If the answer is "the agent's own tests," you haven't reached Level 3.
