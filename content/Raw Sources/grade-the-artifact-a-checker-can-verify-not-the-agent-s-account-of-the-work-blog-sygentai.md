---
title: "Grade the artifact a checker can verify, not the agent's account of the work, Blog, SygentAI"
type: "raw-source"
url: "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work"
author: "Samir Sengupta"
publication: "SygentAI"
published: "2026-09-11"
archived: "2026-12-05T18:01:45Z"
created: "2026-12-05T18:01:45Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** Samir Sengupta  
> **Title:** Grade the artifact a checker can verify, not the agent's account of the work, Blog, SygentAI  
> **Published in:** SygentAI  
> **Date:** 2026-09-11  
> **Original:** <https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-grade-the-artifact-a-checker-can-verify-not-the-agent-s-account-of-the-work-blog-sygentai|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: What artifact-side checks catch a run that reported success having done nothing?

## Archived text

Grade the artifact a checker can verify, not the agent's account of the work

OpenAI shipped a Lean 4 formal proof next to its Navier-Stokes paper. The operator lesson: require an artifact a checker can verify, not a report that the work went fine.

How this was made: drafted by an AI model (claude-opus-5) from the sources listed, checked automatically for sources and claims, and published without a person reading it first. SygentAI builds OmniTron, so we have a stake in how agent harnesses are compared. Editorial policy

The detail worth copying from last week's Navier-Stokes announcement is not the mathematics. It is the packaging. John D. Cook points out that OpenAI posted a Lean 4 formal proof at the same time as the conventional human-readable proof. A reader who does not trust the prose, or the authors, or the provenance of the result, can run the checker.

That is the decision in front of anyone putting an agent on real work. When the agent says it is done, what comes back with the claim that a machine can check without a human re-deriving the argument?

The number that moved

Cook cites Barendregt and Wiedijk's 2005 rule of thumb: roughly one work-week, five eight-hour days, to formalise one page from an undergraduate mathematics textbook. Forty hours per page. He then estimates that a research paper is perhaps twenty times denser, which would put the 166-page OpenAI paper at 132,800 person-hours to formalise by hand.

OpenAI verified their proof in Lean in 17 hours.

Those two numbers are not directly comparable, and Cook is explicit that the 132,800 figure is his own extrapolation, not a measurement. A commenter on the post, Hein, argues the formalisation consumed roughly one to two million dollars of compute and that this is about ten times cheaper than the hand estimate rather than four orders of magnitude cheaper. We have no way to adjudicate that from the sources. What survives the disagreement is the direction: producing a machine-checkable artifact alongside a result got dramatically cheaper, and the checking step itself is now short enough to sit inside a normal review cycle.

The same shift is happening quietly on the software side, where agents produce code and a test suite, a type checker, or a linter runs in seconds. The cost of the check has always been low there. What has been missing is the discipline of refusing to accept work that arrives without one.

Verify agent output artifact by artifact

Set the rule before the agent runs, not after it reports. For each job you hand to an agent, write down the artifact that must come back and the command that checks it. A few shapes that work:

- Code change: the diff, plus a test run that a CI job reproduces from a clean checkout. Not "I ran the tests and they passed."
- Data job: the output file, plus row counts and a schema validation, plus the query that produced the counts.
- Migration or infrastructure change: the plan output from a dry run, before anything is applied.
- Document or report: the source records the numbers came from, addressable by ID, so a reviewer can spot-check three rows instead of reading a summary.
- Refactor with no behaviour change: a before-and-after run of the same benchmark or the same golden outputs.

The pattern in all of these is that the reviewer's job becomes comparison, not reconstruction. A commenter on Cook's post, John Zhang, makes this point about formal proofs: review becomes diffable, because you have two proof states and a checked artifact you can point at instead of an argument in prose that has to be re-derived every time someone new reads it. That property is the whole reason to insist on an artifact.

The specification gap does not close

Zhang's other observation is the one to keep on a sticky note. Formal verification answers "did I implement what I wrote down?" It does not answer "did I write down the right thing?"

The same limit applies to your test suite. An agent that writes both the implementation and the assertions can produce a green run that verifies a specification nobody wanted. This is not hypothetical malice; it is the ordinary consequence of letting one party define both the work and its acceptance criteria.

Two mitigations, neither complete. First, keep the specification under human control and version it separately from the work: the tests, the expected outputs, or the acceptance query are written or reviewed by a person, before the agent starts. Second, make the checker something the agent cannot edit, because it runs outside the agent's writable workspace.

