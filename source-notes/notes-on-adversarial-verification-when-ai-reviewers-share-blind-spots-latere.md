---
type: "source-note"
title: "Notes on: Adversarial verification when AI reviewers share blind spots · Latere"
raw: "adversarial-verification-when-ai-reviewers-share-blind-spots-latere"
url: "https://latere.ai/blog/adversarial-verification"
created_at: "2026-12-12T15:04:30Z"
updated_at: "2026-12-12T15:04:30Z"
---

# Notes on: Adversarial verification when AI reviewers share blind spots · Latere

- Source: [[adversarial-verification-when-ai-reviewers-share-blind-spots-latere]]
- Link: <https://latere.ai/blog/adversarial-verification>

## What it says

Latere's Changkun Ou argues that agreement among language-model reviewers is weak evidence of correctness, because the parties making it share architecture, providers, and data, so their errors correlate. Knight and Leveson had already found, with 27 independently written versions of one program, that separate implementations failed on the same inputs far more than independence predicts; Kim et al. find that more than 350 models, even on different architectures and providers, give the same wrong answer 60% of the time on one leaderboard dataset when both are wrong. Byzantine fault tolerance does not transfer either, since it guarantees consistency, not correctness, and its independence assumption collapses under correlated failure. His fix is a protocol of structured disagreement: a proposer defends the work, critics attack it with structured, evidence-bearing objections spread across attack surfaces, and unresolved objections go to a person, rather than being averaged into one score.

## Claims drawn from this source

- **Model agreement is weak evidence of correctness.** Kim et al. evaluated more than 350 models on two public leaderboards and a resume-screening task; when two models both answer a question wrong, they give the same wrong answer 60% of the time on one leaderboard dataset. Shared architecture and shared provider raise the correlation, and larger, more accurate models have highly correlated errors even across different architectures and providers.
- **Majority voting degrades as reviewers are added when catch rates fall below half.** For a subtle flaw with catch probability p = 0.3, majority vote leaves the flaw surviving with probability 0.70, 0.78, and 0.84 for 1, 3, and 5 reviewers, while the one-objection-with-evidence rule leaves survival at 0.70, 0.34, and 0.17. Averaging disagreement into one score also converts a visible liveness failure into an output that looks like agreement.
- **Correlated reviewers hit a floor set by the shared failure mode.** With probability rho the reviewers fall into a shared failure mode and respond as one; the one-objection rule then leaves survival at rho(1-p) as the reviewer count grows. That floor moves only when rho moves, so the fix is diversity: other model families, other instructions, and different questions asked of the work.
- **Spreading a critic budget across failure surfaces beats stacking it on one surface.** For four attack surfaces and a catch probability p = 0.7, three critics stacked on one surface leave a flaw surviving with probability 0.76; the same three critics one per surface give 0.48; four critics one per surface give 0.30. A critic only catches flaws in what it examines, so coverage, not head count, drives the result.
- **One objection can survive false rejection, so evidence and proposer rounds are required.** If each critic raises a false objection with probability f, at least one false objection appears with probability 1 - (1-f)^k, which grows with k. The protocol requires a fenced reproduction for every objection and gives the proposer rounds to answer, so false or style-preference objections are discarded without reintroducing voting.
- **The verdict goes to a person as unresolved objections with anchors and evidence.** The engine keeps an append-only ledger of objections, each with fixed fields: id, anchor, claim, expected violation, and a fenced reproduction. An objection resolves only by concession or withdrawal, and unresolved objections ranked by a contention score (rounds survived plus a re-attack flag) go to a person, not to a pooled average. The verdict gates acceptance: exit 0 means nothing unresolved, exit 2 means something did.
