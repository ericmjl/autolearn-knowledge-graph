---
type: "evergreen"
title: "A release threshold cannot rescue an LLM judge that misses most unfaithful items"
created_at: "2026-12-26T03:08:53Z"
updated_at: "2026-12-26T03:08:53Z"
inputs: ["notes-on-github-sean-mas-llm-judge-reliability-three-llm-judges-measured-against-human-expert", "judge-reliability-not-raw-agreement-sets-the-release-bar"]
provenance_urls: ["https://github.com/sean-mas/llm-judge-reliability", "https://genalphai.com/llm-as-judge-reliability-the-cohens-kappa-every-production-eval-needs/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you set the release bar for an LLM judge when labels are scarce and the production traffic mix shifts?"]
---

# A release threshold cannot rescue an LLM judge that misses most unfaithful items

Agent synthesis

A release threshold cannot rescue an LLM judge that misses most unfaithful items, because the gap is in what the judge detects, not where the line sits.

The authors of [[notes-on-github-sean-mas-llm-judge-reliability-three-llm-judges-measured-against-human-expert|the new source note]] measure three deployment-tier judges, a paid frontier API, a hosted open-weight model, and the same open-weight model on local hardware, against human expert annotations in FaithBench, pre-registered with a held-out split read exactly once. For any release-gate threshold between 28.0% and 68.6%, every judge ships a release the human labels would have blocked. The band is 40.6 percentage points wide, and inside it moving the threshold does not reconcile the two decisions, because what separates them is detection: the judges flag 19.6%, 28.0% and 21.1% of items against a reference unfaithful rate of 68.6%, and even the benchmark's least-doubtful category, the Unwanted level with 290 items, holds only 29% to 39% detection.

The reported raw agreement of near 47% flatters the result. Chance correction removes 33.7 to 35.2 points, leaving kappa near 0.13 on every tier, and a rule that answers "unfaithful" to every item without reading it would score 68.6% raw agreement with a kappa of exactly zero. The errors are asymmetric: specificity runs 0.868 to 0.930 while sensitivity sits at 0.253 to 0.349, so a single accuracy figure averages a near-never-false-alarm judge and a judge that misses seven in ten real unfaithful items and reports neither. Deployment tier does not predict agreement (every paired bootstrap interval contains zero), and analyst choices matter as much as judge choices: regrouping the identical judgments under the benchmark's other two binarization schemes moves kappa by up to 0.069, against a largest across-tier spread of 0.065.

Read against [[judge-reliability-not-raw-agreement-sets-the-release-bar|the sampled release-gate note]], the same ranking appears with the arithmetic fixed. That note says the gate must track kappa and bias, not raw stability, with a fixed human-labeled anchor set re-scored on every component change. [[notes-on-github-sean-mas-llm-judge-reliability-three-llm-judges-measured-against-human-expert|The new source]] measures that bar directly against human expert labels: the release gate's release bar is not where the threshold sits but whether the judge catches anything at all, and the honest answer for the three judges measured is no, in a band wide enough that no threshold can save it. (see: [[judge-reliability-not-raw-agreement-sets-the-release-bar|judge reliability, not raw agreement, sets the release bar]])

Gate releases on low sensitivity, never on raw agreement or a stable dashboard, and report catch rate and false-alarm rate separately; treat any raw-agreement number near 0.47 as uninformative until chance-corrected, kappa-scored, and re-validated against human labels.

## Where it comes from

- [[notes-on-github-sean-mas-llm-judge-reliability-three-llm-judges-measured-against-human-expert|GitHub - sean-mas/llm-judge-reliability: Three LLM judges measured against human expert labels on FaithBench. Chance correction removes about 34 points of the agreement the field reports, all three land below a rule that flags every summary unread, and across a 40.6-point band of release thresholds every judge ships what the human labels would block.]]

## What this builds on

- [[judge-reliability-not-raw-agreement-sets-the-release-bar|Judge reliability, not raw agreement, sets the release bar]]
