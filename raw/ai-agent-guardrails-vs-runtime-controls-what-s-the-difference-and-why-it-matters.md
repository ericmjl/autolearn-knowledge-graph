---
type: "raw-source"
title: "AI Agent Guardrails vs. Runtime Controls: What's the Difference (and Why It Matters)"
url: "https://blog.usesalus.ai/p/ai-agent-guardrails-vs-runtime-controls-what-s-the-difference-and-why-it-matters"
url_aliases: []
url_sha256: "abfa4d52bffe49d5"
fetched_at: "2026-12-18T02:02:04Z"
fetch_status: "ok"
added: "2026-12-18T02:02:04Z"
---

# AI Agent Guardrails vs. Runtime Controls: What's the Difference (and Why It Matters)

- What this is: Web page from Salus | Newsletter, dated 2026-08-17.
- Topics it supports: [[Agent design patterns]], [[Loop engineering]]
- Why you kept it: How shadow-mode replay of recorded traces feeds findings back into per-agent risk scores and calibration loops
- Link: <https://blog.usesalus.ai/p/ai-agent-guardrails-vs-runtime-controls-what-s-the-difference-and-why-it-matters>

---

If you've spent any time evaluating AI agent vendors or building one yourself you've probably noticed that "guardrails" gets used to describe at least four completely different things: model testing, access permissions, policy thresholds, and activity logs. They all matter. None of them look at the one moment that actually determines the outcome: the instant the agent decides to act.
Here's how those layers actually break down, and where the real gap sits.
The Guardrail Stack, As It's Actually Shipped
A recent screen of more than 200 companies building AI agents that take real actions in customer systems refunds, claims, bookings, record updates turned up a consistent pattern. Almost every one of them had some form of guardrail. Almost none of them had anything evaluating the specific action at the moment it fired.
Laid out in order, the stack looks like this:
Evals before deployment. This is model testing: does the agent behave correctly on a benchmark, does it hallucinate less than last version, does it pass your red-team suite. Evals happen once, offline, before the agent ever touches a live customer.
Permissions and identity at session start. This layer decides what an agent is allowed to do in the abstract: which tools it can call, which systems it can reach, which scopes it holds. It's set once per session and doesn't change based on what the agent is about to do right now.
Thresholds and policy rules at request time. This is the layer most people mean when they say "guardrails." A refund under $200 auto-approves. A transfer over $10,000 requires a second look. It's a real check, but it's a check on the amount not on whether this specific action, on this specific record, is actually correct.
Then nothing. The action commits. The refund is issued. The claim is submitted. The record is changed.
Audit trail and observability after execution. Now you can see what happened and try to reconstruct why. This is valuable for forensics. It does nothing to stop the mistake that already shipped.
Insurance after the loss. The last line. If the previous five layers didn't catch it, this is what pays for the damage.
The Rule That Checks the Amount Isn't the Rule That Checks the Account
The distinction that gets blurred most often by vendors and buyers alike is this: a threshold rule verifies how much. It says nothing about whether.
A refund of $180 to the correct customer and a refund of $180 to the wrong customer both look identical to a policy engine that only checks amount against limit. Both pass. Only one of them is right. The same logic applies across every vertical: an appointment moved to the correct patient record versus the wrong one, a settlement offered on the correct claim versus a similar-looking one, a payment released to the correct vendor versus a name that merely resembles it. None of these are caught by permissions, and none of them are caught by a dollar-amount threshold. They satisfy every rule in the stack while still being wrong.
This is exactly why so many companies have started building their own oversight layers instead of relying on generic guardrail tooling. At least six companies in that same 200-company screen shipped a named governance component as part of their own product a judgment layer, a policy engine, a controls agent. An independent market analysis published in mid-2026 came to a related conclusion from the funding side: there have been essentially no standalone "human approval agent" deals since 2024, which the analysis read not as a sign that oversight is unimportant, but that it's being absorbed piecemeal into vertical products, security tooling, and control planes rather than bought as its own category.
In other words: everyone agrees the gap is real. Almost nobody has built a dedicated way to close it.
What Checking the Action Actually Looks Like
Closing that gap means evaluating the specific, proposed action against policy and evidence, in the moment before it executes not before deployment, not at session start, and not just on amount.
Concretely, that means looking at things like:
- Is the identity behind this request actually verified, or does the agent just have three records that all say "John"?
- Does the evidence in this conversation actually support the action the agent is about to take?
- Is this the kind of action a record change, a payment, a filed claim that warrants a second check regardless of size?
When an action fails that check, the useful response usually isn't a hard block. It's structured feedback the agent can act on: verify the caller's identity, confirm the record, then retry. The action that was wrong a moment ago can become the action that's correctly allowed once the missing piece is supplied.
This is the layer Salus sits in. Salus is a runtime control plane between your agents and your tools: every proposed action is checked against policy and evidence before your backend executes it. Actions that don't hold up get blocked, clarified, or escalated with a decision receipt attached most actions ship untouched. In controlled benchmark testing on AgentDojo (Banking and Workspace environments, GPT-4o-mini, three repetitions each), adding Salus at the commit moment lowered mean prompt-injection attack success from 47.7% to 0.69% in the banking environment, while workspace task utility rose from 37.5% to 64.4% as attack success fell from 17.1% to 1.73% evidence that catching the action doesn't have to come at the cost of the agent actually getting its job done.
Where to Start
You don't have to instrument every action your agents take to close this gap. The more practical approach is to start with the single riskiest one the action where a mistake would actually hurt: a refund, a record update, a payment release, a filed claim. Replay recent traces to see what the agent has actually been doing, write an explicit policy for that one action, run the check in shadow mode alongside production so you can see exactly what would have been caught, and only turn on enforcement once you trust the decisions.
Guardrails aren't wrong. Evals, permissions, and thresholds all earn their place in the stack. But if none of them are looking at the specific action on the specific record at the moment it commits, there's a gap sitting right at the point where the damage actually happens and it's worth knowing exactly where that gap is before you find it the hard way.
