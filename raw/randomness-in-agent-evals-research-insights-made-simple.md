---
type: "raw-source"
title: "Randomness in Agent Evals… - Research Insights Made Simple"
url: "https://polomodov.tech/en/research-insights/randomness-in-agentic-evals/"
url_aliases: []
url_sha256: "e27dfd994a65a8bb"
fetched_at: "2026-12-17T03:02:36Z"
fetch_status: "ok"
added: "2026-12-17T03:02:36Z"
---

# Randomness in Agent Evals… - Research Insights Made Simple

- What this is: Web page from polomodov.tech, by Александр Поломодов, dated 2026-11-02.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: pass^k simulation and artifact-level checks (question 0)
- Link: <https://polomodov.tech/en/research-insights/randomness-in-agentic-evals/>

---

all episodes
Randomness in Agent Evals: Improvement or Noise?
Episode participants
A solo episode without invited guests.
What we discussed on the recording
Alexander Polomodov continues the agent evaluation discussion by asking how precise a measurement is. A hypothetical increase from 31% to 33% after an instruction change does not yet establish improvement. In On Randomness in Agentic Evals, unchanged DeepSWE-preview with R2E-Gym scores between 31.6% and 37.0% across ten runs. That 5.4 percentage point range shows why isolated scores are risky. The experiment covers SWE-bench Verified, three models, two harnesses, and two temperatures, with both harnesses retaining complete histories.
A matrix of tasks and runs separates average run performance from consistency on an individual task. Zero temperature does not guarantee determinism: precision, parallelism, and request batching affect computation. The host then explains pass@k and pass^k. The former measures at least one success across attempts; the latter requires success in every attempt. Automatic verification and inexpensive retries favour the first perspective; dependable execution calls for the second.
Trajectory analysis shows how an early token difference can redirect a solution. In a Django task, Qwen3-32B at zero temperature diverges at token 94, after which one attempt succeeds and the other fails. The paper’s appendix calculates repetitions for an expected effect and observed variation. Alexander compares this with planning an A/B test: small differences are harder to detect, and additional observations cost money.
The practical recommendation is to report average pass@1, standard deviation, and scenario-appropriate pass@k and pass^k. An insufficient repeat budget can leave an effect unresolved, which does not establish its absence. The numerical findings are limited to one Python benchmark, open-weight models, and harnesses without history compaction. Tool limits also differ. The methodology sets up later AGENTS.md and DeltaSelect reviews. Timestamps follow the Podster audio; alignment with the YouTube timeline was not measured separately.
Links to episodes mentioned
- No. 42. Agent evals: how to know the agent succeeded — mentioned at ≈8:20 (Podster)
