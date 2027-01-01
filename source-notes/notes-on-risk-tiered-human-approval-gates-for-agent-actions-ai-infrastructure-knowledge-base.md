---
type: "source-note"
title: "Notes on: Risk-Tiered Human Approval Gates for Agent Actions - AI Infrastructure Knowledge Base"
raw: "risk-tiered-human-approval-gates-for-agent-actions-ai-infrastructure-knowledge-base"
url: "https://ai-infrastructure.net/agent-risk-tiered-approval/"
created_at: "2027-01-01T01:01:32Z"
updated_at: "2027-01-01T01:01:32Z"
---

# Notes on: Risk-Tiered Human Approval Gates for Agent Actions - AI Infrastructure Knowledge Base

- Source: [[risk-tiered-human-approval-gates-for-agent-actions-ai-infrastructure-knowledge-base]]
- Link: <https://ai-infrastructure.net/agent-risk-tiered-approval/>

## What it says

The source lays out a four-rung ladder (auto, validate, approve, multi-approve) for routing agent actions by consequence, with MCP elicitation and LangGraph human-in-the-loop as the Approve rung, a hard floor that keeps irreversible or regulatory-impact actions from dropping to Auto, and a maker-checker invariant for the Multi-approve rung. It also flags that tier classification can go stale when new tools or action types appear, and that the Validate check itself can silently rubber-stamp.

## Claims drawn from this source

- **Four rungs, cheapest to most expensive.** Auto (no gate, logged), Validate (automated secondary check with no third outcome: pass proceeds, fail escalates to Approve), Approve (one human, blocking synchronous consent via MCP elicitation or LangGraph human-in-the-loop interrupt), Multi-approve (two or more distinct non-requester humans).
- **GAIE reports 84-97% velocity preserved.** The GAIE framework, a three-tier graduated oversight model for regulated-domain agentic coding, reports graduated oversight preserves 84-97% of agentic coding velocity (91% central estimate) while maintaining compliance evidence coverage.
- **Classification scores blast radius and data sensitivity, with reversibility and regulatory impact as a floor.** A combined score in 0..6 picks the baseline tier (auto <=1, validate <=3, approve <=5, multi_approve above); reversibility and regulatory impact never lower the tier, they floor it: an irreversible or regulatory-impact action cannot be downgraded below approve. The classifier is also tested for monotonicity: raising any risk factor must never lower the assigned tier.
- **MCP elicitation gives three responses, never a silent close.** The elicitation/create form-mode request yields accept (with data), decline (explicit no), or cancel (dismissed without choice); cancel is not decline. Form mode must not carry secrets such as passwords, API keys, or access tokens; those route through URL mode instead.
- **LangGraph HITL persists state and resumes on four decisions.** The middleware checks each proposed tool call against a policy; when review is needed it issues an interrupt, persists state through a checkpointer, and resumes on approve, edit, reject, or respond.
- **Multi-approve requires maker-checker distinctness.** The requester cannot be one of the required approvers, and a single approver's approval must not be double-counted as two distinct signers; the gate authorizes only once enough DISTINCT non-requester approvers sign off.
- **Tier assignment can silently go stale.** The failure modes call out a tier classification set once at launch and never revisited as new tools or action types are added, so a new higher-risk action silently inherits the most permissive default; a companion open question asks whether tier assignment is reviewed when a new tool or action type is added.
- **The Validate check itself must be adversarially tested.** A check that always returns true is not a gate but a rubber stamp with extra steps; the source lists this as an open validation question alongside server-side enforcement of the multi-approve invariant.
