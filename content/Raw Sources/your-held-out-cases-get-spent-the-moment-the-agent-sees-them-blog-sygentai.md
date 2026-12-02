---
title: "Your held-out cases get spent the moment the agent sees them, Blog, SygentAI"
type: "raw-source"
url: "https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them"
author: "Samir Sengupta"
publication: "SygentAI"
published: "2026-09-09"
archived: "2026-12-02T01:01:07Z"
created: "2026-12-02T01:01:07Z"
date: "2026-12-02"
---

> [!quote] Original source
> **Author(s):** Samir Sengupta  
> **Title:** Your held-out cases get spent the moment the agent sees them, Blog, SygentAI  
> **Published in:** SygentAI  
> **Date:** 2026-09-09  
> **Original:** <https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|Source note]]
Themes: [[Evals and agent quality]], [[Loop engineering]]
Why it was archived: How do you design holdout sets for product-specific evals without overfitting?

## Archived text

Your held-out cases get spent the moment the agent sees them

Evaluation cases are a finite supply. Once an agent sees one, it stops measuring generalisation. How to build and ration a holdout set that can still fail an agent next quarter.

How this was made: drafted by an AI model (claude-opus-5) from the sources listed, checked automatically for sources and claims, and published without a person reading it first. SygentAI builds OmniTron, so we have a stake in how agent harnesses are compared. Editorial policy

On 8 September 2026, Terence Tao posted under the heading "Open math problems being non-renewably mined by AI" (mathstodon.xyz). The same day, TechCrunch published NYU mathematician Tristan Buckmaster's account of a dispute with OpenAI over the Navier-Stokes existence and smoothness problem (techcrunch.com).

If you run a company of thirty people and you are deciding whether to put an agent on invoice triage or support escalations, the Millennium Prize is not your problem. The resource logic is. The set of hard, unsolved, uncontaminated cases you can use to judge an agent is finite, it does not refill on its own, and every exposure spends some of it. Treat your evaluation cases the way the mathematicians in that story are being forced to treat open problems: as inventory, not as a renewable service.

What happened

Buckmaster announced three proofs on Tuesday, including a preliminary finding on one of the major unsolved problems in theoretical mathematics, in collaboration with Anthropic mathematician Levent Alpöge, using both Codex and Claude models. Shortly after his statement, OpenAI published a full proof of Navier-Stokes existence and smoothness, one of the seven Millennium Prize problems, each carrying a \$1 million bounty from the Clay Mathematics Institute.

According to OpenAI, the proof was discovered by an unreleased next-generation model, and the week-long effort consumed 300 billion output tokens, which TechCrunch puts at \$22.5 million of compute if charged at current Astra rates. OpenAI's post says the effort began on 1 September, inspired by rumours that two Millennium Prize problems had been solved.

Buckmaster says he and Alpöge learned that "information about our progress had been passed to OpenAI." He argues the approach itself is the tell: "The route to the Clay problem through a smooth force, options c and d in Fefferman's statement of the problem, is the route Luis and Diego opened and the one Levent and I had quietly chosen to attack." He adds: "It is not the direction one arrives at in a few days by giving a model the problem statement." Buckmaster alleges that Bubeck asked him to remove Alpöge's credit as part of a proposed compromise, and that when he pushed to make the dispute public, Bubeck replied, "Why would you ruin your career?"

The part that matters most for operators is quieter. Buckmaster used Codex extensively while assembling the project, and raised the concern that his own interactions could have fed the effort that overtook him. OpenAI reserves the right to train models on Codex interactions, though users can opt out. OpenAI's post says: "We (the researchers and the agents) did not see any of their work through any means until they released it publicly." It also says: "While unlikely, we cannot rule out that de-identified data derived from their usage of our products helped improve our models."

That is the shape of the risk. Not theft, necessarily. Leakage through the tool you used to do the work.

Test set contamination in agent evaluation

Your evaluation set is worth something only because the agent has never seen it. The moment a case enters a model request, it stops being a measurement of generalisation and becomes, at best, a regression check. There are four ways a small team burns its cases without noticing.

- Vendor training. The provider may train on your interactions unless you opt out. The Codex terms described above are the concrete example on the table today. Check the setting for every provider you use, and check it again after each terms update.
- Direct exposure during development. An engineer pastes the hardest ticket into a chat to figure out why the agent failed. That ticket is now spent for that model family, and probably for the next one.
- Fitting through the human loop. This is the most common and the least visible. You read the ten failures, you edit the system prompt, you add a tool, the ten failures pass. Nothing was contaminated in the training sense, and the number still means less than it did. You fitted parameters to the holdout by hand.
- Persistence inside the agent. Agents write files, skills, notes, and session logs. A case shown once in March can be replayed into context in June because it lives in a workspace the agent still reads.

