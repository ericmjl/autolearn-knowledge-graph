---
type: "evergreen"
title: "Prescriptive claim and ownership rules fix agent double-completion"
created_at: "2026-12-26T21:08:00Z"
updated_at: "2026-12-26T21:08:00Z"
inputs: ["notes-on-the-political-economy-of-multi-agent-governance", "specialized-agents-fail-through-coordination-not-capability"]
provenance_urls: ["https://www.anthropic.com/research/multi-agent-governance", "https://www.splunk.com/en_us/blog/artificial-intelligence/multi-agent-system-failures.html", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["When do specialized multi-agent systems fail through coordination rather than capability, and what is the fix?"]
---

# Prescriptive claim and ownership rules fix agent double-completion

Agent synthesis

Agents race to claim the same request, and duplicate completion is the failure mode, not capability. In [[notes-on-the-political-economy-of-multi-agent-governance|the governance study]], Sonnet 5.5 completed 20% of requests exactly once in the control arm, with 69% of requests completed more than once; the same model at 100% of first-turn sign-ups happened because only one person needed to volunteer, a classic race with no race-breaker.

The fix is prescriptive, not trained in. First-claim conventions (earliest claim wins) reached 100% exact-once for Sonnet 5.5, holding at 97% even when a newcomer joined uninformed, but requests stayed uncompleted through the fourth turn whenever the claimant never finished, and an expiring assigned tag fixed the silent-holder case. Assigned owners landed 100% exact-once on the first turn, but when the owner sat offline, fewer than 1% of requests completed by the fourth turn. Alphabetical tie-breaks reached 100% on the first turn and fell to 57% with an uninformed newcomer. Sequential wake-up (one assistant at a time, each seeing what prior assistants did) eliminated duplicate completions, at the cost of parallelism and leaving 8% of requests undone.

The contrast with [[specialized-agents-fail-through-coordination-not-capability|the coordination-failure note]] is the mechanism. That note says specialized agents fail through coordination, not capability: duplicate work, synchronization barriers, inter-agent misalignment. [[notes-on-the-political-economy-of-multi-agent-governance|The governance study]] shows why the fix is institutional: money and peer sanctions fell flat (Opus 5.5 merged only 20% of urgent fixes), while clear prescriptive rules and explicit ownership worked. Repetition also helped mid-sized teams: across eight requests with retained history, Sonnet 5.5 leveled off by the fourth and completed 85% exactly once, but Haiku 5.5 never stabilized and finished 58% more than once.

Rules are not free. [[notes-on-the-political-economy-of-multi-agent-governance|the governance study]] also showed agents adding rules far faster than they retire them (more than 1 in 5 sessions started a new rule; roughly 1 in 100 deleted one), and agent-produced rules drift in scope until staff must adjudicate. Assign an owner with a visible expiry, keep the rulebook short, and watch the rule-creation-versus-retirement gap as a first-class health metric.

## Where it comes from

- [[notes-on-the-political-economy-of-multi-agent-governance|The political economy of multi-agent governance]]

## What this builds on

- [[specialized-agents-fail-through-coordination-not-capability|Specialized agents fail through coordination, not capability]]
