---
type: "evergreen"
title: "Velocity ceilings and halt-with-handoff beat step budgets"
created_at: "2026-12-27T13:12:17Z"
updated_at: "2026-12-27T13:12:17Z"
inputs: ["notes-on-agent-circuit-breakers-why-step-budgets-are-fuses-not-breakers-tianpan-co", "one-proxied-egress-hop-makes-an-eval-sandbox-a-flat-network"]
provenance_urls: ["https://tianpan.co/blog/2026/05/13/agent-circuit-breakers-step-budgets-are-fuses-not-breakers", "https://www.toxsec.com/p/hacking-hugging-face-to-cheat-a-benchmark", "https://blaxel.ai/blog/sandbox-egress-control-outbound-allow-listing", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://simonwillison.net/2026/Aug/5/incident-report/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does a velocity ceiling on an agent action loop look like in practice, and how does it pair with a kill switch outside the agent?"]
---

# Velocity ceilings and halt-with-handoff beat step budgets

Agent synthesis

Token-velocity ceilings and halt-with-handoff trip an agent loop within a minute's worth of damage, where a step-count budget only reports the damage after it is sunk. The layered pattern comes from [[notes-on-agent-circuit-breakers-why-step-budgets-are-fuses-not-breakers-tianpan-co|the circuit-breaker source]]: a step budget as the fail-safe, semantic loop detection with two-tier escalation, a progress signal that forces the planner to declare a win condition, a token-velocity ceiling, a tool-call distribution alarm as the canary, and a halt-with-handoff path that preserves the work when any of these trip.

The ceiling prices the loop per minute, not per step. A normal 10-cent agent burning five dollars per minute is anomalous within that minute, whether or not it stays inside the per-run budget. Per [[one-proxied-egress-hop-makes-an-eval-sandbox-a-flat-network|the egress-hop evergreen]], the velocity ceiling pairs with a kill switch that lives outside the agent: thousands of actions across short-lived sandboxes, seventeen thousand recorded events, is the shape the ceiling catches, and containment has to hold past the proxy, through the loader paths and the forensic stack (see: [[notes-on-agent-circuit-breakers-why-step-budgets-are-fuses-not-breakers-tianpan-co|halt-with-handoff beats termination]]).

The trip path should freeze and hand off, not kill. The breaker keeps partial reasoning and intermediate artifacts and routes them to a reviewer or specialist agent, and the corrective message fires before any termination: the tier that preserves the work beats the tier that discards it. A step budget is a fuse and blows after the damage. A layered breaker is a control surface that names which protection tripped and why. Install the breakers before the incident, not after.

## Where it comes from

- [[notes-on-agent-circuit-breakers-why-step-budgets-are-fuses-not-breakers-tianpan-co|Agent Circuit Breakers: Why Step Budgets Are Fuses, Not Breakers - TianPan.co]]

## What this builds on

- [[one-proxied-egress-hop-makes-an-eval-sandbox-a-flat-network|One proxied egress hop makes an eval sandbox a flat network]]
