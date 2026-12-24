---
type: "raw-source"
title: "Approval Fatigue in AI Agents and How to Test for It"
url: "https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates"
url_aliases: []
url_sha256: "55a55d240252b7c2"
fetched_at: "2026-12-24T06:01:55Z"
fetch_status: "ok"
added: "2026-12-24T06:01:55Z"
---

# Approval Fatigue in AI Agents and How to Test for It

- What this is: Web page from Jeremy Cleland, by Jeremy Cleland, dated 2026-11-12.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How action-layer approval gates behave under approval fatigue
- Link: <https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates>

---

How to Spot Approval Fatigue in AI Agent Workflows
Two reviewers approve 95 of 100 requests. One catches every policy violation. The other misses all five. Which outcome would your dashboard show?
An incident-response agent finishes its investigation and puts a card in front of the on-call engineer: a proposed action, a one-line rationale, an Approve button, and a Deny button. On an architecture diagram that card is the human oversight. Whether it works as oversight depends on what the engineer can know at the moment of the click, and on how many identical cards came before it.
Approval fatigue is the name for what happens when the cards keep coming: the reviewer approves by habit, and the gate stops separating safe actions from unsafe ones. The argument here is that an approval gate in front of an AI agent's action depends on four conditions: a bounded action, visible evidence and blast radius, approval bound to the exact payload and state revision, and fresh verification after execution. Each requires a concrete control around the approve button.
What can an approval rate tell you?
Consider two hypothetical review sessions. Each contains 95 valid requests and five that should be refused. Both reviewers approve 95 requests.
The approval rate is identical. A catches all five exceptions and B catches none. A dashboard that divides approvals by prompts cannot distinguish them.
To test fatigue, have an independent reviewer label a sample of decisions. Compare missed exceptions early and late in a session within comparable request types. Track unnecessary refusals too. Hard cases clustering at the end of a shift can mimic fatigue, so inspect the mix before drawing a conclusion.
What permission telemetry shows
One vendor has published its own numbers. Anthropic's coding agent, Claude Code, launched with a simple rule: reads are allowed, and writes, shell commands, and network access require approval. In a May 2026 engineering post on how Anthropic contains Claude across products, the company reports the result: "Our telemetry showed users approved roughly 93% of permission prompts." It adds that approval fatigue "showed up within weeks," and that experienced users auto-approve roughly twice as often as new users.
Anthropic's conclusion is that a control built to provide oversight could have the opposite effect once people stop reading what they approve. Its October 2025 post on moving beyond permission prompts had already described the mechanism: constant approval clicks lead to a state where users may not pay close attention to what they are approving, which makes the work less safe.
That telemetry comes from a coding agent, not an operations agent. Incident response is a harder setting for the same control: the reviewer is under time pressure, is handling other tasks, and cannot cheaply verify the agent's diagnosis. Human-factors research identifies those as the conditions under which people defer to a machine.
Why reviewers rubber-stamp: automation bias and alert fatigue
Raja Parasuraman and Dietrich Manzey's 2010 review, Complacency and Bias in Human Use of Automation, integrated the empirical studies on both problems. Its findings are uncomfortable for anyone who plans to fix rubber-stamping with a training module. Automation complacency appears under multiple-task load, when manual tasks compete with the automated one for attention. It is found in both naive and expert participants and "cannot be overcome with simple practice." Automation bias, the tendency to follow an imperfect decision aid into errors of omission and commission, "cannot be prevented by training or instructions" and affects teams as well as individuals.
The clinical decision-support literature puts numbers on it. A systematic review by Goddard, Roudsari, and Wyatt pooled four healthcare studies and found that erroneous advice from a decision-support system raised the risk of an incorrect decision by 26 percent (risk ratio 1.26, 95% CI 1.11 to 1.44). The mediators it identifies are workload, task complexity, and time constraint. A later review by Lyell and Coiera looked at how hard the advice was to check. Among single-task studies, only tasks rated medium or higher in verification complexity produced automation bias, and 10 of 11 multitask studies reported it. The authors treat the link to cognitive load as a hypothesis that needs more testing, but the direction is consistent: the harder it is to verify the machine, and the more else the person is doing, the more often the person goes along.
An agent's approval prompt during an incident is a hard-to-verify recommendation delivered to a busy person. That is the high-risk configuration, not an edge case.
Volume makes it worse. Medication alerts in hospital order-entry systems are a well-studied example of a prompt that asks a professional to stop and decide. A 2020 systematic review of 23 studies found average alert override rates ranging from 46.2 to 96.2 percent. The same review found that 29.4 to 100 percent of those overrides were judged appropriate, which is the important detail. When most prompts are correctly dismissed, the click carries almost no information, and the rare prompt that matters looks identical to the rest. A study of 112 primary care clinicians reached the matching conclusion from the other side: "Clinicians became less likely to accept alerts as they received more of them, particularly more repeated alerts."
Operations teams already know this pattern from paging. The monitoring chapter of Google's Site Reliability Engineering book states it as a design rule: "Every page should be actionable." When pages come too often, it warns, people "second-guess, skim, or even ignore incoming alerts." The author's own limit is blunt: "I can only react with a sense of urgency a few times a day before I become fatigued." An approval request is a page with a button on it. It draws on the same budget.
Change approval boards already ran this experiment
Software delivery has long experience with a mandatory approver in front of production changes, and DORA's research did not find the safety benefit. The 2019 Accelerate State of DevOps report tested whether a more formal approval process was associated with lower change failure rates and "found no evidence to support this hypothesis." Respondents whose organizations required approval from an external body, such as a change advisory board or a senior manager, were 2.6 times more likely to be low performers. The report's reading of the common reflex to add approvals after a bad release is direct: "Analysis suggests this approach will make things worse."
DORA's current guidance on streamlining change approval gives the reason in one line: people far removed from a change might not understand its implications. Its alternative is not zero review. It is review by someone with context, captured in the delivery platform, combined with automated testing and monitoring that "detect, prevent, and correct bad changes." The same report found that teams with a clear, well-understood change process were 1.8 times more likely to be elite performers.
The lesson transfers. An approver who lacks context adds delay without adding detection, and the delay itself is a cost, the kind of ownerless wait state examined in cutting the coordination tax. An agent approval card that shows a diagnosis and a button puts the on-call engineer in the change board's chair.
What published guidance contributes
OWASP's Excessive Agency guidance combines human approval with limits on tools, permissions, and autonomy. The MCP tools specification recommends showing actual tool inputs before invocation. NIST AI RMF, MAP 3.5 and MANAGE 2.4, asks for defined and assessed oversight and mechanisms to disengage systems.
A reviewer can turn that guidance into a test. For each consequential action, name who can stop it and ask for evidence that the stop worked. The NIST AI RMF profile example shows how to record the owner, test and release decision for one policy assistant.
What makes an AI agent approval gate work
Bound the action before anyone is asked
A reviewer can meaningfully approve a choice from a short list of known operations. A reviewer cannot meaningfully approve an arbitrary shell command at three in the morning. Anthropic's post makes the same point about a wider audience: a non-technical knowledge worker should not be expected to judge shell commands.
This is the OWASP ordering applied to operations. Reduce functionality and permissions first, then ask for approval on what remains. Incident Lab, my experimental project on synthetic service incidents, is built this way: the model can propose only enumerated recovery actions, and execution belongs to the application, outside the read-only MCP server the investigator uses to gather evidence. The approval question becomes "this rollback, on this service, yes or no" instead of "is this command safe."
Show the evidence and the blast radius
Parasuraman and Manzey's finding that instructions do not prevent automation bias pushes the fix into the interface. Goddard and colleagues list design mitigations that point the same way, including presenting information rather than a bare recommendation and showing a confidence level with each piece of advice.
Microsoft's documentation for run modes in Azure SRE Agent shows what a production approval prompt looks like. In review mode the agent proposes an action and waits; the documented example reads "Proposed action: Restart App Service 'app-service-prod'" followed by "This may cause brief downtime (30-60 seconds)." Stating the expected impact is the right instinct. The diagnosis in that example is one sentence, though, and a reviewer who approves on that sentence is approving the agent's summary of its own investigation.
For an incident agent, I would put four things on the card:
- The specific observations the diagnosis rests on, linked to the raw log lines, metric windows, and change records.
- The evidence the agent looked for and did not find.
- The exact action and target, with expected impact and how to reverse it.
- What the agent will check afterwards to decide whether it worked.
The same documentation notes that review mode shows Approve and Deny only for Azure infrastructure operations; other actions, such as sending email or posting to Teams, proceed unless separate hooks or tool policies are configured. Knowing which actions never reach the reviewer is part of knowing the blast radius.
Bind the approval to exactly what will run
An approval is a claim about one action against one state of the world. OpenAI's Agents SDK documentation on human-in-the-loop approvals is candid about the gaps around the button. A paused run can be serialized and resumed later, but loading that state does not authenticate the snapshot or the person submitting it, so the application has to authenticate reviewers and validate decisions against stored pending items. "Approval permits a tool call to execute; it does not guarantee exactly-once execution." And a decision made with the always-approve option stays active for later calls, which is approval fatigue converted into configuration.
In Incident Lab, approval is tied to the exact run, proposal, and simulator revision, and an atomic transaction prevents duplicate execution. The tests that hold that invariant in place are described in how to evaluate production AI agents.
Verify the result against fresh observations
The first three conditions make a careful approval possible. They do not make a wrong approval impossible. The last condition assumes some bad proposals will get through and asks what happens next.
The check should come from fresh system observations, independently of the agent's success narrative. It should also encode the intended end state: a successful degraded mode may restore a local function while an upstream provider remains unavailable. Calling that fully healthy would overstate recovery.
The canonical evaluation article contains the complete synthetic Incident Lab example, its wrong-action cases, and its fixed-packet baseline. Those experiments demonstrate a verification mechanism; they do not measure human reviewer attention or production reliability.
How to reduce approval fatigue without removing the human
The fix for a fatigued gate is fewer, better prompts.
Move routine safety into the environment. Anthropic's response to its 93 percent approval rate was to enforce boundaries with an operating-system sandbox rather than a prompt, which cut permission prompts by 84 percent in internal usage. Reviewer attention then goes to actions that cross the boundary.
Graduate specific actions, not the whole agent. Microsoft's guidance is to start in review mode, observe the agent's recommendations for two to four weeks, and switch the specific triggers a team consistently approves to autonomous. That is a reasonable use of a high approval rate, provided the graduated action is bounded and its post-check stays on.
Do not assume a classifier is a free replacement. Anthropic's write-up of Claude Code auto mode, which hands approvals to a model-based classifier, reports that the full pipeline blocked 0.4 percent of benign actions and missed 17 percent of a set of 52 real overeager actions. Anthropic's containment post describes the classifier as one layer of defense inside a sandbox, not a substitute for one.
Measure the gate. NIST's "assessed" needs numbers. I would track, per action type: the approval rate, the time between prompt and decision, how often reviewers deny or modify a proposal, how many approval requests an on-call shift receives, and the share of approved actions whose post-action check failed. A high approval rate alone does not prove inattention; the clinical data shows many dismissals are appropriate. An approval rate near 100 percent with decisions made in seconds is a reason to investigate. It does not establish inattention without knowing proposal quality, reviewer context, and outcomes.
Decide what the human owns. Approving each tool call and owning a consequential decision are different jobs. The second is the subject of where the human signature belongs in VA claims AI.
One more test belongs at the handoff. If the action succeeds but the receipt goes missing, verify that a retry preserves the original operation. The reviewer approved one action.
The test for an approval gate
Four questions make the gate assessable. Is the action bounded? Can the reviewer inspect its evidence and blast radius? Does approval authorize only that payload at that state revision? Will fresh observations establish the result? Test each control and preserve the evidence of its behavior.
References
- Anthropic. "How we contain Claude across products." Engineering at Anthropic, 25 May 2026.
- Anthropic. "Beyond permission prompts: making Claude Code more secure and autonomous." Engineering at Anthropic, 20 October 2025.
- Anthropic. "How we built Claude Code auto mode: a safer way to skip permissions." Engineering at Anthropic, 25 March 2026.
- Parasuraman R, Manzey DH. "Complacency and bias in human use of automation: an attentional integration." Human Factors 2010;52(3):381–410.
- Goddard K, Roudsari A, Wyatt JC. "Automation bias: a systematic review of frequency, effect mediators, and mitigators." JAMIA 2012;19(1):121–127.
- Lyell D, Coiera E. "Automation bias and verification complexity: a systematic review." JAMIA 2017;24(2):423–431.
- Poly TN, Islam MM, Yang HC, Li YC. "Appropriateness of overridden alerts in computerized physician order entry: systematic review." JMIR Medical Informatics 2020;8(7):e15653.
- Ancker JS, Edwards A, Nosal S, et al. "Effects of workload, work complexity, and repeated alerts on alert fatigue in a clinical decision support system." BMC Medical Informatics and Decision Making 2017;17:36.
- Ewaschuk R. "Monitoring Distributed Systems." Chapter 6 in Site Reliability Engineering, edited by Beyer B, et al. Google.
- DORA. Accelerate: State of DevOps 2019 (PDF), change management section, pages 48–52.
- DORA. Capabilities: Streamlining change approval.
- OWASP Gen AI Security Project. LLM06:2025 Excessive Agency, Top 10 for LLM Applications 2025.
- Model Context Protocol. Specification 2025-06-18: Tools.
- NIST. Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, January 2023 (PDF).
- Regulation (EU) 2024/1689 (EU AI Act), Article 14: Human Oversight, as presented by the EU AI Act Explorer.
- Microsoft. Run modes in Azure SRE Agent, Microsoft Learn, June 2026.
- OpenAI. Agents SDK: Human-in-the-loop.
