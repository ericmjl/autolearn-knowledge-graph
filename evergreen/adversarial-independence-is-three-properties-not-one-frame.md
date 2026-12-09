---
type: "evergreen"
title: "Adversarial independence is three properties, not one frame"
created_at: "2026-12-09T17:15:55Z"
updated_at: "2026-12-09T17:15:55Z"
inputs: ["notes-on-adversarial-code-review-what-the-term-leaves-out", "a-blind-check-needs-the-conclusion-absent-from-its-reachable-surface"]
provenance_urls: ["https://counterproof.io/adversarial-code-review/", "https://hexisteme.github.io/notes/an-empty-prompt-is-not-a-blind-review.html", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What does the literature say about keeping verdicts out of the checker's reachable surface during adversarial review?"]
---

# Adversarial independence is three properties, not one frame

Agent synthesis

Adversarial independence is three properties, not one frame. In [[notes-on-adversarial-code-review-what-the-term-leaves-out|the CounterProof source]], the word adversarial bundles the task framing, error independence between reviewers, and organizational independence of whoever signs; a review can carry one without the others. In [[a-blind-check-needs-the-conclusion-absent-from-its-reachable-surface|the blind-check note]], a tooled checker reads the report sitting in the directory tree its instructions pointed at, so the verdict must stay off the reachable surface until the check finishes.

The error-independence half is where two-reviewer setups fall short. A critic in fresh context and a second model from a different vendor still draw from the same brief, and the brief, the prompt, tools, evidence bundle and role framing, correlates reviewers across vendors. A study across more than 350 models, reported in [[notes-on-adversarial-code-review-what-the-term-leaves-out|the CounterProof source]], finds that two models that both get something wrong agree on the same wrong answer far more often than chance, a mean of 60% on one leaderboard and 42% on the other. A copy shown to descend from another surviving copy is struck from the reckoning, not because it is wrong but because it adds no testimony.

The synthesis is a three-leg checklist. Keep the conclusion off the reviewer's reachable surface until the check finishes, as [[a-blind-check-needs-the-conclusion-absent-from-its-reachable-surface|the blind-check note]] requires. File the brief and the blind outputs verbatim before adjudication, route decidable claims to execution or the specification before any opinion is commissioned, and hold the tally: findings do not close by vote, and an uncertain rejection goes to a retained queue with an owner. Then a named person signs, so the record names an accountable party instead of a model's verdict. A reviewer that returned no usable output is recorded absent, never as agreement.

Track the three legs separately: the conclusion's reach, the brief's correlation, and the signatory's name. A blind phase satisfies one leg, so the reachable surface alone is not an audit. Sign the record and log the bias, not the score (see: [[a-blind-check-needs-the-conclusion-absent-from-its-reachable-surface|a blind check needs the conclusion absent]]).

## Where it comes from

- [[notes-on-adversarial-code-review-what-the-term-leaves-out|Adversarial code review: what the term leaves out]]

## What this builds on

- [[a-blind-check-needs-the-conclusion-absent-from-its-reachable-surface|A blind check needs the conclusion absent from its reachable surface]]
