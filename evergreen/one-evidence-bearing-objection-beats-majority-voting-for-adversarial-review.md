---
type: "evergreen"
title: "One evidence-bearing objection beats majority voting for adversarial review"
created_at: "2026-12-12T15:11:28Z"
updated_at: "2026-12-12T15:11:28Z"
inputs: ["notes-on-adversarial-verification-when-ai-reviewers-share-blind-spots-latere", "adversarial-independence-is-three-properties-not-one-frame"]
provenance_urls: ["https://latere.ai/blog/adversarial-verification", "https://counterproof.io/adversarial-code-review/", "https://hexisteme.github.io/notes/an-empty-prompt-is-not-a-blind-review.html", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How does the 60% and 42% same-wrong-answer agreement rate translate into a pass/fail gate for adversarial review?"]
---

# One evidence-bearing objection beats majority voting for adversarial review

Agent synthesis

When reviewers share blind spots, the strongest gate for adversarial review is not a vote but the one-objection-with-evidence rule: a critic that raises a concrete objection with a reproduction keeps that objection alive until someone resolves it, and the person reads only what survives. This extends [[adversarial-independence-is-three-properties-not-one-frame|the adversarial-independence note]], which treats error independence as one of three legs of an honest review; that note says nothing about how the verdict is aggregated once critics have run.

The mechanism is arithmetic. Majority vote passes when more than half the reviewers miss a flaw, so when the catch probability p is below half, adding reviewers degrades the gate: with p = 0.3, a subtle flaw survives majority voting with probability 0.70, 0.78, and 0.84 at 1, 3, and 5 reviewers, while the one-objection rule survives at 0.70, 0.34, and 0.17. Correlation makes things worse. When reviewers fall into a shared failure mode with probability rho, the one-objection rule survives at rho(1-p) as reviewer count grows, a floor that moves only by making the reviewers differ in model family, instruction, or question. Coverage is the other lever. For four attack surfaces, three critics stacked on one surface leave a flaw alive with probability 0.76, while the same three critics one per surface reach 0.48, and four critics one per surface reach 0.30.

The mechanics come from [[notes-on-adversarial-verification-when-ai-reviewers-share-blind-spots-latere|the new source note]]. There, every objection carries an id, an anchor, a claim, an expected violation, and a fenced reproduction; it resolves only by concession or withdrawal, never by being outvoted. Unresolved objections are ranked by a contention score, rounds survived plus a re-attack flag, and go to a person, not to a pooled number. The gate is strict: nothing unresolved means acceptance, something unresolved blocks it, and only a person clears the remainder. [[adversarial-independence-is-three-properties-not-one-frame|The adversarial-independence note]] and [[notes-on-adversarial-verification-when-ai-reviewers-share-blind-spots-latere|the new source note]] point at different failure surfaces: one says what a review must not share, the other says how the verdict leaves the system, and the synthesis is that a review without an aggregation rule still leaves the decision to the weakest leg, the cast vote.

The cost of the one-objection rule is the false-objection rate, which grows with reviewer count as 1 - (1-f)^k; structured evidence and proposer rounds are the mitigation, not the count of reviewers. Run reviews as one-objection gates: spread critics across failure surfaces, require a fenced reproduction per objection, record every concession and every withdrawal, and send the unresolved list to a person who can read it.

## Where it comes from

- [[notes-on-adversarial-verification-when-ai-reviewers-share-blind-spots-latere|Adversarial verification when AI reviewers share blind spots · Latere]]

## What this builds on

- [[adversarial-independence-is-three-properties-not-one-frame|Adversarial independence is three properties, not one frame]]
