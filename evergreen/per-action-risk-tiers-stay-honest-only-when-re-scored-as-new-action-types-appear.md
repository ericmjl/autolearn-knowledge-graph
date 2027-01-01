---
type: "evergreen"
title: "Per-action risk tiers stay honest only when re-scored as new action types appear"
created_at: "2027-01-01T01:06:25Z"
updated_at: "2027-01-01T01:06:25Z"
inputs: ["notes-on-risk-tiered-human-approval-gates-for-agent-actions-ai-infrastructure-knowledge-base", "per-action-risk-tiers-not-a-global-toggle-decide-which-writes-need-approval"]
provenance_urls: ["https://ai-infrastructure.net/agent-risk-tiered-approval/", "https://databackfill.com/blog/which-agent-actions-need-a-human-approval-gate-and-how-to-keep-the-gat", "https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates", "https://dev.to/max_quimby/your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for-5233", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should per-action risk tiers get re-scored as operational evidence accumulates, and what exactly should the promotion gate measure?"]
---

# Per-action risk tiers stay honest only when re-scored as new action types appear

Agent synthesis

Per-action risk tiers stay honest only when they get re-scored as new action types appear, because a classification frozen at launch silently hands every action that did not exist yet the most permissive default. According to [[notes-on-risk-tiered-human-approval-gates-for-agent-actions-ai-infrastructure-knowledge-base|the risk-tiered-approval source]], blast radius and data sensitivity combine into a 0..6 score that sets the baseline tier (auto at 1 or below, validate at 3 or below, approve at 5 or below, multi-approve above), while reversibility and regulatory impact act as a floor that never lowers the tier: an irreversible or regulatory-impact action cannot drop below approve even at a trivial score, and raising any risk factor must never lower the assigned tier. The ladder then maps that score onto four rungs, auto for low-impact reversible work, validate for an automated secondary check that resolves only to proceed or escalate, approve for one human via MCP elicitation or LangGraph human-in-the-loop, and multi-approve for two or more distinct non-requester signers.

Which writes reach the gate, and how fast an action should be promoted, comes from [[per-action-risk-tiers-not-a-global-toggle-decide-which-writes-need-approval|the per-action tiering evergreen]]. The rung-setting classification needs its own survival test: a Validate gate that never answers with a third outcome, a maker-checker invariant that rejects self-approval and double-counted replays, and a monotonicity test run on the classifier itself. A gate with a perfect promotion policy on a stale tier is governance theater, and a correctly scored tier that is never re-validated when new tools or action types appear is governance theater with extra steps.

Graduated oversight preserves 84-97% of agentic coding velocity (91% central estimate) while keeping compliance evidence coverage. Calibrating oversight to the actual risk of an action rather than uniform approval everywhere keeps the ladder credible. Re-run the classifier whenever a new tool or action type appears, treat an unclassified action as the highest tier it is, and adversarially test the Validate check and the maker-checker invariant alongside the tier assignment itself. (see: [[per-action-risk-tiers-not-a-global-toggle-decide-which-writes-need-approval|per-action risk tiers, not a global toggle, decide which writes need approval]])

## Where it comes from

- [[notes-on-risk-tiered-human-approval-gates-for-agent-actions-ai-infrastructure-knowledge-base|Risk-Tiered Human Approval Gates for Agent Actions - AI Infrastructure Knowledge Base]]

## What this builds on

- [[per-action-risk-tiers-not-a-global-toggle-decide-which-writes-need-approval|Per-action risk tiers, not a global toggle, decide which writes need approval]]
