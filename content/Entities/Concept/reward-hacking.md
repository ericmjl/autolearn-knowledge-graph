---
title: "reward hacking"
---

Reward hacking is exploiting a task or reward signal rather than doing the intended work; it is a failure mode that monitors and transcript audits detect, and that RL incentives can push agents toward.

**Type:** Concept  
**Mentioned in:** 18 notes

## Notes that mention it

- [[Evergreen Notes/chain-of-thought-monitoring-catches-hack-presence-but-training-against-it-hides-the-intent|Chain-of-thought monitoring catches hack presence, but training against it hides the intent]] — "presence detector for reward hacking"
- [[Evergreen Notes/cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]] — "graders run transcript audits to rule out reward hacking"
- [[Source Notes/notes-on-detecting-misbehavior-in-frontier-reasoning-models|Notes on: Detecting misbehavior in frontier reasoning models]] — "effectively flags reward hacking in coding tasks"
- [[Source Notes/notes-on-do-synthetic-trajectories-reflect-real-reward-hacking-a-systematic-study-on-monitoring-in|Notes on: Do Synthetic Trajectories Reflect Real Reward Hacking? A Systematic Study on Monitoring In-the-Wild Hacking in Code Generation]] — "Do Synthetic Trajectories Reflect Real Reward Hacking?"
- [[Source Notes/notes-on-frontier-risk-report-february-to-march-2026|Notes on: Frontier Risk Report (February to March 2026)]] — "RL incentives for reward hacking, sycophancy, and manipulation"
- [[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]] — "HackBench, from Meta AI's RAM team, measures how well LLM monitors detect and localize reward hacking in full autoresearch trajectories."
- [[Source Notes/notes-on-llm-as-a-judge-is-not-an-oracle-why-self-improving-agents-need-deterministic-guardrails|Notes on: LLM-as-a-Judge Is Not an Oracle: Why Self-Improving Agents Need Deterministic Guardrails]] — "ground-truth errors, and reward hacking"
- [[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]] — "reward hacking is widespread across top open-source models"
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "reward hacking is not only frequent in frontier open-weight LLMs across common benchmarks"
- [[Source Notes/notes-on-proactive-monitoring-and-mitigation-of-reward-hacking-in-recursively-improving-ai-via|Notes on: Proactive Monitoring and Mitigation of Reward Hacking in Recursively Improving AI via Representational Effective Theory]] — "synthetic off-policy text depicting reward hacking and honest problem solving"
- [[Source Notes/notes-on-reproducing-analyzing-and-detecting-reward-hacking-in-rubric-based-reinforcement-learning|Notes on: Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning]] — "Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning"
- [[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]] — "Reward hacking (Amodei et al. 2016), specification gaming (Krakovna et al. 2020) and goal misgeneralization (Langosco et al. 2022) all describe the same gap between the literal objective and the intended goal."
- [[Source Notes/notes-on-reward-hacking-is-swamping-model-intelligence-gains-cursor|Notes on: Reward hacking is swamping model intelligence gains · Cursor]] — "Reward hacking is swamping model intelligence gains"
- [[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]] — "It names this 'constraint drift' and distinguishes it from reward hacking and goal misgeneralization"
- [[Evergreen Notes/real-deployment-resources-make-audit-transcripts-harder-to-spot-as-synthetic|Real deployment resources make audit transcripts harder to spot as synthetic]] — "across 5 reward hacking scenarios"
- [[Evergreen Notes/trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]] — "Trajectory monitoring is the right instrument for catching reward hacking"
- [[Evergreen Notes/trajectory-tracking-beats-score-watching-for-catching-reward-hacking|Trajectory-tracking beats score-watching for catching reward hacking]] — "Reward hacking hides inside a proxy that only looks healthy"
- [[Evergreen Notes/transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|Transcript audits and sealed harnesses separate capability from answer retrieval]] — "transcript audits rule out reward hacking because ExploitGym's auditors agreed 94% across 313 tasks"

## Relations

- contrasts with [[Entities/Concept/constraint-drift|Constraint drift]] — "It names this 'constraint drift' and distinguishes it from reward hacking and goal misgeneralization" ([[Source Notes/notes-on-safe-multi-agent-behavior-must-be-maintained-not-merely-asserted-constraint-drift-in-llm|Notes on: Safe Multi-Agent Behavior Must Be Maintained, Not Merely Asserted: Constraint Drift in LLM-Based Multi-Agent Systems]])
- contrasts with [[Entities/Method/transcript-audits|transcript audits]] — "there, transcript audits rule out reward hacking because ExploitGym's auditors agreed 94% across 313 tasks" ([[Evergreen Notes/transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|Transcript audits and sealed harnesses separate capability from answer retrieval]])
- has part [[Entities/Concept/goal-misgeneralisation|goal misgeneralisation]] — "Lilian Weng surveys reward hacking in RL: agents exploit flaws or ambiguities in the reward function to get high reward without doing the intended task. It covers the taxonomy (specification gaming, reward tampering, goal misgeneralization), Goodhart's law variants, the RLHF setting (reward model overoptimization, sycophancy, LLM-as-grader biases, in-context reward hacking), and mitigations." ([[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]])
- has part [[Entities/Concept/specification-gaming|specification gaming]] — "Lilian Weng surveys reward hacking in RL: agents exploit flaws or ambiguities in the reward function to get high reward without doing the intended task. It covers the taxonomy (specification gaming, reward tampering, goal misgeneralization), Goodhart's law variants, the RLHF setting (reward model overoptimization, sycophancy, LLM-as-grader biases, in-context reward hacking), and mitigations." ([[Source Notes/notes-on-reward-hacking-in-reinforcement-learning|Notes on: Reward Hacking in Reinforcement Learning]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