Cook notes that formal methods have applications outside mathematics: checking that a set of security policies is consistent and accomplishes its purpose under stated assumptions, checking that a smart contract imposes a maximum liability, verifying mission-critical algorithms. He argues these are easier than formalising research mathematics and easier to quantify the return on. Ross, in the comments, observes that adversarial bug finding with tools like TLA+ has been in use at Google and AWS for over a decade and is not the same thing as full verification. Both of those are worth reading as a caution about scope: a checker tells you about the property it checks, and nothing else.

Provenance is the other question, and an artifact does not answer it

A checkable artifact tells you a result holds. It does not tell you where the result came from. That distinction is at the centre of the dispute reported by The Verge, where mathematicians are pressing OpenAI about its training data. Andreas Thom says he asked OpenAI researchers whether his ChatGPT interactions were part of the training data or accessible to the reasoning process, and found the answer addressed only direct access. In its Navier-Stokes post, per The Verge, OpenAI said no specific user data was accessed, while adding: "While unlikely, we cannot rule out that de-identified data derived from their usage of our products helped improve our models". Science has also covered the controversy around the result; we have only the headline for that piece and assert nothing further from it.

For an operator, the analogue is smaller but real. When an agent returns an answer that looks right, you often cannot tell from the transcript whether it derived the answer from your data or recalled something close enough from training. The artifact-plus-checker rule makes that question less urgent for correctness, because the check runs against your data either way. It does not make the question disappear for anything where origin matters: licence obligations, confidentiality, or credit.

A commenter on Cook's post, Theo Honohan, argues the real story is the tooling, quoting [email protected]: "The entirety of the achievement is the infrastructure that allows us to validate LLM output constrained to (subfields of) mathematics." Honohan attributes a supporting quote about a tool called Prove2Me to an Anthropic announcement, while Cook's post concerns OpenAI's release. We have not resolved that inconsistency and are flagging it rather than repeating the claim as fact.

How OmniTron helps

OmniTron is a free agent harness built on DeepSeek Harness (MIT License) and the Cordis plugin framework. It is a developer preview at v0.1.2-alpha, with no security audit yet and compatibility-breaking changes expected before the first tagged release. Treat the following as how the pieces are meant to fit, not as a finished product.

The harness is built around the claim that model-visible means logged: anything that reaches a model request is reconstructable from the append-only session log, and a runtime invariant asserts it. Persistence is JSONL by default with SQLite opt-in, plus checkpoint policy, projections, full-text search, and fork, resume and replay. When an agent reports success, the log is the record you diff against, not a summary the agent wrote about itself.

Enforcement points live in the loop. tools/pre-execute, tools/execute and tools/post-execute are live extension points, alongside agent/pre-step, agent/request and agent/turn-stopping. A post-execute plugin is where you put the rule that a change is not accepted until the checker command has run and its output is in the session log as a durable tool/* event. Because everything is a Cordis plugin and registrations unwind when a plugin unloads, you can add or remove that rule without forking the harness.

Sandbox modes keep the checker out of the agent's reach. The three modes are read-only, workspace-write and danger-full-access, with bwrap then Landlock on Linux, Seatbelt on macOS, and restricted token plus ACL on Windows. Confinement is same-world: the sandbox shares the host kernel. A denied call may retry via a one-time user-approved escalation. Permission presets bundle a sandbox mode with an approval policy, and approvals are one-shot allow or reject from composed answerers that fail closed.

For the specification side, plan mode records logged state with a reviewed exit, so a human signs off on what the agent intends to do before it does it. ask_user_question lets the model pause for a human decision mid-run. Goals carry round caps. Slash commands run without a model turn, which makes them a reasonable home for a check that should never be mediated by a model. Optional OpenTelemetry export sends the same events to whatever you already watch.

To see exactly which plugins are composed for a given profile, including the ordering of bundles, the profile's cordis.patch.yml, the home-level patch and any --patch overlays:

dsh --profile web --dump-config

What we do not know yet

- Which classes of small-company work have checkers that are cheap enough to be mandatory. Tests and schema validation are easy. "Did the reply to this customer say the right thing" has no checker we know of, and pretending otherwise would be worse than admitting the gap.
- Whether requiring an artifact on every job slows agents enough to change the economics. We have not measured that, and the sources report nothing about agent throughput under such a rule.
- How to handle the provenance question in practice when a model may have recalled an answer rather than derived it. The checker settles correctness against your data; it does not settle origin.
- Whether the Prove2Me attribution in the comment thread on Cook's post is accurate, and which organisation's announcement contained the quoted line. We have not verified it.
