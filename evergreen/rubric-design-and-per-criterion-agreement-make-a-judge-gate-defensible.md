---
type: "evergreen"
title: "Rubric design and per-criterion agreement make a judge gate defensible"
created_at: "2026-12-13T00:09:44Z"
updated_at: "2026-12-13T00:09:44Z"
inputs: ["notes-on-llm-eval-rubric-design-interrater-agreement-a-reliable-scoring-workflow-qaskills-sh", "a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports"]
provenance_urls: ["https://qaskills.sh/blog/llm-eval-rubric-design-interrater-agreement", "https://agentreliability.dev/k/calibrating-your-llm-judge", "https://arxiv.org/abs/2609.02246", "https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do teams operationalize a judge manifest and side-by-side re-validation runs in a continuous integration pipeline?"]
---

# Rubric design and per-criterion agreement make a judge gate defensible

Agent synthesis

A judge gate is only as defensible as the rubric underneath it, so the decision, criteria, agreement statistics and CI coverage all travel with the score. The workflow in [[notes-on-llm-eval-rubric-design-interrater-agreement-a-reliable-scoring-workflow-qaskills-sh|the new source]] starts with a one-sentence decision contract that names what the score controls, for example whether a response can reach a customer without human review, then splits the decision into orthogonal, evidence-based criteria instead of broad quality words like "helpful" or "correct". Each criterion gets observable anchors with boundary pairs on the threshold, an explicit precedence rule for mixed responses, and a separate abstention state outside the quality scale so a broken fixture never masquerades as a judgment.

The mechanism that makes the gate a release instrument is calibration by measurement, not by meeting. Raters score 20 to 40 representative and boundary-enriched cases independently before any discussion, then exact agreement, Cohen's kappa, confusion matrices and severity distance are computed per criterion, with a local acceptance rule set before results are seen. An LLM judge is another rater on the same bounded packet: same rubric version, same output schema, evidence required, blinded holdout comparisons per criterion and slice, position-swap on a subset for pairwise evaluation, and recalibration when the judge model, prompt, decoding behavior or rubric moves.

Append-only ratings with case and rubric version, fail-closed coverage checks per (case, criterion), and three checks run separately (response quality, rating coverage, rater health) supply the CI side. The judge still does not gate beyond its measured precision: [[a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports|the calibrated judge note]] caps which decisions the judge may gate with everything else reporting as telemetry, while [[notes-on-llm-eval-rubric-design-interrater-agreement-a-reliable-scoring-workflow-qaskills-sh|the new source]] supplies the instrumentation that makes that ceiling operational. A material rubric change bumps the version and rescores the affected holdout, so trend lines never mix versions.

Start with the decision contract, keep the gate on per-criterion evidence and coverage rather than an aggregate, and route severe disagreements and agreement collapse to humans instead of trusting the aggregate while the instrument is unhealthy.

## Where it comes from

- [[notes-on-llm-eval-rubric-design-interrater-agreement-a-reliable-scoring-workflow-qaskills-sh|LLM Eval Rubric Design Interrater Agreement: A Reliable Scoring Workflow | QASkills.sh]]

## What this builds on

- [[a-calibrated-judge-gates-only-the-decisions-its-measured-precision-supports|A calibrated judge gates only the decisions its measured precision supports]]
