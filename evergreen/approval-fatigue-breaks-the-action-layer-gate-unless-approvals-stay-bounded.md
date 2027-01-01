---
type: "evergreen"
title: "Approval fatigue breaks the action-layer gate unless approvals stay bounded"
created_at: "2026-12-24T06:09:41Z"
updated_at: "2027-01-01T16:07:06Z"
inputs: ["notes-on-approval-fatigue-in-ai-agents-and-how-to-test-for-it", "action-layer-monitoring-and-human-gates-close-the-trifecta-circuit", "notes-on-human-in-the-loop-ai-agents-approval-gates-that-work"]
provenance_urls: ["https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates", "https://dev.to/max_quimby/your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for-5233", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents", "https://securityelites.com/agentic-ai-security/human-in-the-loop-ai-agents/"]
refutation_status: "untested"
answers_questions: ["How do action-layer monitoring and human approval gates behave under approval fatigue, when the agent acts frequently?", "When the approval rate stays high and decisions stay fast, how do you measure whether approval fatigue is actually eroding the human gate?"]
---

# Approval fatigue breaks the action-layer gate unless approvals stay bounded

Agent synthesis

Approval fatigue erodes the action-layer gate: a reviewer who approves by habit stops separating safe actions from unsafe ones. Prompt-layer guardrails never see a hijacked action as different from a legitimate one, so the human gate's value rests on the reviewer actually checking the card. According to [[notes-on-approval-fatigue-in-ai-agents-and-how-to-test-for-it|the approval-fatigue source]], four conditions keep that check real: a bounded action from a short list of known operations, visible evidence and blast radius, approval bound to the exact payload at the exact state revision, and fresh verification after execution. Only the first condition bounds the action itself; the other three defend the reviewer's attention.

The empirical record is sobering. Anthropic reported that users approved roughly 93% of permission prompts, that approval fatigue showed up within weeks, and that experienced users auto-approve roughly twice as often as new users. Parasuraman and Manzey find complacency under multi-task load that simple practice cannot undo; Goddard et al found that erroneous decision-support advice raised the risk of an incorrect decision by 26%. Hospital alert override rates run 46.2% to 96.2%, with 29.4% to 100% of overrides judged appropriate, so a high approval rate alone proves nothing. A near-100% rate with seconds-long decisions is a reason to investigate, not a green light.

The [[notes-on-human-in-the-loop-ai-agents-approval-gates-that-work|approval-gates source]] adds the seeded-case catch rate: in a test with 1,053 paid testers who faced a clearly dangerous command swapped into a prompt, about 17% caught it early in the session, but only about 5% caught it after 50 or more prompts. That share of deliberately dangerous test requests detected, tracked weekly beside the approval rate and mean decision time, turns fatigue into a dated verdict rather than a flat queue view: a high rate with fast decisions and a falling catch rate is a rubber-stamp gate. The gate also needs canonical rendering of the intercepted action (tool name, exact arguments, policy version) rather than the agent's own summary, a hash binding the approval to the exact payload at a 60-second expiry and a single use, and risk tiers stored in configuration outside the model so the model proposes without deciding whether approval is needed.

The trifecta circuit needs exactly this attention discipline. According to [[action-layer-monitoring-and-human-gates-close-the-trifecta-circuit|the action-layer note]], the human gate is the control that closes it. The approval rates and outcomes convert that prescription into a measured instrument: track the approval rate, time from prompt to decision, denials and modifications, requests per on-call shift, the share of approved actions whose post-action check failed, and the seeded-case catch rate weekly. Move routine safety into the environment, where Anthropic's sandbox cut permission prompts by 84% internally, and graduate consistently approved triggers to autonomous only after bounded, evidenced review for two to four weeks. A high approval rate does not prove inattention by itself, and a classifier is not a free replacement, so keep a human owner for the decisions that matter (see: [[action-layer-monitoring-and-human-gates-close-the-trifecta-circuit|the approval boundary]]).

Run the gate with bounded actions, evidence and blast radius on the card, payload-bound approval, fresh post-execution verification, and per-action-type gate metrics rather than trusting the approval rate alone.

## Where it comes from

- [[notes-on-approval-fatigue-in-ai-agents-and-how-to-test-for-it|Approval Fatigue in AI Agents and How to Test for It]]
- [[notes-on-human-in-the-loop-ai-agents-approval-gates-that-work|Human in the Loop AI Agents: Approval Gates That Work]]

## What this builds on

- [[action-layer-monitoring-and-human-gates-close-the-trifecta-circuit|Action-layer monitoring and human gates close the trifecta circuit]]
