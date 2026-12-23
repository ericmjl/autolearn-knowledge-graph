---
type: "evergreen"
title: "Slice gates and graduating traces keep the deployment gate live"
created_at: "2026-12-23T05:11:39Z"
updated_at: "2026-12-23T05:11:39Z"
inputs: ["notes-on-what-is-slice-based-evaluation-why-aggregate-accuracy-numbers-lie-alpesh-nakrani", "recency-sliced-scores-expose-the-drift-the-aggregate-hides"]
provenance_urls: ["https://alpeshnakrani.com/blog/what-is-slice-based-evaluation-why-aggregate-accuracy-lies/", "https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph", "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["How should recency-sliced eval scores be wired into the deployment gate without freezing the set again?"]
---

# Slice gates and graduating traces keep the deployment gate live

Agent synthesis

A deployment gate should read fresh slice-level scores in CI and graduate production failures into the golden set, instead of freezing the suite again or trusting the aggregate.

The mechanism comes from [[notes-on-what-is-slice-based-evaluation-why-aggregate-accuracy-numbers-lie-alpesh-nakrani|the slice-gating source]]. The golden dataset is partitioned into explicit risk slices: adversarial edge cases, multi-hop synthesis, permission boundaries, negation queries, and malformed upstream payloads. A pull request that improves the average by two points while regressing on the security or revenue-critical slice is blocked at the merge. A fast 40-to-60 case golden subset runs in the gate, and every execution writes an OpenTelemetry span; anomalous traces, retries, abstentions, human overrides, and high-latency outliers are sampled into the staging queue, so last week's production surprise becomes next week's permanent CI regression test. In the worked example, a prototype that looked effortless on twenty hand-picked cases replayed against 2,500 historical production requests with p95 latency at 5,600ms, 32% edge-case failures, and $3.15 per completed workflow; after the boundary rebuild, p95 fell to 485ms, exceptions to 3%, and unit cost to $0.14 per verified run.

The frozen set keeps its job as the regression anchor, not the gate. According to [[recency-sliced-scores-expose-the-drift-the-aggregate-hides|the recency-sliced scores note]], a frozen suite ages as traffic moves, and the staleness hides inside the mean: 94% on examples added a year ago against 73% on last month's examples quantifies the drift. The two pieces compose. The frozen core anchors regression claims, the fresh cohorts carry the gate, and trace graduation is the queue that keeps the golden set current, with golden datasets and prompt specifications versioned in Git and 48 hours of shadow traffic before a live cutover.

Wire the gate to the fresh slice scores and the graduation queue, keep the frozen core as the regression anchor, and treat last week's production failure as next week's CI regression test.

## Where it comes from

- [[notes-on-what-is-slice-based-evaluation-why-aggregate-accuracy-numbers-lie-alpesh-nakrani|What Is Slice-Based Evaluation? Why Aggregate Accuracy Numbers Lie | Alpesh Nakrani]]

## What this builds on

- [[recency-sliced-scores-expose-the-drift-the-aggregate-hides|Recency-sliced scores expose the drift the aggregate hides]]
