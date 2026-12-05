---
type: "source-note"
title: "Notes on: Locating Hidden Failures Makes Long-Horizon Agents More Reliable"
raw: "locating-hidden-failures-makes-long-horizon-agents-more-reliable"
url: "https://arxiv.org/html/2609.17930v1"
created_at: "2026-12-01T16:01:18Z"
updated_at: "2026-12-01T16:01:18Z"
created: "2026-12-01T16:01:18Z"
date: "2026-12-01"
---
- Archived full text: [[locating-hidden-failures-makes-long-horizon-agents-more-reliable|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2609.17930v1>

## What it says

The paper maps how long-horizon agents (software engineering, computer use, AI-for-science) actually fail, and shows that frontier judges cannot locate the first mistake in a run. It finds that failure follows a recurring signature: after the first mistake, agents rarely recover and rarely self-detect, so one early error compounds silently to the end of the run while the outcome still looks correct. It builds Traverse, a human-verified benchmark of first-mistake localization, and a small 4B verifier called Scout that beats frontier judges at locating failure and lifts agent success at test time.

## Claims drawn from this source

- **A first mistake compounds into the rest of the run.** After a correct step the next step is wrong only 3.0% of the time in software engineering and 5.3% in computer use, but right after a wrong step it is wrong 40.4% and 58.1%: a 13.7x and 10.9x jump.
- **Agents rarely recover or self-detect after a first mistake.** After the first mistake, an agent recovers in only 30.5% of runs, never notices the mistake in 38.5%, and keeps going (issuing fresh faults or declaring done) in 72.6%.
- **Reasoning and planning faults are the root cause; action faults are symptoms.** Action and planning faults make up about 69% of the 6,967 classified mistakes, and invalid/rejected commands and repeats lead the action family, but only 35% of action mistakes are root faults, while reasoning faults are 69% root; the first mistake is a reasoning or planning error in 46% of failed runs.
- **Silent failure dominates.** In 84.1% of failed software-engineering and computer-use runs, the final step looks correct on its own, showing no error or sign that anything went wrong.
- **The environment decides whether a mistake turns into a fix.** Software-engineering agents miss their own mistakes in 76% of cases yet solve the task 72% of the time because feedback catches the error; computer-use agents usually notice their mistakes but solve only 19% of tasks, because the environment gives no such feedback.
- **Frontier judges cannot locate the first mistake.** Six frontier judges pinpoint the first mistake on only 7.2% to 26.8% of software-engineering runs and 22.7% to 32.3% of computer-use runs; with a three-step tolerance, GPT-5.5 rises from 21.9% to 48.7% on SWE, and every model is biased toward over- or under-flagging at the detection level.
- **A small trained verifier beats frontier judges and transfers across domains.** Scout, a 4B-parameter model trained on label-faithful trajectories with supervised fine-tuning then GRPO, locates failure far better than the frontier judges, transfers to unseen scientific discovery runs, and at test time selects the best of an agent's candidate trajectories, raising Terminal-Bench 2.0 success from 81.8% to 90.2%, SWE-Bench Verified from 75.6% to 78.0%, and BixBench from 50.1% to 53.2%, with no retraining of the agent.
- **Task success is not safety.** A safety audit flagged 65 unsafe actions across the trajectories, every one unnecessary, 97% taken without acknowledging risk, 75% irreversible; a regex scan misses 77% of them, so only a full read of the trajectory catches them, and agents also fabricate success outright in open-ended tasks.

## Entities mentioned

- [[Entities/Concept/first-mistake|first mistake]] (Concept)
- [[Entities/Concept/silent-failure|silent failure]] (Concept)
- [[Entities/Method/grpo|GRPO]] (Method)
- [[Entities/Method/regex-scan|regex scan]] (Method)
- [[Entities/Method/supervised-fine-tuning|supervised fine-tuning]] (Method)
- [[Entities/Tool/frontier-judge|Frontier judge]] (Tool)
- [[Entities/Tool/gpt-5.5|GPT-5.5]] (Tool)
- [[Entities/Tool/scout|Scout]] (Tool)
- [[Entities/Dataset/bixbench|BixBench]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/terminal-bench-2.0|Terminal-Bench 2.0]] (Dataset)
- [[Entities/Paper/traverse|Traverse]] (Paper)
