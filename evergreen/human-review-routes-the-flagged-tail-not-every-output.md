---
type: "evergreen"
title: "Human review routes the flagged tail, not every output"
created_at: "2026-12-24T17:11:57Z"
updated_at: "2026-12-24T17:11:57Z"
inputs: ["notes-on-human-in-the-loop-evaluation-that-scales-alpesh-nakrani", "human-labels-refresh-golden-sets-and-recalibrate-judges-in-a-closed-loop"]
provenance_urls: ["https://alpeshnakrani.com/blog/human-in-the-loop-evaluation/", "https://www.fiddler.ai/blog/human-in-the-loop-evaluation-llm-apps", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When automated judges and human labels disagree in the closed-loop refresh cycle, what does the loop do with the disagreement, and does the golden set actually get re-frozen?"]
---

# Human review routes the flagged tail, not every output

Agent synthesis

Human review scales by routing the flagged tail, not by reviewing every output. An automated layer ships the high-confidence, low-stakes majority and sends only the low-confidence, high-stakes, or adversarial slice to people, because human judgment is the scarce resource and it belongs where the machine is least sure.

Confidence here is a derived signal: agreement between an LLM judge run twice, the margin in a pairwise comparison, a retrieval-grounding check, or a small ensemble that disagrees. On a clinical-summary tool, the judge flagged about 6% of outputs as low-confidence or high-stakes; routing that slice to two clinicians caught 91% of the errors the old random-sample QA had been missing, while the other 94% shipped under the automated gate with the error rate unchanged. In [[notes-on-human-in-the-loop-evaluation-that-scales-alpesh-nakrani|the routing source]], that split separates human-in-the-loop from human-on-the-loop: specific items get gated by a person before they ship, and everything that cleared automatically is monitored as an aggregate.

The discipline behind the routed slice is blinding. Strip model names and version tags, randomize order, and withhold the running pass rate, or reviewers grade the story they already believe. A launch that looked like a 78% preference shipped on an unblinded thumbs-up; re-run blinded, the same comparison fell to 51%, a coin flip, and the two-week slip was worth more than the launch. Agreement is measured with chance-corrected statistics, Cohen's kappa (0.61 to 0.80 substantial, above 0.81 near-perfect) or Krippendorff's alpha (0.80 the usual bar), and when experienced reviewers disagree on a third of the cases, the problem is the rubric, not the people: read the disputed cases, sharpen the criteria, and re-measure. In [[human-labels-refresh-golden-sets-and-recalibrate-judges-in-a-closed-loop|the closed-loop note]], the batch step re-labels and re-calibrates the golden set; the reviewers carrying the routed slice need the same discipline, with seeded gold cases, monthly re-blinding, and load caps, because automation bias turns a tired reviewer into a confirmation step. At $90 per hour and four minutes per review, 10,000 outputs a day at 100% means about 667 reviewer-hours, north of 80 full-time people; routing 5% costs about 33 reviewer-hours, four or five people.

When automated judges and human labels disagree in the refresh cycle, the loop does not average the disagreement away. It reads the disputed cases, sharpens the criteria, and re-measures, and the golden set stays honest only as far as the agreement behind it. Routing thresholds drift with traffic, model updates, and adversaries learning the gaps, so the queue is an observability problem with no set-and-forget version: too loose and confident-wrong outputs ship under a green light, too tight and the bottleneck returns. Own the review tier as a first-class artifact, define the confidence signal and the routing thresholds, and price the tier before a customer prices it for you.

## Where it comes from

- [[notes-on-human-in-the-loop-evaluation-that-scales-alpesh-nakrani|Human-in-the-Loop Evaluation That Scales | Alpesh Nakrani]]

## What this builds on

- [[human-labels-refresh-golden-sets-and-recalibrate-judges-in-a-closed-loop|Human labels refresh golden sets and recalibrate judges in a closed loop]]
