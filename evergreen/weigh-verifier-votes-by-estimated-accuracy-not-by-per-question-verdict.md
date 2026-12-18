---
type: "evergreen"
title: "Weigh verifier votes by estimated accuracy, not by per-question verdict"
created_at: "2026-12-18T03:13:37Z"
updated_at: "2026-12-18T03:13:37Z"
inputs: ["notes-on-shrinking-the-generation-verification-gap-with-weak-verifiers", "per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved"]
provenance_urls: ["https://arxiv.org/html/2506.18203v1", "https://ape.socialcatalystlab.org/verify", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["If per-question verifier verdicts are noisy, what is the right unit of aggregation for a trustworthy gate?"]
---

# Weigh verifier votes by estimated accuracy, not by per-question verdict

Agent synthesis

Per-question verifier verdicts are too noisy to gate on alone; a weighted ensemble of weak verifiers, weighted by estimated accuracy, is the unit that holds up.

The [[notes-on-shrinking-the-generation-verification-gap-with-weak-verifiers|Weaver source]] shows why the naive pooled average fails: verifier success rates span up to 37.5 points, so an unweighted mean lets low-quality verifiers dominate, and a learned weighted ensemble still gives up 20.1% of its advantage when it drops from 50,000 labeled pairs to 1%. The fix is weak supervision: binarize each verifier's output, drop the uninformative verifiers, estimate each accuracy parameter from the distribution of scores, fit the model per difficulty bucket, then vote with the learned weights. That recipe beats unweighted averaging by 17.1%, beats majority voting by 13.5%, and at 70B scale reaches 87.7% average accuracy, within 0.5% of o3-mini.

The [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|per-question verification note]] shows the grading unit itself is noisy: adding a second error to one paper drops per-defect recall by a median 4 points across 17 of 18 configurations, and mid-ranked configurations flip up to 28% of per-error outcomes between identical runs. A gate that reads per-question verdicts certifies noise. A gate that reads the weighted ensemble aggregates over the pool instead, so a single uninformative verdict cannot dominate the vote, and the few configurations that look good in aggregate do not hide the flips underneath.

The practical deployment route is the distilled cross-encoder: the [[notes-on-shrinking-the-generation-verification-gap-with-weak-verifiers|Weaver source]] fits a 400M model on the weighted votes and keeps 98.2% of the gain while cutting inference FLOPs by 99.97%, which turns the ensemble into a cheap inference-time selector. Grade the gate on the weighted posterior rather than on per-question lift, track per-error flip rates next to aggregate recall, and give production verification to the distilled cross-encoder instead of any single verifier (see: [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|per-question lift is brittle even when aggregate recall looks solved]]).

## Where it comes from

- [[notes-on-shrinking-the-generation-verification-gap-with-weak-verifiers|Shrinking the Generation-Verification Gap with Weak Verifiers]]

## What this builds on

- [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|Per-question verification lift is brittle even when aggregate recall looks solved]]