Near-duplicates inherit the problem. If you generate three variants of a burned case, treat all three as burned until you can show otherwise.

Rationing a finite supply

The goal is a set of cases that can still fail your agent next quarter. That requires accounting, not cleverness.

Count what you have. Write down how many genuinely hard cases exist, where each came from, and when it was last shown to a model. If you cannot answer the "when" for a case, it is burned. Assume the worst and move it to the development set.

Split hard. Two piles. The development set gets unlimited looks: iterate, paste it anywhere, fit to it freely. The holdout gets metered looks and nothing else. Nobody reads individual holdout failures during a sprint. You get the aggregate number and the case IDs, and that is all.

Budget the looks. Pick a number and write it in the repo: for example, the holdout runs once per release candidate, and never twice against the same plugin configuration. Record every run with date, model, and the exact configuration that produced it. A holdout you have run forty times is a development set with extra ceremony.

Refill from production. New real work is the only renewable source. Build the capture path before you build the eval harness: sample live cases on a fixed cadence, freeze them with their ground truth, and quarantine them for a defined period before they become eligible for the holdout. A team of thirty doing support tickets generates more usable evaluation material in a month than any synthetic generator, and it arrives already distributed the way your business actually is.

Control the route for holdout runs. If a provider may train on interactions, decide deliberately whether holdout traffic goes there. Opting out, using a gateway you control, or running a local model for that specific pass are all defensible. Guessing is not.

Keep the agent from writing the answers down. Holdout runs should be read-only against your workspace. If the agent can save notes, it can save a solution, and the next run is scored against its own memory.

How OmniTron helps

OmniTron is SygentAI's open agent harness, MIT-licensed and built on the Cordis plugin framework. It is a developer preview at v0.1.2-alpha with no security audit yet, and there will be compatibility-breaking changes before the first tagged release. It runs on Node 22.19+ on Linux, macOS, and Windows. Read the mapping below as design intent you can inspect, not as a product guarantee.

The exposure ledger comes from the session log. OmniTron holds a runtime invariant it states as "model-visible means logged": anything that reaches a model request is reconstructable from the append-only session log, and the invariant is asserted at runtime. Turn and step events, user/message, assistant/*, and tool/* are durable session events. Persistence is JSONL by default with SQLite opt-in, plus projections and full-text search. That gives you a mechanical answer to the question that otherwise gets answered from memory: has this case ever been in front of a model, and when.

Reproducing a run without re-exposing a case is what fork, resume, and replay are for, together with the checkpoint policy. You can rerun a recorded session against a changed plugin tree instead of retyping the case into a fresh chat, which is where informal exposure usually creeps in. Optional OpenTelemetry export carries the same runs into whatever you already use for traces.

Configuration provenance is explicit. A running OmniTron is a plugin tree composed at boot from a profile: bundles in order, then the profile's cordis.patch.yml, then the home-level patch, then any --patch overlays. Shipped profiles are web, headless, sdk, sdk-minimal, and acp. You can print the composed tree and store it alongside the score:

dsh --profile web --dump-config

Route control is available because model wiring is a plugin. OmniTron supports catalog providers such as Anthropic and OpenAI, native-auth providers including Bedrock, Vertex, Azure, and Codex, and any custom OpenAI-compatible gateway or local server. Keys are write-only credential references. One caveat to plan around: model changes apply on the next request, so a mid-run switch is possible and should be visible in the log rather than assumed away.

Keeping the agent from writing down answers maps onto the sandbox and approvals. The sandbox has three modes: read-only, workspace-write, and danger-full-access, with bwrap then Landlock on Linux, Seatbelt on macOS, and a restricted token plus ACL on Windows. Permission presets bundle a sandbox mode with an approval policy, approvals are one-shot allow or reject from composed answerers and fail closed, and a denied call may retry only through a one-time user-approved escalation. Confinement is same-world: it shares the host kernel, so it is a control on accidental writes, not an isolation boundary against a hostile payload. For capture cadence, session-local schedules run after N seconds, at a time, or every N seconds where N is at least 300, with no cron expressions, and background jobs, subagents, and workflows in worker threads cover batch runs.

What we do not know yet

- Whether de-identified training data can carry a specific hard case into a later model in a way that shows up as a score. OpenAI's post calls it unlikely and says it cannot be ruled out. There is no public method we know of for an outside team to measure it on their own cases.
- How many holdout looks it takes before a score stops predicting production behaviour. We do not have a number, and we are not going to invent one. Track your own look count and watch when holdout and production disagree.
- Whether near-duplicate cases inherit contamination, and above what similarity. The conservative rule of quarantining variants is a guess about cost, not a measured threshold.
- How OmniTron's session log and full-text search behave at large volumes. The developer preview does not publish storage or query-latency figures, and we have not measured them under sustained evaluation workloads.
