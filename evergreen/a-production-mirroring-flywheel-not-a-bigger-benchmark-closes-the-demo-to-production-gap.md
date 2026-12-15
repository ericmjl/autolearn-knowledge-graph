---
type: "evergreen"
title: "A production mirroring flywheel, not a bigger benchmark, closes the demo-to-production gap"
created_at: "2026-12-15T11:15:30Z"
updated_at: "2026-12-15T11:15:30Z"
inputs: ["notes-on-the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://dev.to/techlogstack/the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work-3cni", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How often should a production faithfulness judge be re-calibrated, and on what basis should the golden set refresh be scheduled?"]
---

# A production mirroring flywheel, not a bigger benchmark, closes the demo-to-production gap

Agent synthesis

Closing the demo-to-production gap is a recurring loop, not a one-time gate. In [[notes-on-the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work|the eval-flywheel source]], Shopify's Flow agent passed a hand-crafted 300-example benchmark and still diverged on real merchant workflows in shadow traffic. The team iterated the judge from Cohen's Kappa 0.02 to 0.61, past the 0.60 trust threshold with a human evaluator baseline of 0.69, then mirrored real traffic through current and candidate models, fed the failure cases back into the training set, and retrained weekly on H200 GPUs with caching. Two weeks of shadow traffic closed the gap, and in the source, 80% quality arrives in weeks while the final 15% takes most of the time. The evaluation gate comes from [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|the sampled judges evergreen]]: discriminability screening, self-preference screening, and human-label calibration above roughly 0.80, re-checked after every upgrade. The synthesis is the loop between the two: the gate answers whether the judge is honest against people now, and the flywheel answers whether the product still matches real users, with a weekly retrain on real production signal keeping the model aligned with the world it serves. A golden set is never frozen; it refreshes from confirmed production failures, and a judge calibrated once is calibrated to yesterday's reality. Gate a candidate on the delta from a refreshed golden set, not the frozen baseline, and treat any calibration number without a current coverage report as untrustworthy.

## Where it comes from

- [[notes-on-the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work|The 80% Problem: Why Getting an LLM System to 'Works in Demo' Is 20% of the Work]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]
