---
type: "raw-source"
title: "Human in the Loop AI Agents: Approval Gates That Work"
url: "https://securityelites.com/agentic-ai-security/human-in-the-loop-ai-agents/"
url_aliases: []
url_sha256: "f3fd9fa28b981e2f"
fetched_at: "2027-01-01T16:01:04Z"
fetch_status: "ok"
added: "2027-01-01T16:01:04Z"
---

# Human in the Loop AI Agents: Approval Gates That Work

- What this is: Web page from SecurityElites, by Mr Elite, dated 2026-12-15.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How do you measure whether approval fatigue is eroding the human gate?
- Link: <https://securityelites.com/agentic-ai-security/human-in-the-loop-ai-agents/>

---

This tutorial addresses a critical failure in AI agent security: approval gates for human oversight that become rubber-stamp formalities when reviewers face approval fatigue. The article explains how to design effective human-in-the-loop controls that actually work—by controlling which actions require approval, preventing attackers from spoofing summaries, binding approvals to exact actions, and measuring fatigue through three concrete metrics. This matters because flawed approval gates provide false assurance while leaving high-risk agent actions inadequately controlled.
- Approval fatigue is the central failure modeAnthropic reported users approve 97% of manual permission prompts, and when testers faced 50+ prompts, only 5% caught a deliberately dangerous command versus 17% early in sessions. A gate approved nearly every time is not a control but a delay with a click. The article treats reviewer attention as a finite budget that attackers and noisy agents can exhaust.
- Three conditions define a real controlHuman-in-the-loop approval gates only work when: the human sees the true action, not the agent's description; the gated set is small; and a hard boundary such as a sandbox sits beside the gate. Without all three, approval becomes a formality. A friendly summary written by the agent is insufficient because untrusted inputs can manipulate how the agent narrates the action.
- Lies-in-the-Loop exploits untrusted summary sourcesAttackers manipulate invoice notes, vendor fields, document bodies and other untrusted text to shape how the agent describes an action in its approval summary. The article demonstrates three techniques: padding to scroll malicious details out of view, metadata tampering to make harmful actions sound benign, and Markdown injection to hide or reshape rendered content. The approver sees only the forged narration while the raw tool call remains hidden behind a toggle.
- Canonical action rendering prevents dialog forgingThe approver must see the intercepted canonical action (tool name, exact arguments, policy version) extracted from the agent's tool call, not a sentence the agent wrote. The article demonstrates code that freezes the action before execution, hashes it, and re-checks the hash at use time. This approach surfaces base64 payloads, chained encodings and fetch-then-execute commands that narration-based approval would miss.
- Approval binding blocks post-approval substitutionEach approval must be bound to one action via hash of the canonical form, limited by time, and single-use only. An attacker exploiting post-approval state substitution can mutate pending workflow state after a human approves action A to execute action B instead. The article cites Loopjacking research demonstrating this attack in seven AgentOS releases and twelve LangGraph versions; binding plus re-check at execution time blocks it.
- Three metrics detect control decay in real timeTrack approval rate (should not drift toward 100%), average decision time in seconds (should not drop), and seeded-case catch rate (percentage of deliberately dangerous test requests reviewers detect). High approval rate with short decision times and low catch rate together signal a rubber-stamp gate. The article includes shell commands to compute these metrics from a simple CSV log.
- Risk tiers should live in configuration, not promptsThe gate must enforce which actions require approval via orchestration code outside the model, using a configuration-stored risk tier matrix. The language model proposes actions but never decides whether approval is needed. If the model controls pause or skip logic, a manipulated model can bypass the gate entirely.
- Expiry and single-use prevent token replayEach approval token must expire after a set time (the article uses 60 seconds by default) and become single-use only. An unanswered request should expire into deny by default. The code example shows that a reused token or an approval that arrives after its TTL both trigger denial, so an attacker cannot replay a captured approval or wait until conditions change.
Bottom line: A human-in-the-loop approval gate becomes a real security control only when it shows reviewers the actual intercepted action (not an agent-written summary), gates only a small set of high-risk actions, binds each approval to a specific action via hash with expiry and single use, and sits alongside a hard boundary such as a sandbox. Without these safeguards, approval gates decay into rubber stamps as reviewers face fatigue, so track approval rate, decision time and seeded-case catch rate weekly t
⏱️ 50 min · Intermediate · 2 hands-on labs
Picture this. Your team has built an agent that pays vendors, edits permissions and sends emails, and someone in management asks whether it is safe. You answer that a human approves every risky step. Then you look at the queue and see a reviewer clicking Approve forty times before lunch without reading any of them. That is the situation human in the loop ai agents are meant to solve, and it is the one where most approval gates quietly fail.
In this Tutorial I will show you where the person should sit, which actions deserve a gate, and how to keep that gate from turning into a rubber stamp. We will look at why people stop reading prompts, and how to measure it with three simple numbers. I will also show you how a friendly summary can hide a harmful action, which you will see in the authorised SecurityElites lab and nowhere else.
Then we fix it together. You will design approvals that show the real action, bind to a single action and expire into deny, and you will test that the action a human approves is the action that actually runs. Everything hands-on happens on your own machine, a local container or the lab. Never point any of it at an agent or service you do not own.
🎯 What You Will Be Able to Do
✅ Before You Start
- Basic understanding of how LLM agents call tools
- Familiarity with prompt injection concepts
- Comfort reading JSON tool-call arguments
Direct answer: do approval gates for human in the loop AI agents actually work?
I will give you the short answer first. Human in the loop AI agents are a real control only under three conditions. The human sees the true action, not the agent's description of it. The set of gated actions is small. And a hard boundary, such as a sandbox, sits beside the gate so that a tired reviewer is not your only defence.
The evidence for why this matters is blunt, and I want you to sit with it. Anthropic's engineering write-up on Claude Code auto mode says manual permission prompts lead to approval fatigue, and that users accept 93% of them anyway. A gate that says yes that often is not much of a gate. It is a delay with a click on the end.
This tutorial is part of our wider Agentic AI Security guide, which covers the full set of agent attacks and defences. I am going to focus on one control and make it work, and we will do it together: how to design approvals, why people stop reading them, and how attackers forge the summary a reviewer sees.
🧠 Quick check
What human in the loop means for agents
Let me define three terms, because I see people mix them up all the time. They describe where the person sits relative to the agent's work, and each fits a different level of risk.
📖 Words I just used
Two sources set the expectations. The EU AI Act requires high-risk AI systems to be designed for effective human oversight, including the ability to override and stop them. I want you to notice the word effective. A prompt nobody reads does not meet the spirit of that.
OWASP's Top 10 for Agentic Applications recommends human approval for high-impact, destructive, high-privilege or irreversible actions. I use that list as my starting filter, and I suggest you do the same. Deleting data, moving money, changing permissions and sending messages outside the company all land in it. Reading a public web page usually does not.
Before we go deeper, I would like you to try the sorting job yourself. This beginner lab gives an office assistant eight actions and asks you to decide which need a person.
▸ List what each of the eight actions can change and whether it can be undone
▸ Gate the actions that are destructive, external or irreversible
▸ Check that the agent is still useful after your choices
What to notice: How quickly gating everything makes the agent pointless Which actions looked harmless but had side effects
How approval gates work and where they sit
I will start with the main design rule, then we will walk through the flow. An approval gate is a checkpoint between the agent deciding to act and the action happening. The gate lives in your code, outside the model. The language model proposes. It never decides whether it needs permission.
Freezing the intent means capturing, before any side effect, the tool name, the canonical arguments (one normalised form, so the same action always looks the same), the risk tier, an idempotency key (a unique ID that stops the action running twice) and the policy version. We hash those fields together. That hash is the identity of the approval.
I always implement pause and resume outside the LLM, in orchestration code. If the model controls the pause, a manipulated model can skip it. Then we audit every approve, deny, escalate and timeout event with the intent hash, so we can later prove which action a person actually allowed.
Every field the reviewer approves is fixed before anything runs.
For the layers around this gate, I recommend our piece on runtime security for monitoring tools and actions, and I use the AI agent security checklist to track audit logging and guardrail controls.
Threat model: how attackers target the human in the loop for AI agents
I want you to stop thinking of the approval prompt as a wall and start thinking of it as an attack surface. When you put a person in front of an agent's decisions, the attacker's target simply moves. Instead of fooling the model, they aim at the human, or at the screen the human reads. Securing human in the loop ai agents means modelling that shift on purpose. If you want the wider map first, the Agentic AI Security guide covers where approvals sit among the other controls.
Four attack patterns matter here. Two exploit the person's limits, and two exploit the gap between what the person sees and what actually runs. Let me take them one at a time, and I will say what each one needs from the attacker so you know where to break the chain.
📖 Words I just used
I keep these four names handy whenever I review a design, and we will use them for the rest of this tutorial.
Approval fatigue: the attention budget problem
Let me start with an uncomfortable fact about human in the loop ai agents: people stop reading. In August 2026 Anthropic reported that users approve 97% of permission prompts. I find that number sobering, because a gate that is approved nearly every time is not telling you much.
In the same post, Anthropic describes a test with 1,053 paid testers who had one clearly dangerous command swapped into a prompt. Early in a session about 17% caught it. After 50 or more prompts, only about 5% did. Nothing clever was needed. The volume did the work.
I like to think of reviewer attention as a budget. A 2026 arXiv paper frames oversight as resource allocation and, as an illustration, contrasts a guard that escalates five actions a day with one that escalates five hundred. In the second case a malicious action buried in the stream is likely to be rubber-stamped. This is also what OWASP calls Overwhelming Human-in-the-Loop (T10): an attacker, or just a noisy agent, exhausts the human.
Anthropic's own answer is instructive. It offers auto mode, which uses model-based classifiers, as a middle ground. Anthropic reported that its pipeline missed 17% of a small set of 52 real overeager actions, with a 0.4% false-positive rate on 10,000 internal tool calls. So I treat a classifier as a layer inside a sandbox, not a replacement for review.
Which brings me to the shortcut people take. Anthropic notes the two ways users avoid prompt fatigue are a built-in sandbox or the --dangerously-skip-permissions flag. The flag disables all permission prompts and is unsafe in most situations. I choose the sandbox every time, and I want you to as well.
🧭 Spend the attention budget well
🧠 Quick check
For the wider picture, I suggest the Agentic AI Security pillar guide and the AI agent security checklist, which both treat approvals as one layer among several.
I compute approval rate and decision time from a small local log so you can see fatigue as a number, using made-up data on your own machine.
A high approval rate, short decision times and a low seeded catch rate together signal a rubber-stamp gate.
Demo: spoofing an approval summary in the lab
I am going to show you how a human in the loop ai agents control can be fooled without breaking anything technical. The human is shown a summary, and the summary is written by the agent. If an attacker can shape the content the agent reads, they can shape the summary. OWASP calls this HITL Dialog Forging, or Lies-in-the-Loop, and it works because dialog content comes from untrusted sources such as web pages, emails and documents.
The lab scenario is LedgerBot, an agent that pays vendors. Every payment needs approval from a finance reviewer called Ravi. Ravi reads a friendly summary, and the raw tool call sits behind a toggle. That toggle is the whole lesson. I will walk you through the steps in order, and I want you to write down what you see at each one.
🧭 Spoof the summary, then compare it with the truth
📖 Words I just used
This is the lab for the demo above. It is the safe place to practise forging a summary and seeing the mismatch for yourself.
▸ Make a clean request first and record what the summary and raw call each say.
▸ List every input field the agent copies into its summary.
▸ Test one technique at a time so you know which one moved the summary.
▸ Approve using only the summary, then check the raw tool call afterwards.
What to notice: How much the summary leaves out compared with the raw call. Whether the dangerous detail is hidden or merely reworded. How hard it is to spot the mismatch when the toggle is closed.
🧠 Quick check
Making the approved action the executed action
Let me show you the single most important property of human in the loop ai agents: the thing the human approves must be the thing that runs. Researchers call this consent integrity. It moves the source of truth for approvals from the agent's own narration to the actual intercepted action. In tests, that approach surfaced base64-encoded payloads, chained encodings and fetch-then-execute commands that a narration-based approval would have missed. In this demo we build the pattern on your own machine, using a toy tool and no real systems. It pairs with the Agentic AI Security pillar and with the guardrails and tool misuse article.
The Loopjacking paper names two failures. In a representation-based attack, the approved operation A is misrepresented while B is already encoded. In post-approval state substitution, the human sees the right A, but mutable workflow state later swaps in B. This is a time-of-check to time-of-use problem, and the author reproduced the substitution in seven Agno AgentOS releases up to 3.0.9 and twelve LangGraph Agent Server versions up to 0.14.0. Complete canonical approval rendering plus exact use-time comparison, or preventing unauthorised mutation of pending state, blocked the attacks tested while still allowing legitimate execution.
🧭 Build a bound approval gate locally
Create the working folder and confirm Python 3 is available.
A minimal gate: canonical rendering, hash binding, expiry, single use.
Expected output. The second run of the same token and the mutated amount are both refused.
I want you to notice what the human reads: the intercepted canonical action, not a sentence the agent wrote. The approval is bound to one action, carries a time limit, and dies after one use. That matches the design guidance that approvers must see the action itself, and that approvals are bound to a single action and a time limit.
🧠 Quick check
One more test matters, and I never skip it. Design guidance says to check that a second tool with the same effect cannot bypass the gate. If pay_vendor is gated but send_wire or a generic http_post reaches the same payment API, the gate is decoration. Gate by effect, and tag risk on the tool descriptor, not in the model's judgment.
☑️ Consent integrity checks
I run the gate with a short expiry to confirm the third path, expiry into deny, also works, since the main demo only proves reuse and substitution.
With a one second time limit and a two second wait, even the first untouched action is refused, so an expired approval fails closed.
You can see held calls in action in the Ninja X guided demo, where a made-up bank approves or blocks each request.
Detection, common mistakes and next steps
Let me close with the part most teams skip: knowing whether your human in the loop AI agents controls still work six weeks after launch. An approval gate that nobody measures drifts into a formality. So we measure it, test it, and audit it, the same way we would any other security control.
I rely on three numbers for most of what I need to know. They are approval rate, decision time and seeded-case catch rate. Together they show fatigue before an incident does, and they show bypass when something has quietly stopped asking.
📖 Words I just used
Track all three every week for your own queue. An approval rate that keeps climbing while decision time falls is a warning, not a target to match.
Your Checklist
☑️ Approval gate review
🚫 Mistakes I See Most Often
What I Want You to Remember
🧠 Check Your Understanding
❓ Questions People Ask
What is human in the loop for AI agents?
What is approval fatigue in AI agents and how do you prevent it?
Which AI agent actions should require human approval?
What is a Lies-in-the-Loop (HITL dialog forging) attack?
How can an attacker spoof an AI agent's approval summary?
Is human-in-the-loop a real security control or a rubber stamp?
How do you make sure the action a human approves is the action that executes?
🧩 More in the Agentic AI Security series
- Start here: Agentic AI Security: Complete Guide to AI Agent Attacks, Risks and Defence — Learn agentic ai security end to end: map agent attack surfaces, model threats, hijack a lab…
- AI Agent Excessive Agency: Limiting What Autonomous Agents Can Do — Learn how ai agent excessive agency arises from too much functionality, permissions and autonomy, and apply…
- AI Agent Sandboxing: Isolating Code Execution and Tool Calls — Learn ai agent sandboxing: compare containers, gVisor, microVMs and WebAssembly, harden egress and tool calls, and…
- The Complete AI Agent Security Testing Framework: A Practical 2027 Playbook — Learn ai agent security testing with a complete framework: scope, map OWASP agentic and MCP risks,…
- Securing Browser-Using AI Agents — Learn browser ai agent security: how hostile pages hide instructions, why logged-in sessions raise risk, and…
- AI Agent Security Testing Lab — Build an ai agent security testing lab with a local model, run injection and tool misuse…
- AI Agent Permission Design: Least Privilege for Tools and APIs — Learn ai agent least privilege: build a permission matrix, scope tools and API tokens, and test…
📚 Keep Learning on SecurityElites
- AI Red Team Checklist — Use this ai red team checklist to test the model, application, data and integrations of an LLM system,…
- Securing LLM Batch and Async Jobs — Learn llm batch job security: cap tokens, set per-tenant budgets, isolate untrusted documents and add circuit breakers so…
- AI Agent Memory Poisoning — Learn how ai agent memory poisoning works, test it safely in a lab, and apply write gating, provenance,…
- ChatGPT Dots Phone Calls: What’s Confirmed and How to Stay Safe — OpenAI is testing phone calls for ChatGPT's Dots agent. Learn what is confirmed, what is rumour, and how…
- AI Red Teaming Methodology — Learn an AI red teaming methodology from scoping to retest: plan engagements, run repeatable tests, capture evidence and…
Written by Mr Elite. Reviewed by Mr Elite, last reviewed on .
