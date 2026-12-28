---
type: "evergreen"
title: "Per-action risk tiers, not a global toggle, decide which writes need approval"
created_at: "2026-12-28T01:09:47Z"
updated_at: "2026-12-28T01:09:47Z"
inputs: ["notes-on-which-agent-actions-need-a-human-approval-gate-and-how-to-keep-the-gate-meaningful", "approval-fatigue-breaks-the-action-layer-gate-unless-approvals-stay-bounded"]
provenance_urls: ["https://databackfill.com/blog/which-agent-actions-need-a-human-approval-gate-and-how-to-keep-the-gat", "https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates", "https://dev.to/max_quimby/your-agent-has-a-lethal-trifecta-nobody-shipped-a-fix-for-5233", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams decide which actions need human approval when the agent reads attacker-controlled content but only writes without sending data out?"]
---

# Per-action risk tiers, not a global toggle, decide which writes need approval

Agent synthesis

Which actions need approval is decided per action, not by a global toggle. A global gate trains reviewers to click yes without reading; no gate lets the first bad refund or production delete happen with no one watching.

According to [[notes-on-which-agent-actions-need-a-human-approval-gate-and-how-to-keep-the-gate-meaningful|the DataBackfill source]], every distinct tool or action earns a row in a classification table, scored on reversibility (cheap undo or one-way door), blast radius (one record or a cascade across systems), signal quality (agent confidence and historical error rate), and business criticality (a support ticket or a customer, compliance, or outage). Four tiers follow: observe, recommend, act-with-approval, autonomous. An action earns autonomous status only on an operational track record at the approval tier, not on sandbox tests. Urgency and risk are separate axes: a high-urgency, low-blast-radius action can run autonomously, while a quiet but high-blast-radius action should not skip the gate just because it is not time-sensitive.

Gate placement follows topology. A single agent owning the task can pause inside its own tool-call boundary; a multi-agent pipeline needs the checkpoint at the workflow layer as an explicit suspend/resume step, because retries, timeouts, and escalation logic are hard to express inside one agent's internals. The gate also needs a named owner and an SLA: an unanswered escalation is a structural gap, not a patchable staffing gap.

In [[approval-fatigue-breaks-the-action-layer-gate-unless-approvals-stay-bounded|the approval-fatigue evergreen]], bounded actions, visible evidence, payload-bound approval, and post-execution verification keep the reviewer's attention real even when the gate fires often. Tiering decides which actions ever reach the gate; bounded, payload-bound approval keeps the gate honest once it fires. The fatigue record (roughly 93% of prompts approved, fatigue within weeks) is what an untiered, noisy gate produces. Approval gating complements access scoping: a perfect gate on an over-privileged credential is one bypassed click from the same outcome.

Score every action against the four questions before building, name a specific queue owner with an escalation SLA, place the checkpoint at the topology-appropriate layer, and promote an action to autonomous only on operational evidence at the approval tier.

## Where it comes from

- [[notes-on-which-agent-actions-need-a-human-approval-gate-and-how-to-keep-the-gate-meaningful|Which Agent Actions Need a Human Approval Gate (And How to Keep the Gate Meaningful) | DataBackfill]]

## What this builds on

- [[approval-fatigue-breaks-the-action-layer-gate-unless-approvals-stay-bounded|Approval fatigue breaks the action-layer gate unless approvals stay bounded]]
