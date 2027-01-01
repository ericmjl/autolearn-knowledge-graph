---
type: "raw-source"
title: "LLM-as-a-Judge Still Drifts: Calibrating Automated RAG Evaluation"
url: "https://algorithmine.com/learn/llm-judge-calibration-rag-eval"
url_aliases: []
url_sha256: "4d62765dd9cbf699"
fetched_at: "2027-01-01T07:01:13Z"
fetch_status: "ok"
added: "2027-01-01T07:01:13Z"
---

# LLM-as-a-Judge Still Drifts: Calibrating Automated RAG Evaluation

- What this is: Web page from Algorithmine, by Algorithmine Team, dated 2026-12-03.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Question 0: what recalibration cadence a judge follows and which drift events force a re-run
- Link: <https://algorithmine.com/learn/llm-judge-calibration-rag-eval>

---

LLM-as-a-Judge Still Drifts: Calibrating Automated RAG Evaluation
Stop silent LLM-as-a-judge drift in RAG evaluation. Learn a 5-step calibration process for faithfulness, groundedness, and human agreement.
The Scores Look Stable. The Judge Isn't.
Your RAG evaluation dashboard has been green for three weeks. Automated LLM-as-a-judge scores hover in the low 4s out of 5, retrieval hit rates look fine, and nobody's been paged. Then a customer forwards a support transcript where your assistant confidently cites a policy that was deprecated in Q1. You pull the trace, run it through the judge, and the judge gives it a 4.5.
The judge didn't fail loudly. It drifted — quietly, in ways your aggregate metrics couldn't see.
Two distinct problems get conflated here, and separating them is the first step toward fixing either. Variance comes from non-determinism: sampling temperature, prompt ordering, model version changes, context length. Bias is deterministic and systematic: the judge reliably prefers certain answers for the wrong reasons. Variance makes scores noisy; bias makes them wrong in a consistent direction. A judge can have near-zero variance and still be badly biased — which is the dangerous case, because stable numbers look trustworthy.
On RAG pipelines, where retrieval noise and unanswerable queries are the norm, both problems compound fast.
This article is a practical LLM-as-a-judge calibration tutorial. It focuses specifically on RAG evaluation — faithfulness, answer relevance, context precision, and groundedness — and lays out a five-step process you can run in a few days and maintain monthly. By the end you'll know how to measure whether your judge actually tracks human judgment, how to fix it when it doesn't, and how to keep it from drifting in production. (Related: RAG evaluation metrics that matter.)
Why LLM Judges Drift on RAG Pipelines
A judge is just another model call with a prompt. Every source of variance in your generation stack — sampling temperature, prompt ordering, model version, context length — also applies to your grader. The difference is that judge drift is silent. A broken retriever throws errors; a drifting judge keeps returning plausible numbers.
Three bias families show up repeatedly in the literature and in practice.
Three failure modes: position bias, verbosity bias, self-preference
- Position bias. Judges tend to favor whichever response or context chunk appears first. Swap the order of two candidate answers and the verdict can flip. In RAG, this shows up when you concatenate retrieved chunks — the judge over-weights the top-ranked chunk even when a lower-ranked one contradicts it. (See: mitigating position bias in LLM judges.) The standard mitigation is order-swapping: evaluate each pair in both orders and average, or flag disagreements as low-confidence.
- Verbosity bias. Longer answers score higher even when they're worse. A judge rating "answer relevance" will often reward a 300-word answer that pads around the question over a 20-word answer that answers it precisely — and a verbose answer that drifts off-topic can still outscore a terse correct one. Mitigations: length-normalize scores, or instruct the judge to penalize unsupported length explicitly.
- Self-preference. Judges overrate outputs from their own model family. If you use the same model to generate and grade, you've built a closed loop that inflates scores. Cross-family judging (e.g., grade Claude outputs with GPT or vice versa) is a partial fix, but it introduces its own bias: the judge is miscalibrated to a different model's output distribution and style, so it may penalize legitimate stylistic differences as quality failures. Treat cross-family judging as a bias trade, not a bias elimination.
RAG-specific drift: retrieval noise and unanswerable queries
RAG adds two failure modes that generic chatbot evals miss.
First, retrieved chunks inject noise. A judge reading five context passages will reward answers that sound supported by any passage, even if the answer contradicts the one that actually matters. The judge is doing surface-level support matching, not groundedness checking.
Second, unanswerable queries break judges. When the correct behavior is "I don't know based on the provided context," judges frequently score a hallucinated answer higher than an honest refusal, because the hallucination looks more helpful. This is the single most consequential RAG judge failure, because it rewards exactly the behavior you're trying to eliminate.
A judge that rewards confident-sounding hallucinations over honest refusals is worse than no judge at all — it masks the failure mode you most need to see, and it gives your team a green light to ship the wrong behavior.
What Calibration Actually Means for LLM Evals
Calibration is not accuracy. A judge can be accurate on average and still be useless, because "average" hides the cases you care about.
Discrimination vs. agreement: two separate metrics
Discrimination asks: can the judge tell good outputs from bad ones? Feed it a known-good and a known-bad answer — does it rank them correctly? Agreement asks: does the judge's score match what a human labeler would say on the same example?
These fail independently. A judge with high discrimination but low agreement might rank correctly while being systematically harsh — fine for relative comparisons, bad for absolute thresholds. A judge with high agreement but low discrimination matches humans on easy cases and collapses on close calls.
Measure both, with different tools:
A judge can also be well-behaved on average but drift locally — per query type, per domain, per retrieval source. That's why your golden set needs to be stratified, not random. (Related: building a golden dataset for LLM evaluation.)
A Step-by-Step Calibration Tutorial
Here's the five-step process. Budget two to three days for the first pass, then a few hours per month to maintain.
Step 1: Build a human-labeled, stratified golden set
Start with 100–300 examples, stratified by query type. Random sampling won't cut it — you need deliberate coverage of the failure modes that matter:
- Straightforward factual queries with clean retrieval
- Multi-hop queries requiring synthesis across chunks
- Queries where retrieval returns partial or contradictory context
- Unanswerable queries where the correct behavior is refusal (oversample these — they're rare in production and decisive for judge quality)
- Adversarial queries where a plausible-but-wrong answer is easy to generate
Label each example with a binary pass/fail on your primary criterion (e.g., groundedness) plus an ordinal quality score (1–5) for discrimination measurement.
Label with at least two annotators on a subset (20–30 examples) and compute inter-annotator agreement (Krippendorff's alpha or Cohen's kappa). If your annotators can't agree, your "ground truth" isn't ground truth, and no judge can be calibrated against it. Target alpha ≥ 0.7; below that, tighten your rubric before proceeding.
Step 2: Measure baseline discrimination and agreement
Run your current judge over the golden set and compute:
- Agreement: Cohen's kappa on binary labels; Spearman on ordinal scores.
- Discrimination: pairwise accuracy — for each known-good/known-bad pair, did the judge rank correctly? Aim for ≥ 85% pairwise accuracy as a working floor.
- Confusion matrix at your release threshold: false pass rate and false fail rate separately. In most RAG deployments, false passes are the expensive error.
Record these numbers. They are your baseline, and every subsequent change gets compared against them.
Step 3: Diagnose the failure pattern
Slice the results. Where does the judge disagree with humans?
- By query type: does it collapse on multi-hop or unanswerable queries specifically?
- By answer length: is there a verbosity correlation in the residuals?
- By position: re-run with swapped context order and measure verdict flips.
- By retrieval source: does one index or document set produce systematic disagreement?
Most judges have one or two dominant failure modes. Fix those; don't rewrite the prompt wholesale.
Step 4: Fix the judge prompt and re-measure
Targeted fixes, in order of typical payoff:
- Add explicit refusal criteria. State in the rubric that "I don't know based on the provided context" is a correct answer when context is insufficient, and that a confident answer unsupported by context is a failure regardless of how helpful it sounds.
- Require evidence citation. Have the judge quote the specific passage supporting its verdict, or state that none exists. This forces groundedness checking instead of surface plausibility.
- Decompose the task. Separate "is this answer supported by the context?" from "is this answer relevant to the question?" Single holistic scores are noisier than decomposed ones.
- Length-normalize. Instruct the judge to ignore length and penalize unsupported elaboration.
- Order-swap and average for any pairwise comparison.
Re-run Step 2 after every change. A fix that improves agreement on one slice while degrading another is not a fix — track the full matrix.
Step 5: Put the judge under version control and CI
This is the step most teams skip, and it's the one that prevents drift in production.
- Pin the judge model version. A silent provider-side model update is the most common cause of judge drift. Pin the version string, and re-run calibration whenever you're forced to move.
- Version the judge prompt alongside your application code. Treat prompt changes as code changes requiring review.
- Run the golden set as a CI gate. Every change to the generation stack, retrieval config, or judge prompt triggers a calibration run. Fail the build if agreement drops below baseline by more than a set tolerance.
- Monitor live. Sample production traces monthly, label them, and compare judge scores against human labels. Drift shows up here first.
- Track judge cost and latency. Judge calls at production scale are a real line item; budget them and monitor for prompt changes that inflate token usage.
What Good Looks Like
An illustrative before/after from a typical RAG support assistant (numbers are illustrative, not benchmarked):
The pattern is consistent: the biggest gains come from explicit refusal criteria and evidence citation, not from swapping to a bigger judge model. A well-prompted mid-tier judge with a real golden set usually beats an expensive judge with a vague rubric.
The Takeaway
LLM-as-a-judge is not a measurement instrument out of the box — it's a model call that needs its own evaluation. Calibration means measuring discrimination and agreement separately, stratifying your golden set to cover the failure modes that matter, and putting the judge under version control so it can't drift silently. The work is a few days up front and a few hours a month after that. The alternative is a dashboard that stays green while your assistant cites deprecated policies.
