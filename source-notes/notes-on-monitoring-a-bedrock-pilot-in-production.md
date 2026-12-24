---
type: "source-note"
title: "Notes on: Monitoring a Bedrock Pilot in Production"
raw: "monitoring-a-bedrock-pilot-in-production"
url: "https://barkingiguana.com/writing/monitoring-a-bedrock-pilot-in-production/"
created_at: "2026-12-24T23:03:44Z"
updated_at: "2026-12-24T23:03:44Z"
---

# Notes on: Monitoring a Bedrock Pilot in Production

- Source: [[monitoring-a-bedrock-pilot-in-production]]
- Link: <https://barkingiguana.com/writing/monitoring-a-bedrock-pilot-in-production/>

## What it says

Craig Webster's post builds the monitoring stack Lodgewise runs on its two Bedrock pilots (maintenance triage and tenant Q&A), copying the shape of SageMaker Model Monitor by hand: model invocation logging as capture, a dated golden set and input profile as baseline, an EventBridge-scheduled Lambda that replays the golden set and measures the input distribution, and CloudWatch alarms plus a dated S3 report. Ground truth for the outputs is a human verdict routed through an SQS review queue, so the golden set hardens as incidents and overturns flow in. A baseline owner runs nightly jobs, weekly signal reviews, and monthly refresh of the golden set and input profile, and the autonomy rung climbs only when the numbers hold across a review period.

## Claims drawn from this source

- **Bedrock has no built-in monitor, so the four Model Monitor parts are assembled by hand.** Claude is a hosted foundation model behind an API, not a SageMaker endpoint with a DataCaptureConfig. The shape is copied: capture, baseline, scheduled job, metrics plus report, with text instead of feature vectors, an LLM judge instead of Deequ statistics, and human verdicts instead of a label join.
- **Capture is model invocation logging, with a per-request envelope of the fields the monitor actually uses.** The Bedrock setting writes every request and response, with the guardrail trace, token counts, and latency, to S3 and CloudWatch Logs. Alongside it, Lodgewise writes a small per-request JSON envelope (ts, hashed tenancy_hash, action, confidence, category, citations, guardrail_intervened, model_id, latency_ms, tokens), partitioned by pilot and day, with the tenancy id hashed before it lands anywhere and guardrails masking PII before text is logged.
- **The baseline is two dated artifacts: the golden set and the input profile.** The model-quality baseline is the golden eval set that earned the launch, with faithful, cited-right, handed-off-when-it-should, and isolation-leak checks. The data-quality baseline is a profile of the traffic the golden set stands in for: category mix, handoff rate, question-length p50/p95, and an embedding centroid, all stored in S3 with a date.
- **The scheduled job runs nightly and does an output half and an input half.** EventBridge Scheduler fires a Lambda each night. The output half replays the golden set against the pinned model id and recomputes faithful, cited_right, isolation_leaks, and handoff_recall rates, exactly the eval that gates a merge. The input half reads the day's envelopes, computes category-mix PSI (plus >0.2 flagged as meaningful), embedding-centroid distance, handoff rate, guardrail rate, and p95 latency, and writes everything to CloudWatch and to a dated JSON report in S3.
- **Alarms split into paging and warning tiers, with TreatMissingData=breaching.** Isolation leaks above zero and missed emergencies above zero page. Faithfulness under 0.95, handoff rate outside its band, category PSI over 0.2, and p95 latency or spend creeping up all warn. TreatMissingData=breaching means a monitoring job that does not run is itself a breach.
- **Human verdicts close the loop and harden the golden set.** Capture feeds an SQS review queue with a small random sample of everything, every low-confidence or handed-off case, and every coordinator overturn. A reviewer's verdict appends to the golden set in S3 as a new permanent case, the baseline version ticks forward, and the next scheduled run measures against a tougher bar.
- **The cadence is nightly jobs, weekly owner review, monthly refresh,.** The scheduled job runs nightly. Weekly, a named owner looks at the signals that move: hand-off rate, category PSI, guardrail interventions, latency, cost. Monthly, the baselines get refreshed, the golden set from the review queue and the input profile from a clean window of traffic. The autonomy rung climbs only when the numbers hold across a review period, never on a single good week.
- **Model Monitor closed to new customers in July 2026, making the hand-rolled shape the default path.** Teams with schedules already running keep them, but a pilot starting now cannot switch Model Monitor on. The hand-rolled version of the same shape, with invocation logging as capture and scheduled evaluation jobs as the replay, is the path AWS points Bedrock workloads at.
