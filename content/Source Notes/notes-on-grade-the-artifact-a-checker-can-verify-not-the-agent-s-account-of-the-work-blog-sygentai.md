---
type: "source-note"
title: "Notes on: Grade the artifact a checker can verify, not the agent's account of the work, Blog, SygentAI"
raw: "grade-the-artifact-a-checker-can-verify-not-the-agent-s-account-of-the-work-blog-sygentai"
url: "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work"
created_at: "2026-12-05T18:02:35Z"
updated_at: "2026-12-05T18:02:35Z"
created: "2026-12-05T18:02:35Z"
date: "2026-12-05"
---
- Archived full text: [[grade-the-artifact-a-checker-can-verify-not-the-agent-s-account-of-the-work-blog-sygentai|Full archived text, with credits]]
- Link: <https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work>

## What it says

The authors argue that an agent's report that the work went fine is not evidence, and that an agent job should return an artifact a machine checker can verify. They draw on OpenAI's Lean 4 formal proof of the Navier-Stokes paper, John D. Cook's cost comparison, and the two gaps a checker leaves open: the specification gap and the provenance question.

## Claims drawn from this source

- **Require an artifact a checker can verify, not a report that the work went fine.** OpenAI posted a Lean 4 formal proof next to its Navier-Stokes paper alongside the conventional human-readable proof. A reader who does not trust the prose, or the authors, or the provenance of the result, can run the checker.
- **Machine-checked verification is dramatically cheaper than manual formalisation.** Cook cites Barendregt and Wiedijk's 2005 rule of thumb of roughly one work-week to formalise one page of undergraduate textbook, and extrapolates a research paper being twenty times denser, putting the 166-page OpenAI paper at about 132,800 person-hours. OpenAI verified their proof in Lean in 17 hours.
- **Write down the artifact and the command that checks it before the agent runs.** For each job, write down the artifact that must come back and the command that checks it: a code change returns the diff plus a test run a CI job reproduces from a clean checkout; a data job returns the output file, row counts and schema validation plus the query that produced the counts; a document returns source records addressable by ID.
- **Review then becomes comparison, not reconstruction.** John Zhang makes the point about formal proofs: review becomes diffable, because the reader has two proof states and a checked artifact to point at instead of an argument in prose that has to be re-derived every time someone new reads it.
- **A checker answers 'did I implement what I wrote down?', not 'did I write down the right thing?'.** Zhang's other observation: an agent that writes both the implementation and the assertions can produce a green run that verifies a specification nobody wanted, the ordinary consequence of letting one party define both the work and its acceptance criteria.
- **Keep the specification under human control and version it separately from the work, and make the checker something the agent cannot edit.** Two mitigations, neither complete: the tests, expected outputs, or acceptance query are written or reviewed by a person before the agent starts; and the checker runs outside the agent's writable workspace so it cannot be edited by the agent.
- **A checkable artifact settles correctness, not provenance.** An agent answer that looks right may have been derived from your data or recalled from training. The checker runs against your data either way, so it makes correctness less urgent, but origin matters for licence obligations, confidentiality, and credit.
- **Formal-methods checkers apply outside mathematics, but only to the property they check.** Cook notes checking a set of security policies for consistency and purpose under stated assumptions, checking that a smart contract imposes a maximum liability, and verifying mission-critical algorithms. Ross observes adversarial bug finding with tools like TLA+ has been in use at Google and AWS for over a decade and is not the same as full verification.

## Entities mentioned

- [[Entities/Concept/provenance|provenance]] (Concept)
- [[Entities/Concept/specification-gap|specification gap]] (Concept)
- [[Entities/Tool/lean-4|Lean 4]] (Tool)
- [[Entities/Tool/tla+|TLA+]] (Tool)
- [[Entities/Metric/correctness|correctness]] (Metric)
- [[Entities/Paper/navier-stokes-paper|Navier-Stokes paper]] (Paper)
- [[Entities/Organization/aws|AWS]] (Organization)
- [[Entities/Organization/google|Google]] (Organization)
- [[Entities/Organization/openai|OpenAI]] (Organization)
- [[Entities/Person/cook|Cook]] (Person)
- [[Entities/Person/john-zhang|John Zhang]] (Person)
