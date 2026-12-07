---
type: "source-note"
title: "Notes on: Dataset freshness monitoring in the Federal Regulatory Data Hub"
raw: "dataset-freshness-monitoring-in-the-federal-regulatory-data-hub"
url: "https://morvs.ai/writing/regulatory-staleness-monitoring/"
created_at: "2026-12-07T08:01:56Z"
updated_at: "2026-12-07T08:01:56Z"
---

# Notes on: Dataset freshness monitoring in the Federal Regulatory Data Hub

- Source: [[dataset-freshness-monitoring-in-the-federal-regulatory-data-hub]]
- Link: <https://morvs.ai/writing/regulatory-staleness-monitoring/>

## What it says

MORVS describes the freshness monitoring layer of the Federal Regulatory Data Hub, which ingests 208 federal datasets on cadences from every 10 minutes (EDGAR 8-K) to daily (SAM.gov exclusions) across eight D1 shards. The monitoring layer answers whether ingest actually ran and whether served data is current. Each of the 197 sources carries a freshness config with expected cadence, max tolerated staleness, criticality tier, and alert channels. An ingest audit table records every attempt with record-level deltas and a classified error; a staleness query measures elapsed minutes since the last successful ingest (error IS NULL), a Cloudflare Worker cron checks every 5 minutes against the config, and multi-channel alerting deduplicates via KV with criticality-dependent severity (Slack once, email every 30 min for critical, PagerDuty past double the threshold). A separate OFAC monitor polls the SDN ETag every 10 minutes to distinguish a publish delay from an ingest failure, and five ingest error classes (network timeout, auth failure, schema drift, empty response, parse failure) route to different playbooks. A public status page exposes per-dataset staleness against config.

## Claims drawn from this source

- **Staleness risk is asymmetric across sources.** A stale EDGAR 8-K index for an hour is a minor inconvenience, while a stale OFAC SDN list during a sanctions package is a material compliance gap; thresholds and alert severity must reflect that asymmetry, not treat all sources uniformly.
- **Freshness configs carry three values per source.** Each source encodes expected update cadence, maximum tolerated staleness before alerting, and a criticality tier that determines alert channels (slack, email, pagerduty).
- **The gap between cadence and max staleness is intentional.** OFAC SDN (cadence 60 min, max stale 90) allows one missed polling cycle; EDGAR 8-K (cadence 10, max stale 20) has a tight window because the ingest is event-driven; daily datasets add buffer for late government publishes.
- **Staleness measures elapsed time since the last successful ingest.** The staleness query joins the ingest audit table with WHERE error IS NULL, so failed attempts do not reset the clock; a source that failed five times in a row still accrues staleness from its last success.
- **A 5-minute cron checks every source in about 80ms.** A Cloudflare Worker runs the staleness check every 5 minutes across all 197 sources, catching a EDGAR ingest failure within two polling cycles while keeping D1 query load low.
- **Alerting is deduplicated and severity-scaled per criticality.** Slack fires once for high and critical sources, email resends every 30 minutes for critical sources until resolved, and PagerDuty fires only past double the max threshold, with KV state expired after 2 hours so recovery can re-alert.
- **A separate monitor distinguishes OFAC publish delay from ingest failure.** The OFAC monitor polls the SDN XML endpoint every 10 minutes using conditional GET on ETag, triggers an immediate ingest on a new ETag, and fires a delay alert 90 minutes after the expected publish time on business days.
- **Failed ingests are classified into five error classes.** Network timeout, auth failure, schema drift, empty response, and parse failure route to different playbooks: ops alerts for transient classes, credential rotation alerts for auth, and developer alerts for schema drift and parse failures.
