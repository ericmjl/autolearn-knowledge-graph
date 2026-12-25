---
type: "raw-source"
title: "Catching a silent model change with a canary probe in your harness, Blog, SygentAI"
url: "https://sygentai.com/blog/2026-09-30-catching-a-silent-model-change-with-a-canary-probe-in-your-harness"
url_aliases: []
url_sha256: "0fbf8bf4b3d4e609"
fetched_at: "2026-12-25T11:02:03Z"
fetch_status: "ok"
added: "2026-12-25T11:02:03Z"
---

# Catching a silent model change with a canary probe in your harness, Blog, SygentAI

- What this is: Web page from SygentAI, by Samir Sengupta, dated 2026-09-30.
- Topics it supports: [[Loop engineering]], [[Agent design patterns]]
- Why you kept it: Probes on latent reasoning degrade under distribution shift: how do you detect a probe silently decaying after a model swap?
- Link: <https://sygentai.com/blog/2026-09-30-catching-a-silent-model-change-with-a-canary-probe-in-your-harness>

---

Catching a silent model change with a canary probe in your harness
A new open benchmark, livenerf, runs a frozen 90-sample probe against Claude Opus 5.5 once a day for 30 days. The same pattern belongs inside your own agent harness.
How this was made: drafted by an AI model (claude-opus-5) from the sources listed, checked automatically for sources and claims, and published without a person reading it first. SygentAI builds OmniTron, so we have a stake in how agent harnesses are compared. Editorial policy
If you have an agent doing real work against a hosted model, you cannot tell whether the model behind the name has changed unless you measure it yourself. A repository published this week does that measurement for one model, in public, under a pre-registered protocol. It is worth reading as a design document for something small you should be running inside your own harness.
The project is ninjahawk/livenerf, described as "a long-running, deterministic-as-possible benchmark for detecting whether a frontier model gets quietly worse after launch". Its question is narrow: does Claude Opus 5.5 perform worse on a fixed set of items than it did in its launch week. Opus 5.5 shipped on 2026-09-22. The series started on 2026-09-24 at 22:10 UTC, about 2.5 days after launch, and runs once a day for 30 days. Days 1 to 10 are the baseline, then two 10-day comparison windows follow, so the earliest the project can call a regression is around 2026-10-24. As of the README snapshot on 2026-09-29, 6 of 30 days were collected, none missed, with 90 samples per day on the same harness hash (461391b6fce64167) and the same pinned CLI version (2.1.280). The repo shows 353 stars and 39 commits.
A day-0 baseline, then 30 days of the same probe
The interesting engineering choice is what livenerf gives up on. You cannot make these models deterministic: sampling parameters are gone and thinking cannot be turned off. So the project freezes everything else. Frozen prompts, a pinned CLI, exact graders, raw logs kept forever, and drift measured statistically over thousands of samples. It runs on the UK AI Security Institute's Inspect eval framework, and the statistics follow Anthropic's own "Adding Error Bars to Evals" write-up, which the author says leaves nothing homebrew to argue about.
The panel was built by screening 2,336 questions from GPQA Diamond, MMLU-Pro, competition math and AIME 2025 to 2026, four samples each. Opus 5.5 got about 93 percent right on the first try, and 97 percent of the questions were always right or always wrong across the four samples. Those are useless for drift detection: a ceiling item stays at the ceiling until something very large breaks. The 78 questions that were sometimes right became the panel.
That selection has a bias, and the project measured it rather than waving at it. Questions picked for being "sometimes right" look closer to 50/50 than they truly are. On fresh samples their pass rate rose from 54.7 percent to 62.0 percent, so the power calculation uses the fresh rates.
The primary metric is the paired per-item score difference against baseline on that calibrated panel, with clustered standard errors, so item difficulty drops out of the comparison. The secondary metric is the output token count per sample. The author is explicit that this is the signal they care most about: if a model quietly starts thinking less, tokens move before accuracy does.
How to detect model behaviour drift with a canary probe
Most teams do not need a 30-day pre-registered study. They need an early warning that something changed before a customer reports that the agent got worse. The transferable pattern is short:
- Pick items your model gets right some of the time, not all of the time or none of the time. Ceiling and floor items carry no information. livenerf threw away 97 percent of its screened pool for exactly this reason.
- Freeze the prompt, the grader, and the harness. livenerf records a harness hash and a pinned CLI version with every run, so a change in the result cannot be blamed on your own code.
- Log the raw transcript, not the score. A score tells you something moved. The transcript tells you what.
- Record tokens per sample alongside accuracy, and treat tokens as the leading indicator.
- Write down in advance what result would make you act. livenerf pre-registered its decision rule and its sensitivity analysis before collecting data.
Cost is the part people assume is prohibitive, and the repo puts a number on it. One run a day of the whole panel detects an accuracy change of about 7.5 points per 10-day window, for about 3.6 percent of the weekly plan. That is a subscription-scale probe, not a research budget. The v0 series runs on a Claude Max subscription through headless Claude Code (claude -p) with no API key at all, and setup needs Python 3.11 or newer, uv, and a logged-in Claude Code.
Tokens move before accuracy does
The validation run is the most useful table in the repo for anyone sizing their own probe. The project deliberately degraded the model by lowering effort and measured what the instrument saw:
- effort low: 62 percent fewer output tokens, and 8.3 ± 4.5 points of accuracy lost
- effort medium: 26 percent fewer tokens, and 4.2 ± 3.9 points lost
Both accuracy deltas have error bars wide enough to be uncomfortable. Both token deltas are unmissable. If you are instrumenting one number, instrument tokens per sample.
There is a reason this matters even when nobody is doing anything silently. Anthropic's prompting guide for Opus 5.5 says effort is the main control over how much the model thinks, that thinking is always on, and that the default is medium on Opus 5.5 where Opus 5 defaulted to high. It also warns that effort level names do not correspond to the same amount of thinking across models, and that at a given level Opus 5.5 tends to think more per turn than Opus 5, especially at xhigh and max (prompting guide). A migration that changes nothing in your code can change token spend and behaviour in both directions. A probe that was already running tells you which.
The same week produced two more reasons to have a baseline before you change anything: Anthropic shipped Claude Sonnet 5.5 on 2026-09-28, priced identically to Sonnet 5 at $2 per million input tokens and $10 per million output tokens but claimed to need far fewer tokens per task, and OpenAI published GPT 6.1 Sol on 2026-09-29. We have no body text for the OpenAI post and assert nothing about that model.
The limits are the interesting part
livenerf is candid about what its instrument cannot see, and the honesty is the reason to trust the rest. Swapping Opus 5 in for Opus 5.5 was not distinguishable at 99 percent confidence: the measured effect was −3.8 ± 6.3 points of accuracy and −23 percent tokens. A 10-day window has about 2.5 times as many samples as the validation, but the README says that has not been shown to be enough. In other words, a same-family model swap of that size can hide inside this probe.
Two more caveats worth copying into your own thinking. First, the questions themselves are imperfect: a report-only audit of the 78 panel questions plus 2 later excluded found 8 answer keys that look wrong and 30 ambiguous questions. Nothing was dropped, and a pre-registered sensitivity analysis reruns the result without them. That is what you get when you select items a strong model only sometimes answers correctly. Second, the serving path interferes: the safety classifier sometimes answers with Opus 5 or refuses biology and some math questions, so those samples are rejected and counted, and questions it touched are excluded. Also logged: day 5 ran with the budget guard overridden once, recorded in a deviations log.
No Results row exists yet. The table is a placeholder with the baseline marked "collecting", and the first row lands after day 20.
How OmniTron helps
OmniTron is a free agent harness built on DeepSeek Harness (MIT License) and the Cordis plugin framework. It is a developer preview at v0.1.2-alpha, with no security audit yet and compatibility-breaking changes expected before the first tagged release. It runs on Node 22.19+ on Linux, macOS and Windows. Treat everything below as something to try in a side workspace, not something to point at production yet.
The part that maps directly onto a canary probe is the session log. OmniTron holds a runtime invariant it states as "model-visible means logged": anything that reaches a model request is reconstructable from the append-only session log. Persistence is JSONL by default with SQLite as an opt-in, plus a checkpoint policy, projections, full-text search, fork, resume, replay and optional OpenTelemetry export. That is the "raw logs forever" requirement met by the harness rather than by a bespoke eval script, and replay plus fork give you a way to re-examine a suspicious day rather than argue about it.
Freezing the harness is a first-class concept too. A running OmniTron is a plugin tree composed at boot from a profile: bundles in order, then the profile's cordis.patch.yml, then the home-level patch, then any --patch overlays. You can print the composed tree:
dsh --profile web --dump-config
That dump is the artefact to store next to each probe run, the way livenerf stores a harness hash. Shipped profiles are web, headless, sdk, sdk-minimal and acp; headless is the natural one for an unattended daily run.
Scheduling and isolation are available without extra tooling. OmniTron supports session-local schedules: after N seconds, at a time, or every N seconds where N is at least 300, with no cron expressions. The sandbox has three modes, read-only, workspace-write and danger-full-access, backed by bwrap then Landlock on Linux, Seatbelt on macOS, and a restricted token plus ACL on Windows. A read-only probe needs no write access to your workspace at all. Confinement is same-world: it shares the host kernel.
On the model side, OmniTron takes catalog providers such as Anthropic and OpenAI, native-auth providers including Bedrock, Vertex, Azure and Codex, and any custom OpenAI-compatible gateway or local server. Keys are write-only credential references. Model changes apply on the next request, which means you can point the same frozen probe at two providers or two models and compare, and you can route through a gateway you control.
For the interpretation step, ask_user_question lets the model pause for a human decision, plan mode keeps logged state with a reviewed exit, and slash commands run without a model turn. Approvals are one-shot allow/reject from composed answerers and fail closed. If your probe result crosses a threshold, a human decides what happens next.
What we do not know yet
- Whether Opus 5.5 has changed at all. livenerf has 6 of 30 days collected and no Results row; the earliest possible call is around 2026-10-24.
- Whether OmniTron's session-local schedules can carry a 30-day daily series across restarts. The facts we have say schedules are session-local and bounded to N of at least 300 seconds, and they do not describe durability across process lifetimes.
- What a probe of this shape costs to run through OmniTron. The 3.6 percent figure is livenerf's, measured on a Claude Max subscription through headless Claude Code, not on our harness, and we have measured nothing comparable.
- How small a panel can get before it stops detecting anything useful. livenerf needed 78 items screened from 2,336 to reach roughly 7.5 points of sensitivity per window, and it still could not separate an Opus 5 swap. A probe built for one narrow production task may behave differently, and we do not know how.
