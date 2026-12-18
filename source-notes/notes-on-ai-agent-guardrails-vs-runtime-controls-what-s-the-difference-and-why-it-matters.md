---
type: "source-note"
title: "Notes on: AI Agent Guardrails vs. Runtime Controls: What's the Difference (and Why It Matters)"
raw: "ai-agent-guardrails-vs-runtime-controls-what-s-the-difference-and-why-it-matters"
url: "https://blog.usesalus.ai/p/ai-agent-guardrails-vs-runtime-controls-what-s-the-difference-and-why-it-matters"
created_at: "2026-12-18T02:02:41Z"
updated_at: "2026-12-18T02:02:41Z"
---

# Notes on: AI Agent Guardrails vs. Runtime Controls: What's the Difference (and Why It Matters)

- Source: [[ai-agent-guardrails-vs-runtime-controls-what-s-the-difference-and-why-it-matters]]
- Link: <https://blog.usesalus.ai/p/ai-agent-guardrails-vs-runtime-controls-what-s-the-difference-and-why-it-matters>

## What it says

A 2026-08-17 Salus newsletter piece argues that most production guardrail stacks evaluate the agent before deployment, at session start, or by amount threshold, but nothing evaluates the specific proposed action at the moment it commits. The gap is closed by a runtime control plane that checks the action against policy and evidence before execution, returning structured feedback rather than a hard block. Benchmark numbers on AgentDojo show this can lower prompt-injection attack success while raising task utility. The piece recommends starting with the single riskiest action: replay recent traces, write an explicit policy, run the check in shadow mode, then enforce.

## Claims drawn from this source

- **Evals, permissions, and thresholds each miss the commit moment.** Evals happen once offline before deployment; permissions set abstract scope at session start; thresholds check only the amount, never whether the action is correct, so a $180 refund to the wrong customer passes the same check as a $180 refund to the correct one.
- **Action-level evaluation checks identity, evidence, and action type.** Closing the gap means verifying the identity behind the request, whether the evidence in the conversation supports the action, and whether the action warrants a second check regardless of size.
- **Failure response is structured feedback, not a hard block.** An action that fails the check usually gets structured feedback the agent can act on: verify the caller's identity, confirm the record, then retry.
- **Runtime control plane checks actions before the backend executes them.** Salus is a runtime control plane between agents and tools: every proposed action is checked against policy and evidence before execution, with blocked, clarified, or escalated actions carrying a decision receipt; most actions ship untouched.
- **Shadow mode plus replay is the practical starting path.** Start with the single riskiest action, replay recent traces to see what the agent has actually been doing, write an explicit policy for that one action, run the check in shadow mode alongside production, and only turn on enforcement once you trust the decisions.
- **Action checking lowered attack success while raising utility.** On AgentDojo (Banking and Workspace environments, GPT-4o-mini, three repetitions each), adding Salus at the commit moment lowered mean prompt-injection attack success from 47.7% to 0.69% in banking, while workspace task utility rose from 37.5% to 64.4% as attack success fell from 17.1% to 1.73%.
- **Governance is being absorbed piecemeal instead of bought as a category.** Across more than 200 companies building agents that take real actions, almost none had anything evaluating the specific action at the moment it fired; at least six shipped a named governance component, and a mid-2026 market analysis found essentially no standalone human-approval-agent deals since 2024, implying oversight is being built piecemeal into vertical products rather than bought separately.
