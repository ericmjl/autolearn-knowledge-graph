---
type: "evergreen"
title: "Verify the artifact with a checker the agent cannot edit"
created_at: "2026-12-05T18:05:00Z"
updated_at: "2026-12-05T18:05:00Z"
inputs: ["notes-on-grade-the-artifact-a-checker-can-verify-not-the-agent-s-account-of-the-work-blog-sygentai", "green-exit-codes-certify-nothing-so-verify-the-artifact"]
provenance_urls: ["https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What artifact-side checks catch a run that reported success having done nothing?"]
created: "2026-12-05T18:05:00Z"
date: "2026-12-05"
---
Agent synthesis

An agent's done report is a self-assessment, so the check that certifies the work must read a machine-checkable artifact the agent cannot edit. The mechanism is a per-job rule set before the agent starts: the artifact that must come back, plus the command that checks it. A code change returns the diff and a test run that CI reproduces from a clean checkout; a data job returns the output file, row counts and schema validation along with the query that produced the counts; a document returns source records addressable by ID, so a reviewer spot-checks three rows instead of reading a summary. The reviewer's job becomes comparison, not reconstruction, and a checked artifact with two proof states is diffable in a way prose never is.

OpenAI shipped this shape with the Navier-Stokes paper: a Lean 4 formal proof runs alongside the conventional human-readable proof, and a reader who does not trust the prose can run the checker. Cook cites Barendregt and Wiedijk's 2005 rule of thumb of one work-week per page of undergraduate textbook and extrapolates the 166-page paper to about 132,800 person-hours by hand, against 17 hours for the machine-checked proof. Software is the same idea at smaller scale: tests, type checkers and linters already run in seconds, and what was missing is the discipline of refusing to accept work that arrives without one.

A checker answers did I implement what I wrote down, not did I write down the right thing. When one party defines both the work and the assertions, a green run can verify a specification nobody wanted. Two mitigations help, neither complete: keep the specification under human control, versioned separately from the work, and make the checker something the agent cannot edit, running outside the agent's writable workspace. In the green-exit-codes note, the same frame appears from the other side: outcome-side checks on artifacts the agent did not author are the only checks that make success claims trustworthy, and a judge reading the transcript grades a story, not the work. One limit remains: a checkable artifact settles correctness, not provenance. An answer that looks right may have been derived from your data or recalled from training, and origin still matters for licence obligations, confidentiality and credit.

Write the artifact-and-command rule before the agent starts. Put the acceptance criteria under human control. Run the checker outside the agent's writable workspace. (see: green exit codes certify nothing, so verify the artifact)

## Where it comes from

- [[notes-on-grade-the-artifact-a-checker-can-verify-not-the-agent-s-account-of-the-work-blog-sygentai|Grade the artifact a checker can verify, not the agent's account of the work, Blog, SygentAI]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]

## Entities mentioned

- [[Entities/Concept/checker|checker]] (Concept)
- [[Entities/Concept/done-report|done report]] (Concept)
- [[Entities/Concept/machine-checkable-artifact|machine-checkable artifact]] (Concept)
- [[Entities/Concept/provenance|provenance]] (Concept)
- [[Entities/Method/outcome-side-checks|outcome-side checks]] (Method)
- [[Entities/Tool/lean-4|Lean 4]] (Tool)
- [[Entities/Metric/correctness|correctness]] (Metric)
- [[Entities/Metric/person-hours|person-hours]] (Metric)
- [[Entities/Paper/166-page-paper|166-page paper]] (Paper)
- [[Entities/Paper/navier-stokes-paper|Navier-Stokes paper]] (Paper)
- [[Entities/Organization/openai|OpenAI]] (Organization)
- [[Entities/Person/cook|Cook]] (Person)
