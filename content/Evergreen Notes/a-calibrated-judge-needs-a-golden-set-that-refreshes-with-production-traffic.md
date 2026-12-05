---
type: "evergreen"
title: "A calibrated judge needs a golden set that refreshes with production traffic"
created_at: "2026-12-03T14:02:04Z"
updated_at: "2026-12-03T14:02:04Z"
inputs: ["notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What happens to a calibrated judge when the golden set goes stale from real production failures?"]
links: [{"to": "calibrated-judges-not-trusted-ones-keep-evaluation-honest", "rel": "extends", "why": "Note A builds on Note B's calibration/re-calibration loop and adds the versioned golden-set refresh cycle, drift dashboard, and saturation/anchor/rolling/challenge-pool machinery."}]
created: "2026-12-03T14:02:04Z"
date: "2026-12-03"
---
Agent synthesis

A judge calibrated once on last year's golden set is not calibrated; it is calibrated to a stale picture of the product. According to the new source note, staleness arrives as traffic, system, knowledge, policy, label, saturation, and contamination drift, and the fix is a versioned refresh cycle that freezes a production sampling window, deduplicates and stratifies candidates, re-labels under the current rubric, re-runs a calibration subset, and publishes a new immutable dataset while keeping the old one for longitudinal comparison. According to the sampled judges evergreen, the calibration gate itself is discriminability screening, self-preference screening, and human-label agreement above roughly 0.80, re-checked after every model upgrade.

The synthesis is the loop between the two. Calibration answers "is the judge honest against people now?" but only within the golden set it was calibrated on, so when traffic shifts, the same number silently stops predicting production quality and the gate passes a judge that grades yesterday's reality. The refresh cycle turns the calibration gate into a recurring measurement: the anchor pool preserves severe historical failures and product invariants, the rolling stratified sample tracks current traffic with minimum floors for rare risky slices, the challenge pool probes what the product does not yet do, and each release carries a versioned report with source window, sampling plan, and scorer versions so the score can be explained months later. Saturation is the quiet failure mode the two notes share: engineers tune against the same visible cases, every candidate passes, and the offline ceiling looks like quality while the dataset stops separating anything.

The operating rule is that human-label calibration and dataset refresh are one loop, not two controls. Screening and calibration pick a judge worth defending; the refresh cycle keeps the defend-against targets current. When the golden set goes stale, the gate is not merely unmeasured, it is positively misleading, so the drift dashboard, including share of new incidents matched, human-versus-judge agreement over time, and production failure rate for candidates with similar offline scores, must ride alongside the pass rate, with a permanent minimum sample size for slices that carry outsized risk. (see: calibrated judges, not trusted ones, keep evaluation honest)

Gate the judge on the delta of the refreshed dataset, not the frozen baseline; publish the new version with its diff; and treat any calibration number without a current coverage report as untrustworthy. Feed at least one real production failure into the regression set every release rather than waiting for a full sprint.

## Where it comes from

- [[notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]

## How it relates

- Extends [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]: Note A builds on Note B's calibration/re-calibration loop and adds the versioned golden-set refresh cycle, drift dashboard, and saturation/anchor/rolling/challenge-pool machinery.

## Entities mentioned

- [[Entities/Concept/calibration-gate|calibration gate]] (Concept)
- [[Entities/Concept/golden-set|golden set]] (Concept)
- [[Entities/Concept/saturation|saturation]] (Concept)
- [[Entities/Concept/staleness|staleness]] (Concept)
- [[Entities/Method/versioned-refresh-cycle|versioned refresh cycle]] (Method)
- [[Entities/Tool/drift-dashboard|drift dashboard]] (Tool)
- [[Entities/Dataset/llm-golden-dataset|LLM Golden Dataset]] (Dataset)
- [[Entities/Metric/human-label-agreement|human-label agreement]] (Metric)
- [[Entities/Metric/human-versus-judge-agreement|human-versus-judge agreement]] (Metric)
- [[Entities/Metric/pass-rate|pass rate]] (Metric)
- [[Entities/Metric/production-failure-rate|production failure rate]] (Metric)
