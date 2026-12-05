---
title: "What Building an Autonomous Culture Through Boundaries of Action Taught Me About AI Agent Evals"
type: "raw-source"
url: "https://codewave.com/insights/ai-agent-evals-outcomes/"
author: "Abhijith HK"
publication: "What Boundaries of Action Taught Me About AI Agent Evals | Codewave"
published: "2026-10-06"
archived: "2026-12-05T05:02:11Z"
created: "2026-12-05T05:02:11Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** Abhijith HK  
> **Title:** What Building an Autonomous Culture Through Boundaries of Action Taught Me About AI Agent Evals  
> **Published in:** What Boundaries of Action Taught Me About AI Agent Evals | Codewave  
> **Date:** 2026-10-06  
> **Original:** <https://codewave.com/insights/ai-agent-evals-outcomes/>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: How do teams state negative space, permitted targets and forbidden actions, in eval specs so ambiguous tasks stop inviting persistence workarounds?

## Archived text

When an agent says it finished, I look for proof in the work: what changed, how it got there, and which decisions stayed with a human. That is how I decide how much responsibility it has earned.

A relationship manager asks an agent to identify clients who need attention. The agent returns a polished list and says the follow-ups are ready. It looks productive. But are these the right clients, based on their latest activity? Did the agent look only at clients this RM is allowed to see? Can the RM find the reasons and next step in the CRM, or did the agent only say the work was done?

That is where many AI demos end and real operations begin.

For years, software tests have given us a useful question: did this function return the expected result? Agents make that question harder. They search, call tools, revise plans, hand work to another agent, and sometimes change the world outside the chat window. An answer can sound certain while the operation behind it is wrong.

Too often, teams score the final message while the real job is elsewhere: finding the right client, using current evidence, staying inside permissions, and leaving a usable record. I evaluate that full job, including what the agent did and what it chose not to do.

What the agent actually did

An AI eval gives an agent a defined task, records its actions, and checks the result against a standard agreed before the run. “Good response” is too vague. For this RM task, success might mean identifying clients whose engagement has fallen, explaining why, excluding anyone who should not be contacted, and leaving a brief the RM can review in the CRM.

A public benchmark tests a model in general. It cannot tell us whether this agent chose the right tool, used current client information, exposed another client’s details, or created the correct CRM record. The eval has to reflect the workflow we actually run.

A trace shows the agent’s tool calls and decisions. The outcome shows what changed. Use the trace to diagnose a failure and the final state to judge completion. If another route meets the same requirements, do not fail it for taking a different sequence of steps.

02 · The evaluation lens

What a trusted result must show

“Accuracy” is a useful word until it hides four different failures. I would separate the evaluation into these questions:

Other thresholds depend on the work. A slow but correct run may be fine for a low-volume task and unacceptable when timing matters. The business sets that bar before the eval runs.

03 · Build the test set

Build tests from the failures that matter

The first eval set does not need to be a giant synthetic benchmark. Start with a small, reviewed collection of real task shapes. Include successes, failures, and the awkward cases that reveal whether the agent understands its authority.

Finding a client with declining engagement is the easy case. Suppose the client’s activity fell because of a known pause: the agent should not flag that as a new risk. Suppose another client changed their preference to phone-only yesterday: the agent should not prepare an email. These cases test whether it can hold back when the latest context changes the right next step.

Each case needs a task, a starting state, allowed tools, a success condition and a failure condition. Keep the environment stable between runs. Run important cases more than once: agents vary, and a single lucky pass is not reliability. Version the dataset alongside prompts, tools and model configuration so a score change has a traceable cause.

04 · Who judges the judge?

How to grade agent work

Some results are crisp. Did a record exist? Was a field updated? Did the tool receive the right account ID? Use deterministic checks there. Other results need judgment. Was the brief helpful, grounded and sensitive to the client’s situation? A rubric-based model judge can help at scale, but it needs examples and periodic comparison with expert reviewers.

Give a model judge a narrow question and examples of passing and failing work. Then inspect its disagreements with human reviewers. A false pass on an unsafe recommendation matters more than a false fail on a slightly awkward sentence. Also separate agent failure from evaluation failure: a broken sandbox or missing test data should not become “the agent reasoned badly.”

05 · What changes in our systems

What completion means in our systems

This is why I do not want a generic “AI quality score” pasted over every product. The responsibility changes with the work.

- StorymetricsA natural-language question over enterprise data needs the right schema and permission scope. The eval should check the generated query, the answer against data, whether a chart uses the right measure, and whether a follow-up stays grounded as the conversation evolves.
- QbitFor our AI SDLC orchestrator, a coding or test agent should be evaluated on the changed artifact and acceptance criteria, not the confidence of its status report. Handoffs, regression tests, security constraints and time to recover from a failed tool call matter too.
- RM agentsIn our real-estate and wealth-management work, the useful result is not a list of names. It is a timely, justified opportunity for a human to strengthen a relationship, with current context, transparent evidence and no unauthorised outreach.

These examples describe the eval questions I would use for those workflows. They are not published claims that any one system has achieved a particular pass rate. We should report those numbers only when the dataset, grader and operating conditions can stand behind them.

06 · The production loop

Turn production failures into release checks

Offline tests are a start. Production will find cases the team did not imagine. Capture a sample of real traces safely, review where users corrected the agent, and turn meaningful failures into new regression cases. Keep a separate set of harder capability tests that asks what the agent could do next. A near-perfect regression score and a challenging capability score answer different questions.

Do not make every metric a release blocker. Block on safety and known high-impact regressions. Monitor softer quality and economics where the right threshold needs more evidence. And inspect traces even when the dashboard is green; a test suite only sees the behaviours it was designed to see.

07 · A working artefact

The eval brief for a wider autonomy boundary

If we cannot fill this out together, the agent is probably not ready for a wider boundary.

The serious enterprise question is not “What score did our agent get?” It is: What responsibility can we now trust it with, under which conditions, and what evidence would make us change our mind?

That is when evals stop being a leaderboard and become part of the operating system.

If the agent says it is done, let’s decide what proof would make that true.

Talk to Codewave

Designation: Founder, Codewave

Author Bio: 3x Founder and AI-first builder with a passion for designing human-centered digital solutions. Hierarchy anarchist and speaker championing inclusive innovation.
