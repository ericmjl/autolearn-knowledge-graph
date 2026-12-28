---
type: "evergreen"
title: "Judge self-preference audits need statistical power, not just cadence"
created_at: "2026-12-28T15:07:24Z"
updated_at: "2026-12-28T15:07:24Z"
inputs: ["notes-on-github-effram360-judgecal-statistically-rigorous-batch-first-reliability-auditing-for-llm", "blind-panels-hide-names-not-self-preference-bias", "a-weekly-drift-cron-is-the-standing-floor-for-a-judge-audit"]
provenance_urls: ["https://github.com/Effram360/judgecal", "https://www.startrise.io/blog/llm-judge-bias/", "https://mlflow.org/articles/integrating-evaluation-into-ai-workflows-2026-guide/", "https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://vuihoc.ai/case-studies/eval-framework/implementation/", "https://tianpan.co/blog/2026/04/27/llm-judge-bias-audit-length-position-format", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://metix.ai/research/agent-performance-drift"]
refutation_status: "untested"
answers_questions: ["What do eval harnesses do for ongoing judge self-preference audits across model generations?"]
---

# Judge self-preference audits need statistical power, not just cadence

Agent synthesis

An LLM judge that reports a bare score proves nothing, and an audit that cannot detect the bias it is hunting certifies nothing either. In [[notes-on-github-effram360-judgecal-statistically-rigorous-batch-first-reliability-auditing-for-llm|the judgecal source]], an audit runs as a measurement problem: five behavioral probes (position, verbosity, self-preference, template sensitivity, stability), each metric with a clustered-bootstrap confidence interval, McNemar p-values on order-flip pairs, Benjamini-Hochberg q-values across the card, and a minimum detectable effect compared against a pre-registered floor. At n=150, the demo carried the position probe to a detected verdict (first-pick rate 64.7%, 95% CI 60.3% to 69.2%, q = 0.002) while pad_pick_rate, length_glm_coef, and self_error_pick_excess came underpowered against their floors, and the card said so instead of issuing a clean bill of health.

Blind panels hide names, not self-preference. [[blind-panels-hide-names-not-self-preference-bias|The blind-panels note]] shows the familiarity signal surviving blinding: Claude Opus 5 graded the field 7.25 points below the panel average yet still awarded itself +2.87. The missing layer comes from [[notes-on-github-effram360-judgecal-statistically-rigorous-batch-first-reliability-auditing-for-llm|the judgecal source]]: the self-preference probe is a named, flagged, powered metric with a pre-registered effect-size floor, so a generous or self-favouring judge cannot clear the bar silently.

According to [[a-weekly-drift-cron-is-the-standing-floor-for-a-judge-audit|the weekly-drift-cron note]], verdict caches make a re-run cost one cheap pass, but the cron only decides when the audit runs, not whether it can see the bias you care about. A cron that re-runs a weak audit every week is worse than none: it pays the price and re-affirms the same null. Cadence keeps the judge fresh between events; the powered audit tells the team what the fresh judge looks like. (see: [[a-weekly-drift-cron-is-the-standing-floor-for-a-judge-audit|a weekly drift cron is the standing floor for a judge audit]])

Run judge audits as batch work with pre-registered floors, report underpowered nulls honestly, and validate the instrument against planted biases before verdicts ship.

## Where it comes from

- [[notes-on-github-effram360-judgecal-statistically-rigorous-batch-first-reliability-auditing-for-llm|GitHub - Effram360/judgecal: Statistically rigorous, batch-first reliability auditing for LLM judges & reward models — clustered-bootstrap CIs, McNemar, BH-FDR, power/MDE, planted-bias validation. No API key required.]]

## What this builds on

- [[blind-panels-hide-names-not-self-preference-bias|Blind panels hide names, not self-preference bias]]
- [[a-weekly-drift-cron-is-the-standing-floor-for-a-judge-audit|A weekly drift cron is the standing floor for a judge audit]]
