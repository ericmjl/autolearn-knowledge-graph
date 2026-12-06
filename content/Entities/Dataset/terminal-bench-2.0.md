---
title: "Terminal-Bench 2.0"
---

Terminal-Bench 2.0 is a terminal-based agent benchmark used to measure agent success and held-out pass rates.

**Type:** Dataset  
**Also called:** Terminal Bench 2.0, Terminal-Bench 2.1, Terminal-Bench-2  
**Mentioned in:** 10 notes

## Notes that mention it

- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "lifts Terminal-Bench 2.0 success from 81.8% to 90.2%"
- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "improves held-out pass rates on Terminal-Bench-2"
- [[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]] — "Terminal-Bench 2.1 rises from 55.1% to 67.8%"
- [[Source Notes/notes-on-locating-hidden-failures-makes-long-horizon-agents-more-reliable|Notes on: Locating Hidden Failures Makes Long-Horizon Agents More Reliable]] — "raising Terminal-Bench 2.0 success from 81.8% to 90.2%"
- [[Source Notes/notes-on-rethinking-the-evaluation-of-harness-evolution-for-agents|Notes on: Rethinking the Evaluation of Harness Evolution for Agents]] — "On Terminal-Bench 2.1, Harness Evolution averaged 67.4 pass@1 vs Parallel Sampling 72.3 without unit test cases"
- [[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]] — "RRSI gains 6.0 points on Terminal-Bench 2.1, 4.9 on EngDesign and 1.1 on Harvey LAB"
- [[Source Notes/notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|Notes on: Tuning the harness, not the model: a Nemotron 3 Ultra playbook]] — "On Terminal-Bench 2.0 the team took gpt-5.2-codex from 52.8 to 66.5 without touching the model"
- [[Source Notes/notes-on-uncovering-errors-in-ai-s-most-popular-benchmarks|Notes on: Uncovering errors in AI’s most popular benchmarks]] — "A Terminal Bench 2.0 task asks for three report fields but the instructions name and show only two."
- [[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]] — "6.0 points on Terminal-Bench 2.1"

## Relations

- used to evaluate [[Entities/Tool/4b-verifier|4B verifier]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2%" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- used to evaluate [[Entities/Tool/gemini-3.1-flash-lite|gemini-3.1-flash-lite]] — "improved the smaller Gemini 3.1 Flash Lite from 11.2 to 14.6 on Terminal-Bench 2.1" ([[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]])
- used to evaluate [[Entities/Tool/gpt-5.2-codex|gpt-5.2-codex]] — "On Terminal-Bench 2.0 the team took gpt-5.2-codex from 52.8 to 66.5 without touching the model" ([[Source Notes/notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|Notes on: Tuning the harness, not the model: a Nemotron 3 Ultra playbook]])
- used to evaluate [[Entities/Concept/harness-evolution|harness evolution]] — "On Terminal-Bench 2.1, automatic harness evolution loses to simple test-time scaling under a matched budget" ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- used to evaluate [[Entities/Concept/harness-evolution|harness evolution]] — "On Terminal-Bench 2.1, Harness Evolution averaged 67.4 pass@1 vs Parallel Sampling 72.3 without unit test cases" ([[Source Notes/notes-on-rethinking-the-evaluation-of-harness-evolution-for-agents|Notes on: Rethinking the Evaluation of Harness Evolution for Agents]])
- used to evaluate [[Entities/Method/rrsi|RRSI]] — "RRSI gains 6.0 points on Terminal-Bench 2.1" ([[Source Notes/notes-on-rrsi-regularized-recursive-self-improvement-of-agent-harnesses|Notes on: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses]])
- used to evaluate [[Entities/Method/rrsi|RRSI]] — "RRSI's measurements show what that discipline buys: 6.0 points on Terminal-Bench 2.1" ([[Evergreen Notes/regularized-selection-keeps-evolved-harnesses-from-memorizing-their-benchmarks|Regularized selection keeps evolved harnesses from memorizing their benchmarks]])
- used to evaluate [[Entities/Tool/scout|Scout]] — "Scout, a 4B-parameter model trained on label-faithful trajectories with supervised fine-tuning then GRPO, locates failure far better than the frontier judges, transfers to unseen scientific discovery runs, and at test time selects the best of an agent's candidate trajectories, raising Terminal-Bench 2.0 success from 81.8% to 90.2%" ([[Source Notes/notes-on-locating-hidden-failures-makes-long-horizon-agents-more-reliable|Notes on: Locating Hidden Failures Makes Long-Horizon Agents More Reliable]])
- used to evaluate [[Entities/Method/self-harness|Self-Harness]] — "Self-Harness learns model-specific harness instructions that target different weaknesses of different base models and improves held-out pass rates on Terminal-Bench-2" ([[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]])
- used to evaluate [[Entities/Method/tthe|TTHE]] — "TTHE improves fixed ReAct-style baselines; on BIRD it reaches 48.7% mean execution accuracy versus 12.7% for the fixed baseline and 16.0% for a 10-run consistency-voting control. Terminal-Bench 2.1 rises from 55.1% to 67.8%" ([[Source Notes/notes-on-1-introduction|Notes on: 1 Introduction]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
