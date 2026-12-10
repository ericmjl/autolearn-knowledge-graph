---
type: "source-note"
title: "Notes on: FeatureLoop: Benchmarking Coding Agents under Evolving Requirements"
raw: "featureloop-benchmarking-coding-agents-under-evolving-requirements"
url: "https://hub.valency.io/works/W_7cbpscc6_v1"
created_at: "2026-12-10T06:16:46Z"
updated_at: "2026-12-10T06:16:46Z"
---

# Notes on: FeatureLoop: Benchmarking Coding Agents under Evolving Requirements

- Source: [[featureloop-benchmarking-coding-agents-under-evolving-requirements]]
- Link: <https://hub.valency.io/works/W_7cbpscc6_v1>

## What it says

The authors of the FeatureLoop benchmark evaluate how coding agents handle evolving requirements in a persistent workspace. Their benchmark pairs 61 human-reviewed tasks drawn from 34 repositories, spanning 5 languages and 7 software forms, with three evaluation protocols: a full upfront specification, progressive requirement revelation, and progressive revelation with corrective feedback on failure. Cumulative executable checks at every stage track new behavior, repairs, and preservation of earlier requirements, and each task combines executable evidence with a human acceptance review and independent Test/Reference authoring. Across 12 frontier models, the strongest completes 72.1% of tasks with both feedback types, yet only 15.4% of observed failed states recover within two corrective revisions, and 20.9% of successful individual repairs leave another stated requirement unmet, so a final success rate alone understates the correction an agent needs and how fragile the result is.

## Claims drawn from this source

- **Final success rate does not describe how much correction an agent needs.** The authors report that four models tie on final completion — 43 deliveries — while their path scores, feedback-discounted completion and corrective message counts (fewer than two to about four per task) separate.
- **Only 15.4% of observed failed states recover within two corrective revisions.** 113 of 733 recovery opportunities pass within two revisions; the completion feedback does not rarely restore a broken state.
- **Local success does not guarantee cumulative progress.** 20.9% of successful individual repairs leave at least one other stated requirement unmet; 11.4% of previously passing requirements fail at a later check.
- **Verification often checks a helper, not the user's path.** 75.3% of final failures omit a relevant user-path check or validate a helper, stub, or proxy instead; behavior/API mismatches, build or runtime failures, and user-path failures together account for 196 of 263 failures overall.
- **Shared-state inconsistency characterizes the hardest tasks.** 32.4% of final failures on tasks no model solves involve inconsistent state across components, versus 2.6% on tasks some models solve.
- **Correction adds tokens, not just passes.** Enabling corrective feedback raises average reported agent tokens per run by 47.2%; similar final completion rates can hide very different per-delivery cost, with one model using about 7.1x the tokens of another.
- **Tests and reference implementations are authored independently.** The benchmark builds Test packages and Reference checkpoints in separate workspaces with separate model families, so the suite and the reference behavior do not come from the same evidence.
