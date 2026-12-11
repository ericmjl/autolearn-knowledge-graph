---
type: "raw-source"
title: "LLM-as-a-Judge Calibration: Stopping Self-Bias, Verdict Flips & Silent Truncations · Josh Durey"
url: "https://jdurey.github.io/guides/llm-judge-calibration-and-qc/"
url_aliases: []
url_sha256: "33eaaf3067318e07"
fetched_at: "2026-12-11T03:02:00Z"
fetch_status: "ok"
added: "2026-12-11T03:02:00Z"
---

# LLM-as-a-Judge Calibration: Stopping Self-Bias, Verdict Flips & Silent Truncations · Josh Durey

- What this is: Web page from Josh Durey (Joshua Durey) - AI Grading, Rubrics & Quality Control, by Josh Durey, dated 2026-11-15.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How does judge calibration stay honest when production traffic and model updates erode it?
- Link: <https://jdurey.github.io/guides/llm-judge-calibration-and-qc/>

---

LLM-as-a-Judge Calibration: Stopping Self-Bias, Verdict Flips & Silent Truncations
How to calibrate LLM-as-a-Judge panels against human expert baselines: binary decomposed rubrics, cross-vendor panels, golden-set agreement checks, and catching silent HTTP 200 truncations.
Teams love LLM-as-a-Judge because human grading is slow. So someone wires a 1-to-5 star prompt onto the same model that wrote the answer. The dashboard shows a 4.7 average on Monday, and customers still complain on Wednesday.
An uncalibrated judge is worse than having no metric at all. It gives broken releases a green badge. Fixing judge trust comes down to four plain habits.
Swap 1-to-5 star ratings for yes/no facts
Ask a model to rate 'clarity' from 1 to 5 and it will pick 4 almost every time. Worse, swap the order of two bullets in the prompt and the score flips. Break vague ratings into yes/no facts instead. Did the reply cite the policy number? Was any refund tier invented outside the source table? Does the hint give away the answer? Yes/no checks match human experts far more often.
Split the writer model from the judge panel
Asking the same model five times only proves that it agrees with its own blindspots. In my multi-model panel tests and judge-trust benchmark, pairing separate model vendors cut false passes from 5% down to 0.0% on seeded bugs. When two vendors disagree, you know right where to look.
Check API cutoffs before you grade text
Across 88,000 API calls I audited across twelve models, 324 replies hit finish_reason = length or returned empty thinking blocks while reporting HTTP 200 OK. Check stop reasons in Python first so you never pay a judge to grade half a sentence.
Lock a 50-item human golden set
Before trusting any automated rubric, grade 50 real items yourself across clean passes, borderline calls, and real bugs. Track exact pass/fail match and false-pass rate on that folder. Every time you edit the rubric prompt, re-run those 50 items first to prove the change helped.
See how I apply these checks in a $4,500 AI Rubric & Exam Hardening Sprint.
Frequently asked questions
Why do 1-to-5 LLM judge scores fail in production?
Subjective 1-to-5 scales cluster around 4 and shift when prompt formatting changes. Decomposing rubrics into specific binary pass/fail checks makes verdicts reproducible and auditable.
How big should a golden calibration set be for an LLM judge?
Starting with 30 to 50 real examples labeled by a domain expert, balanced across clear passes, hard edge cases, and realistic defects, is enough to catch high false-pass rates early.
What is false-pass rate in LLM quality control?
False-pass rate is the share of defective outputs that an automated judge mistakenly marks as acceptable. In customer-facing or instructional systems, minimizing false passes matters more than raw average score.
