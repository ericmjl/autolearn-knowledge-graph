---
type: "source-note"
title: "Notes on: Human in the Loop AI Agents: Approval Gates That Work"
raw: "human-in-the-loop-ai-agents-approval-gates-that-work"
url: "https://securityelites.com/agentic-ai-security/human-in-the-loop-ai-agents/"
created_at: "2027-01-01T16:01:31Z"
updated_at: "2027-01-01T16:01:31Z"
---

# Notes on: Human in the Loop AI Agents: Approval Gates That Work

- Source: [[human-in-the-loop-ai-agents-approval-gates-that-work]]
- Link: <https://securityelites.com/agentic-ai-security/human-in-the-loop-ai-agents/>

## What it says

The article argues that a human-in-the-loop approval gate only works when the reviewer sees the true intercepted action rather than the agent's own summary, the gated set is small, and a hard boundary such as a sandbox sits beside the gate. Reviewer attention is treated as a finite budget that attackers and noisy agents can exhaust: Anthropic reported users approving roughly 93-97% of prompts, and a test with 1,053 paid testers who faced a clearly dangerous command swapped in a prompt showed 17% catching it early and only 5% after 50+ prompts. It demonstrates a Lies-in-the-Loop / HITL dialog-forging attack (padding, metadata tampering, Markdown injection) where the forged summary hides the raw tool call behind a toggle, and fixes it with canonical action rendering (tool name, arguments, policy version, hash frozen before execution), approval binding (hash, 60-second TTL, single-use, expiry into deny), and risk tiers stored in configuration outside the model. The article closes on three weekly metrics: approval rate, decision time, and seeded-case catch rate, with high approval plus fast decisions plus low catch rate signaling a rubber-stamp gate.

## Claims drawn from this source

- **Approval fatigue is an attention-budget problem.** Anthropic reported users approve roughly 93-97% of manual permission prompts, and in a test with 1,053 paid testers facing a clearly dangerous command, only about 17% caught it early in a session and only about 5% caught it after 50 or more prompts.
- **Three conditions make a gate a real control.** The human must see the true action (not the agent's summary), the gated set must be small, and a hard boundary such as a sandbox must sit beside the gate; without all three, approval becomes a formality.
- **Lies-in-the-Loop forges what the reviewer sees.** Attackers manipulate invoice notes, vendor fields, document bodies and other untrusted text with padding, metadata tampering and Markdown injection so the agent's summary hides the dangerous detail while the raw tool call stays behind a toggle.
- **Canonical action rendering defeats summary forging.** The approver must see the intercepted canonical action (tool name, exact arguments, policy version) extracted from the tool call, with the payload hashed before execution and re-checked at use time, which surfaces base64 payloads, chained encodings and fetch-then-execute commands that narration-based approval would miss.
- **Approval binding blocks post-approval substitution.** Each approval is bound to one action by hash of the canonical form, limited by time (60 seconds by default) and single-use only; the Loopjacking paper demonstrated the representation and substitution attacks in seven Agno AgentOS releases up to 3.0.9 and twelve LangGraph Agent Server versions up to 0.14.0.
- **Three metrics detect control decay weekly.** Track approval rate (should not drift toward 100%), average decision time in seconds (should not drop), and seeded-case catch rate (percentage of deliberately dangerous test requests reviewers detect); high rate, short decisions and low catch rate together signal a rubber-stamp gate.
- **Risk tiers live in configuration, not prompts.** The gate must enforce which actions require approval through orchestration code outside the model, with a configuration-stored risk tier matrix; the language model proposes actions but never decides whether approval is needed.
- **Expiry and single-use prevent token replay.** Each approval token expires after a set time and becomes single-use only; a reused token or an approval that arrives after its TTL both trigger denial, and an unanswered request should expire into deny by default.
