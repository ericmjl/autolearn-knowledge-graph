---
type: "source-note"
title: "Notes on: Reproducibility Challenges in Multi-Agent LLM Experiments: The Key Ideas"
raw: "reproducibility-challenges-in-multi-agent-llm-experiments-the-key-ideas"
url: "https://scixa.com/en/article/reproducibility-challenges-in-multi-agent-llm-experiments"
created_at: "2026-12-27T08:02:44Z"
updated_at: "2026-12-27T08:02:44Z"
---

# Notes on: Reproducibility Challenges in Multi-Agent LLM Experiments: The Key Ideas

- Source: [[reproducibility-challenges-in-multi-agent-llm-experiments-the-key-ideas]]
- Link: <https://scixa.com/en/article/reproducibility-challenges-in-multi-agent-llm-experiments>

## What it says

The article argues that reproducibility in multi-agent LLM experiments must be engineered as a property of the experimental system, not hoped for from its components. An interactive population of agents samples N interacting processes across T turns, where every message conditions later samples, so run-to-run variance compounds multiplicatively and a configuration's result is a distribution over trajectories rather than a number. The recipe is: pin every mutable artifact (model weights or endpoint fingerprint, prompts by hash, framework, environment), seed every source of randomness that can be seeded, log every transcript in full, build deterministic replay as a routine test, and report variance before reporting means. Reporting obligations for each condition: run count, per-run outcome summary (mean, std, min, max), shape information (histogram or box plot, noted multimodality), run-count rationale (pilot-derived sigma and target width), seed policy including what the seeds did not control, and the environmental window. The replication budget is sized from a variance pilot of about five cheap runs, then R = (1.96*sigma/w)^2 runs for a target half-width w, so precision improves with root-R while cost grows linearly with runs and transcripts.

## Claims drawn from this source

- **Multi-agent outcomes are distributions over trajectories, not numbers.** A configuration's finding is 'convention X emerged in some fraction of runs under configuration C'; reporting a single run or the best outcome converts a stochastic process into an anecdote.
- **Run count, not turn count, is the replication budget.** Turns within one run are dependent draws that cannot average out variance; only averaging over independent runs stabilizes the run's outcome, so run count is the replication budget.
- **Variance pilot before confirmatory runs.** Run the identical configuration a small number of times (five is a common practical floor), record the per-run outcome, and compute the sample standard deviation; that number, not the mean of the pilot, is the experiment's first finding.
- **Budget sizing identities.** SEM = sigma/sqrt(R), and R = (1.96*sigma/w)^2 for target half-width w; illustrative values sigma=12, w=5 give about 23 runs, and halving error bars quadruples the runs.
- **Cost scales linearly with runs and superlinearly with horizon.** A 3-agent debate over 20 turns consumes on the order of 60 generations per run plus overhead; with 23 runs that is roughly 1,380 generations per condition, and per-run cost grows superlinearly in T while precision improves only as sqrt(R).
- **Variance reporting is the difference between an experiment and a demonstration.** A five-run experiment that reports its standard deviation is a modest but sound contribution; one that reports only a mean is a claim whose evidence cannot be evaluated.
- **Reporting obligations per condition.** Run count, per-run outcome summary (mean, standard deviation, minimum, maximum), shape information such as histogram or box plot with explicit multimodality notes, run-count rationale (pilot-derived sigma and target width), seed policy including what the seeds did not control, and the environmental window.
- **Reproducibility levels form a ladder with different evidentiary claims.** Repeatability, reproducibility, and replicability are three bars on one ladder; bit-reproducible runs license causal claims, seeded runs license distribution-level statements, and statistically-indistinguishable runs license only agreement to a stated tolerance.
