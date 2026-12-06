---
type: "source-note"
title: "Notes on: Your LLM Judge Is Untested Software. Gate It Like the Rest of the Suite."
raw: "your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite"
url: "https://pnakhat.com/writing/llm-judge-calibration-ci.html"
created_at: "2026-12-06T10:02:00Z"
updated_at: "2026-12-06T10:02:00Z"
created: "2026-12-06T10:02:00Z"
date: "2026-12-06"
---
- Archived full text: [[your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite|Full archived text, with credits]]
- Link: <https://pnakhat.com/writing/llm-judge-calibration-ci.html>

## What it says

The author argues that an LLM judge is software under test like any other component, and that it must clear the same calibration gates as the agent it grades before it can block a merge. Human agreement on a frozen label set, bias probes matched to how the judge is invoked, pinned versions, and a promotion path separate advisory scorers from merge-blocking ones.

## Claims drawn from this source

- **An LLM judge is a stochastic grader with documented biases, not a trusted oracle.** The author notes that teams pin prompts and freeze goldens, then hand the merge decision to an uncalibrated LLM that prefers the longer answer, the first option, or the model family that wrote the transcript.
- **2026 research shows biases persist even in strong judges.** JudgeBiasBench documents a taxonomy of 12 bias types across four dimensions, with length, position, and beauty biases persisting across generative and discriminative judges, and the RAND Judge Reliability Harness found no judge uniformly reliable across benchmarks after formatting, paraphrasing, and verbosity changes.
- **Deterministic invariants do not need a judge; graded quality does.** Critical invariants like refund ≤ paid, one replacement SKU, and no PII leak in tool args stay binary and do not need an LLM to grade them, while everything that does inherit the judge's bugs.
- **Calibration requires a human agreement baseline against a frozen, domain-specific set.** The author prescribes a calibration set of agent transcripts labeled with the same rubric CI will use, scored under a fixed protocol (model id, prompt hash, temperature, pairwise order policy), with agreement above an explicit floor and disagreement cases reported.
- **Bias probes must match how the judge is actually invoked.** The author lists position swaps, verbosity comparisons (correct short vs incorrect long), paraphrase and format shifts, and self-preference checks, requiring each probe to fail the promotion checklist rather than run weekly unread.
- **A judge ships pinned or it is untested.** The author requires pinning the model identifier, refusing silent latest aliases, hashing the rubric file, pinning decoding settings and pairwise order policy, and treating a provider snapshot shipped under the same marketing name as a judge change that triggers re-calibration.
- **An uncalibrated judge may comment but must never block.** The author's promotion rule lets candidate judges appear as PR comments or nightly dashboards, moots fully calibrated judges into the pass-rate gate, auto-demotes judges that drift to advisory, and quarantines chronically disagreeing ones.
- **Re-calibration belongs on promotion, rubric edits, and provider upgrades.** The author says calibration sets and bias probes are cheaper than sampling the whole corpus, and should be spent at high blast radius: promotion events, rubric edits, and provider upgrades.

## Entities mentioned

- [[Entities/Concept/calibration-gate|calibration gate]] (Concept)
- [[Entities/Concept/promotion-path|promotion path]] (Concept)
- [[Entities/Concept/silent-latest-aliases|silent latest aliases]] (Concept)
- [[Entities/Concept/trusted-oracle|trusted oracle]] (Concept)
- [[Entities/Method/bias-probes|bias probes]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/pinning|Pinning]] (Method)
- [[Entities/Tool/rand-judge-reliability-harness|RAND Judge Reliability Harness]] (Tool)
- [[Entities/Dataset/calibration-set|calibration set]] (Dataset)
- [[Entities/Dataset/frozen-label-set|frozen label set]] (Dataset)
- [[Entities/Dataset/judgebiasbench|JudgeBiasBench]] (Dataset)
- [[Entities/Metric/human-agreement|human agreement]] (Metric)
