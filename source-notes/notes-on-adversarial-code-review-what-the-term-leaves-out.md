---
type: "source-note"
title: "Notes on: Adversarial code review: what the term leaves out"
raw: "adversarial-code-review-what-the-term-leaves-out"
url: "https://counterproof.io/adversarial-code-review/"
created_at: "2026-12-09T17:05:42Z"
updated_at: "2026-12-09T17:05:42Z"
---

# Notes on: Adversarial code review: what the term leaves out

- Source: [[adversarial-code-review-what-the-term-leaves-out]]
- Link: <https://counterproof.io/adversarial-code-review/>

## What it says

The authors separate four practices that go by the name adversarial code review: the critic prompt, the two-reviewer orchestrator, the platform ensemble, and attacker-minded human reviewers. The authors argue that the word bundles three properties, the attacker's task framing, error independence between reviewers, and organizational independence of whoever signs, and that a review can have one without the others. Different vendors are not automatically independent: in a study across more than 350 models, two models that both get something wrong agree on the same wrong answer far more often than chance, and the correlation channel people miss is the brief (prompt, tools, evidence bundle, role framing). The authors argue decidable claims should route to execution before any opinion is commissioned, blind outputs should be captured before adjudication exists, findings never close by vote, and adjudication should end in a named signature over a record.

## Claims drawn from this source

- **Adversarial framing alone proves nothing.** Reading source with the attacker's question in mind changes where a reviewer looks, but it does not, by itself, show that a suspected defect is real, that two reviewers have not made the same mistake, or who is accountable for the conclusion.
- **Three properties get bundled into the word adversarial.** The task framing (the attacker's question), the error independence between reviewers, and the organizational independence of whoever signs; a review can have one property without establishing the others, and a second model chosen by you, pointed at what you show it, judged by you, is not an adversary.
- **Different vendors are not automatically independent.** In a study across more than 350 models, when two models both get something wrong they agree on the same wrong answer far more often than chance, a mean of 60% on one leaderboard and 42% on the other; the brief, the prompt, tools, evidence bundle and role framing, correlates reviewers across vendors.
- **Decidable claims should route to execution first.** Where a claim has an oracle, whether this path executes or the specification permits this value, a test that ran outranks a model that reasoned, and a person who reasoned too; a reviewer agent asked whether a regex matches a path produces a fluent opinion instead.
- **Blind outputs are captured before adjudication exists.** What each reviewer said, verbatim, with its run details (model, the software that ran it, date, files opened), is written down before anyone compares the outputs.
- **A tally never establishes anything.** Findings do not close by vote; where reviewers disagree about what the code does, the source decides, and a rejection that rests on uncertain goes to a retained queue with an owner, an expiry and a re-open criterion.
- **A named person signs the record.** Every confirmed finding is graded by the evidence it reached, every surface examined without a finding is written down with the method that examined it, and a named person independent of the code's author signs the record and can withdraw a finding in writing.
- **Evidence rungs grade findings.** Confirmation runs up the rungs of source trace, compile-proof, test and live reproduction, and for any probabilistic claim a rate with an interval and the per-trial logs kept; a candidate that reached no rung and was not refuted is plausible-only, a disposition of its own.
