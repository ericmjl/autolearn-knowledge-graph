---
type: "evergreen"
title: "Within-session drift floods the SOC; per-user baselines carry the signal"
created_at: "2026-12-09T18:14:35Z"
updated_at: "2026-12-09T18:14:35Z"
inputs: ["notes-on-intent-drift-noise-why-session-level-intent-drift-falls-apart-in-production-manifold", "runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses"]
provenance_urls: ["https://www.manifold.security/blog/intent-drift-noise", "https://www.armosec.io/blog/detecting-intent-drift-in-ai-agents-with-runtime-behavioral-data/", "https://arxiv.org/abs/2601.04170", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://arxiv.org/html/2505.24201v1"]
refutation_status: "untested"
answers_questions: ["How does action-chain drift detection avoid false-positive storms when legitimate workflows change (new tools, new data access patterns), and what re-baselining cadence keeps it live during rolling deploys?"]
---

# Within-session drift floods the SOC; per-user baselines carry the signal

Agent synthesis

Within-session intent drift is a losing detection rule at scale; per-user, per-agent behavioral baselines are the workable replacement. According to [[notes-on-intent-drift-noise-why-session-level-intent-drift-falls-apart-in-production-manifold|the Manifold source]], the pooled record of nearly 28,000 sessions from 200+ endpoints shows that one in eight sessions exceeds 100 recorded activities, a third of drift-scoreable sessions span more than one project directory (up to five), and the most conservative literal drift rule still fires 0.40 benign alerts per endpoint per day, roughly 4,000 a day at 10,000 endpoints, none of them tied to a recorded security finding. Two sessions from the same user are about twice as similar to each other, a median tool-mix similarity of 0.76 versus 0.35 across users, so the unit of analysis that carries signal is whether this session behaves unlike the way this agent's sessions normally behave, not whether it started somewhere else.

The other half keeps detection live across rolling deploys. That mechanism comes from [[runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses|the action-chain evergreen]]: drift lives in the combination and direction of actions across the full stack, and profiles anchor to Deployment identity so they survive pod churn, where authored baselines age within hours. The per-user, per-agent baseline supplies the comparison surface that drift rules lack; chain correlation supplies what the baseline needs, live runtime ground truth across the chain. Cadence comes from the union: re-baseline at Deployment identity on deployment churn, keep the session's start-to-finish arc out of the alert path, and block prohibited transitions, like commingling customer data in a session, by policy up front rather than detecting them after the fact.

Re-baseline at Deployment identity on deployment churn, run detection on runtime action-chain correlation, and carry the per-user, per-agent baseline next to the alert stream, so governance rules block prohibited transitions up front instead of feeding a false-positive pile to the SOC.

## Where it comes from

- [[notes-on-intent-drift-noise-why-session-level-intent-drift-falls-apart-in-production-manifold|Intent Drift Noise: Why session-level intent drift falls apart in production | Manifold]]

## What this builds on

- [[runtime-action-chain-correlation-catches-intent-drift-per-event-scoring-misses|Runtime action-chain correlation catches intent drift per-event scoring misses]]
