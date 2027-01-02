---
type: "evergreen"
title: "Detecting judge drift is a sample-sizing problem, not a calendar cadence"
created_at: "2027-01-02T02:11:26Z"
updated_at: "2027-01-02T02:11:26Z"
inputs: ["notes-on-your-llm-judge-is-a-measurement-instrument-calibrate-it", "uncalibrated-judges-may-comment-but-must-never-block-the-merge"]
provenance_urls: ["https://formation.dev/blog/llm-judge-calibration-evaluation-drift", "https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How quickly can production drift of a calibrated LLM judge be detected, and what trigger should fire re-calibration beyond rubric edits and provider upgrades?"]
---

# Detecting judge drift is a sample-sizing problem, not a calendar cadence

Agent synthesis

Detecting judge drift is a sample-sizing problem, not a calendar cadence. An LLM judge is a measurement instrument whose agreement with humans erodes as traffic, document sets, and generator models change, even when the judge itself is pinned. The drift gate is only as good as the sample behind it: too small, and rare failures stay invisible. [[notes-on-your-llm-judge-is-a-measurement-instrument-calibrate-it|The Formation source]] makes the arithmetic explicit, and it makes the opex explicit too.

The sample math is the mechanism. For a failure in fraction p of a segment with judge recall r, n randomly sampled items surface at least one flagged instance with probability 1 - (1 - p*r)^n. When p*r is small, detection depends roughly on n*p*r, so halving prevalence or recall doubles the sample for the same detection probability. [[notes-on-your-llm-judge-is-a-measurement-instrument-calibrate-it|The Formation source]] keeps four numbers separate: the configured sample rate, the eligible traffic it applies to, the judge provider's rate limit, and worker throughput. Achieved judged volume is the configured rate applied to eligible traffic, capped by whichever of the last two binds first; a rate limit that binds at peak skews the sample toward off-peak traffic, and per-segment judged-item counts make the real achieved rate visible. Judge spend per day runs judged items times criteria times tokens times price per token, and retrieved context makes one judgment cost as much as the generation it evaluates, so a small sample is only as cheap as the segment it misses.

Recalibration fires on events, not on dates. Tie the cadence to how quickly product areas, document sets, and question types change; relabel after generator model changes and large documentation updates, not on a calendar. A judge version change is a schema migration: pin an exact, dated model version instead of an alias, store the version identifier with every score, and run old and new judges in parallel for an overlap period on a frozen human-labeled set and a slice of recent traffic, comparing precision and recall per criterion and segment. A faithfulness rate that falls the week the judge was upgraded may reflect a stricter instrument, not a worse assistant, so check version history before rolling back a generator or retrieval change.

In [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|the calibration-promotion evergreen]], the promotion contract runs advisory until calibrated, demoted on drift, no merge veto before the gate. The sampling math and the volume accounting come from [[notes-on-your-llm-judge-is-a-measurement-instrument-calibrate-it|the Formation source]]: human labels per segment, agreement statistics like Cohen's kappa, and bias checks on the judge itself. Together the two notes make recalibration a state move with an observable canary: drift visible in the human-label time series, sized to detect rare per-segment failures before customers see them. Size the sample from the prevalence and recall you care about, keep the achieved volume visible per segment, and treat the human-label time series as the canary that fires the recalibration.

## Where it comes from

- [[notes-on-your-llm-judge-is-a-measurement-instrument-calibrate-it|Your LLM Judge Is a Measurement Instrument. Calibrate It.]]

## What this builds on

- [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]]
