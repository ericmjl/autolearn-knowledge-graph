---
type: "source-note"
title: "Notes on: Root-Cause Attribution Is a Search Problem: Continual Search for Long-Horizon Agent Failures"
raw: "root-cause-attribution-is-a-search-problem-continual-search-for-long-horizon-agent"
url: "https://arxiv.org/html/2609.13463"
created_at: "2026-12-30T08:01:46Z"
updated_at: "2026-12-30T08:01:46Z"
---

# Notes on: Root-Cause Attribution Is a Search Problem: Continual Search for Long-Horizon Agent Failures

- Source: [[root-cause-attribution-is-a-search-problem-continual-search-for-long-horizon-agent]]
- Link: <https://arxiv.org/html/2609.13463>

## What it says

Harsh Raj, Vipul Gupta, David Lee and Darvin Yi show that root-cause attribution for long-horizon agent failures is a search problem: relevant evidence is sparse, distributed across distant actions, and disconnected from the visible failure, so one-shot LLM judges settle on a plausible diagnosis early. Their Continual Search framework nudges a judge, over successive turns, to keep searching for unresolved or previously unexamined evidence. On MegaRCA-Mix (50 human-annotated failures, median 286K tokens), Continual Search lifts Opus-4.8 F1 from 0.471 to 0.608, compared with 0.479 under Passive Continuation. On TRAIL it raises Opus-4.8 Weighted F1 from 0.482 to 0.543 over four turns, versus 0.488 under Passive Continuation, and it beats self-consistency and heterogeneous judge panels. Benefits invert on short logs (AgentRx, Who&When, median 7.2K and 2.4K tokens): additional turns push the judge toward wrong labels, with GPT-5.5 degrading from 0.310 to 0.241 on AgentRx and from 0.516 to 0.437 on Who&When. Lower-tier models equipped with Continual Search can match or exceed higher tiers at comparable cost (Sonnet-5 reaches 0.505 Weighted F1, close to Fable-5's 0.498, at about 64% of the cost). The authors introduce MegaRCA-Mix, a 50-trial benchmark of execution-heavy sandbox failures with human-annotated first consequential errors.

## Claims drawn from this source

- **Root-cause attribution is a search problem.** Automated RCA methods using one-shot LLM judgments settle on a plausible diagnosis early, leaving critical evidence in longer traces unexamined; the fault can lie far upstream, disconnected from the visible failure.
- **Continual Search beats Passive Continuation on long logs.** On MegaRCA-Mix, Continual Search raises Opus-4.8 F1 from 0.471 to 0.608 versus 0.479 under Passive Continuation; on TRAIL it raises Weighted F1 from 0.482 to 0.543 versus 0.488.
- **Benefits invert on short execution logs.** AgentRx and Who&When are median 7.2K and 2.4K tokens; Continual Search degrades GPT-5.5 from 0.310 to 0.241 on AgentRx and from 0.516 to 0.437 on Who&When.
- **Evidence acquisition drives the gains.** Deduplicated observation tokens read grow from 20K to 24K under Continual Search versus only 21K under Passive Continuation over four turns, and evidence coverage expands from 70.5% at turn 1 to 95.2% by turn 3 and 98.5% by turn 4.
- **Lower-tier models with Continual Search match frontier models.** Sonnet-5 reaches a turn 4 Weighted F1 of 0.505, comparable to Fable-5's 0.498, at about 64% of its cost.
- **Continual Search beats independent resampling.** Self-consistency aggregates four independent attributions and regresses from 0.482 to 0.430 (Opus-4.8), while Continual Search lifts it to 0.543; heterogeneous judge panels reach 0.431.
- **Continual Search works as a benchmark diagnostic.** A taxonomy classifier fed only single-turn attribution scores 0.10 F1, but one continuation turn lifts it to 0.67, driven by recall surging from 0.05 to 0.50 at precision 1.00.
- **Gains shrink at the largest execution sizes.** Continual Search stays above the initial attribution in every tercile except the largest on MegaRCA-Mix and TELBench, where the two coincide; in the highest tercile the median log size reaches 3.40 MB on MegaRCA-Mix and 2.60 MB on TRAIL.
