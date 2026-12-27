---
type: "evergreen"
title: "A variance pilot sizes the seed budget for multi-agent simulation"
created_at: "2026-12-27T08:13:58Z"
updated_at: "2026-12-27T08:13:58Z"
inputs: ["notes-on-reproducibility-challenges-in-multi-agent-llm-experiments-the-key-ideas", "simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates", "pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause"]
provenance_urls: ["https://scixa.com/en/article/reproducibility-challenges-in-multi-agent-llm-experiments", "https://agentswarms.fyi/blog/multi-agent-simulation-testing-agentic-workflows-sandbox", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents", "https://huggingface.co/blog/ibm-research/itbenchandmast"]
refutation_status: "untested"
answers_questions: ["In multi-agent simulation, how do you set the number of seeds and what do you do when seeds disagree on pass rate?"]
---

# A variance pilot sizes the seed budget for multi-agent simulation

Agent synthesis

A multi-agent simulation publishes a distribution, and the run count is sized from a variance pilot, not chosen by gut. Run the same configuration about five times, record the per-run outcome, compute the sample standard deviation, and price the confirmatory experiment with R = (1.96 * sigma / w)^2 for a target half-width w; precision improves with the square root of R while cost grows linearly with runs and superlinearly with the turn horizon, so the pilot's sigma is the first number the experiment reports.

According to [[notes-on-reproducibility-challenges-in-multi-agent-llm-experiments-the-key-ideas|the reproducibility source]], the transcript space grows as k^T and the probability of never deviating falls as (1 - p)^T, so within-run turns cannot average out variance and only independent runs stabilize the outcome. Pass-rate over many seeded runs is the honest metric for a swarm in [[simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|the simulation note]], and the pilot arithmetic prices that many. Bimodality and heavy tails need stating: when seeds disagree, the mean can land between attractors and describe no run that ever occurred, so the result is reported distributionally, like convention X emerged in fraction f of runs under configuration C.

The seed policy is part of the result: which randomness the seeds control, which they do not, the environmental window in which runs were collected, and the run-count rationale all belong in the report, alongside the per-run outcome summary (mean, standard deviation, minimum, maximum) and shape information such as a histogram or box plot with explicit multimodality notes. Failures are grouped by cause in [[pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|the failure-taxonomy note]], and [[notes-on-reproducibility-challenges-in-multi-agent-llm-experiments-the-key-ideas|the reproducibility source]] fixes how many seeds are needed to measure that distribution honestly. Report variance before means, state the shape rather than the best draw, and never ship a mean without its standard deviation.

## Where it comes from

- [[notes-on-reproducibility-challenges-in-multi-agent-llm-experiments-the-key-ideas|Reproducibility Challenges in Multi-Agent LLM Experiments: The Key Ideas]]

## What this builds on

- [[simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]]
- [[pass-rate-over-seeds-is-noise-until-failures-are-grouped-by-cause|Pass-rate over seeds is noise until failures are grouped by cause]]
