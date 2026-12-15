---
type: "evergreen"
title: "Kappa pass lines are conventions, not standards"
created_at: "2026-12-15T08:10:02Z"
updated_at: "2026-12-15T08:10:02Z"
inputs: ["notes-on-kappa-thresholds-for-llm-judges-and-who-published-each-one-latenteval", "judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number"]
provenance_urls: ["https://latenteval.ai/research/kappa-thresholds-for-llm-judges", "https://dev.to/maya_andersson_dev/calibration-set-size-for-llm-as-judge-when-50-traces-is-enough-and-when-200-is-mandatory-d1d", "https://www.tekstream.com/blog/llm-as-a-judge-calibration-ai-quality/", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["What threshold on kappa or interval width should a judge calibration pass before shipping?"]
---

# Kappa pass lines are conventions, not standards

Agent synthesis

No kappa pass line is a standard. Five published bands from four sources, each written for a different coefficient and pairing, disagree on the same number: 0.65 reads substantial on Landis and Koch and moderate on McHugh 2012, and AWS refuses to lend its Cohen's-kappa wording to a Gwet's AC1 it never tested. A judge calibration therefore passes a threshold you set and record with its reasoning, not a band inherited from a scope that does not match the pairing.

Sizing the set by the rarest class, per [[judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|the sampled calibration-size note]], handles the set size but not the pass line. The reading layer comes from [[notes-on-kappa-thresholds-for-llm-judges-and-who-published-each-one-latenteval|the kappa-threshold source]]: the same kappa that passes for two humans can read near-zero for a judge-versus-human pairing, and a worked case with 90 percent raw agreement lands kappa near negative 0.05 next to an AC1 of 0.945. Label mix decides the reading, because when one label takes nearly every rating, chance agreement climbs and kappa falls for reasons unrelated to the raters.

According to [[notes-on-kappa-thresholds-for-llm-judges-and-who-published-each-one-latenteval|the kappa-threshold source]], recalibration cadences run weekly to quarterly across three vendors with no agreement, and three sources fire on an event rather than a date. A low band on an ambiguous rubric points back to the instructions, not the judge, and a band honest for low-stakes automation stops being a reading once the judge gates something expensive. The honest pass line is a recorded decision: pick a band from a source whose coefficient and pairing match, state the reasoning beside it, and let an event such as a model version change carry the re-check, with the set sized underneath it by the rarest class.

## Where it comes from

- [[notes-on-kappa-thresholds-for-llm-judges-and-who-published-each-one-latenteval|Kappa thresholds for LLM judges, and who published each one | LatentEval]]

## What this builds on

- [[judge-calibration-sets-must-be-sized-by-the-rarest-class-not-a-round-number|Judge calibration sets must be sized by the rarest class, not a round number]]
