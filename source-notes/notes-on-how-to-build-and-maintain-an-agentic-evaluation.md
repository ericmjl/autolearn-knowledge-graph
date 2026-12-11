---
type: "source-note"
title: "Notes on: How to build and maintain an agentic evaluation"
raw: "how-to-build-and-maintain-an-agentic-evaluation"
url: "https://huggingface.co/blog/agentic-evals"
created_at: "2026-12-11T12:02:45Z"
updated_at: "2026-12-11T12:02:45Z"
---

# Notes on: How to build and maintain an agentic evaluation

- Source: [[how-to-build-and-maintain-an-agentic-evaluation]]
- Link: <https://huggingface.co/blog/agentic-evals>

## What it says

The Hugging Face team walks through building and maintaining one agentic evaluation, an agent fitting Raman spectra for a physics lab. The guide covers the three eras of evaluation (question-answer, agentic, teams/swarms), eight steps from claim to reported score (define the claim, find a task, run it unchanged, adapt it, check the evaluation, read traces, report the score, compare models), bitter lessons from broken benchmarks (flaws in task setup or reward design can shift measured performance by up to 100% in relative terms, Terminal-Bench 2.1 fixed 28 of 89 tasks, OpenAI found material issues in 59.4% of 138 SWE-bench Verified problems and estimated about 30% of SWE-Bench Pro tasks were broken), the difference between contamination and saturation, and strategic open sourcing to keep an evaluation alive past its leaderboard.

## Claims drawn from this source

- **Benchmarks have a lifecycle.** An evaluation is built, adopted, optimized against, and in time stops separating the systems it was made to compare. Saturation is not a failure in itself, since it can mean the capability has arrived.
- **Saturation rises with age, so refresh is part of the design.** A study of 60 language model benchmarks rated 29 as highly saturated, with rates rising with age. The authors note that benchmark validation needs to continue after release, and recommend that a release be checked against knowing how and when tasks will be refreshed to limit contamination and overfitting.
- **Contamination and saturation are different failures.** Contamination means test questions or solutions enter training data; saturation means the benchmark stops separating models. Hiding the test set does not prevent saturation: expert curation and a larger test set correspond to lower saturation.
- **Broken benchmarks are common and move scores a lot.** A review of agentic benchmarks found that flaws in task setup or reward design can shift measured performance by up to 100% in relative terms. Terminal-Bench 2.1 fixed 28 of its 89 tasks after user reports, and OpenAI estimated that about 30% of SWE-Bench Pro tasks were broken.
- **Harness choice can shift scores by nearly 30 points.** In an audit of Terminal-Bench, researchers kept the model fixed and changed the agent harness, and accuracy varied by up to 29.9 percentage points.
- **Traces, not scores, separate failure modes.** On the original raman-fitting task, gpt-oss-120b passed 0 of 3 rollouts, declaring completion before observing output in two; the score alone could not distinguish a wrong fit from an early stop, while the traces could.
- **Softened checks deceive the verifier.** A shortcut that guessed peak heights and widths and divided the D height by the G height returned the expected defect ratio on all eight adapted tasks without fitting the spectra, so the verifier needed checks on the fit itself.
- **Open components give a benchmark an afterlife.** When tasks, environments, verifiers and traces stay open, each keeps working after the leaderboard stops: a solved task becomes a regression check for a new harness, its environment and verifier can seed a harder successor, and open benchmarks get repaired and reissued (MMLU became MMLU-Redux, Terminal-Bench 2.0 became 2.1 through community contributions).
