---
type: "evergreen"
title: "Judge self-agreement is consistency, not validity"
created_at: "2026-12-22T01:09:12Z"
updated_at: "2026-12-22T01:09:12Z"
inputs: ["notes-on-your-llm-judge-agrees-with-itself-that-does-not-mean-it-is-right", "kappa-pass-lines-are-conventions-not-standards"]
provenance_urls: ["https://layerlens.ai/blog/llm-judge-reliability-kappa-position-bias", "https://latenteval.ai/research/kappa-thresholds-for-llm-judges", "https://dev.to/maya_andersson_dev/calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory-d1d", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["Do the kappa pass lines for judge-versus-judge pairings match the judge-versus-human bands, or is the pairing itself what breaks them?"]
---

# Judge self-agreement is consistency, not validity

Agent synthesis

Judge self-agreement passes its own bar while the pairing fails the band. High agreement across repeated runs is a consistency score, not a validity score: a judge can reproduce the same biased verdict on the same input every time and still be wrong. According to [[notes-on-your-llm-judge-agrees-with-itself-that-does-not-mean-it-is-right|the LayerLens source]], a June 2026 study of 21 judges and 541,000 judgments translated 85% raw agreement on MT-Bench into a Cohen's kappa of roughly 0.48, barely above moderate, and 52% of models shifted four or more rank positions across benchmarks. Two production judges reached test-retest reliability above 0.95 while carrying position bias above 0.10, so a judge can be perfectly consistent and systematically wrong at once.

A sharper break sits in the pairing itself. According to [[kappa-pass-lines-are-conventions-not-standards|the kappa pass-line note]], no kappa pass line is a standard: the same number reads substantial under Landis and Koch and moderate under McHugh 2012, and the band is written for a specific coefficient and pairing. The judge-versus-judge pairing is a different measurement entirely, a rater agreeing with itself across trials, and the kappa computed on it does not transfer to the judge-versus-human pairing the same band was written for. The pairing, not the band, is what breaks the reading: a 0.48 kappa against self-agreement is not the same evidence as a 0.48 kappa against human labels, and no published band fixes either.

Pass a judge on both readings, not the self-agreement one. Report chance-corrected kappa beside the raw number, record the benchmark and compute budget beside the verdict, run every pairwise comparison in both orderings, strip model identifiers before judging, and aggregate 20 to 50 trials per item before trusting a ranking. A judge that is 85% self-consistent and collapses across benchmarks is not a reliable instrument, and the pairing is what broke the band.

## Where it comes from

- [[notes-on-your-llm-judge-agrees-with-itself-that-does-not-mean-it-is-right|Your LLM Judge Agrees with Itself. That Does Not Mean It Is Right.]]

## What this builds on

- [[kappa-pass-lines-are-conventions-not-standards|Kappa pass lines are conventions, not standards]]
