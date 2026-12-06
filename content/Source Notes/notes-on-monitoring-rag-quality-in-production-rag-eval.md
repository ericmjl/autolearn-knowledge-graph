---
type: "source-note"
title: "Notes on: Monitoring RAG Quality in Production — RAG Eval"
raw: "monitoring-rag-quality-in-production-rag-eval"
url: "https://what-is-rag.net/blogs/monitoring-rag-quality-production/"
created_at: "2026-12-06T13:03:27Z"
updated_at: "2026-12-06T13:03:27Z"
created: "2026-12-06T13:03:27Z"
date: "2026-12-06"
---
- Archived full text: [[monitoring-rag-quality-in-production-rag-eval|Full archived text, with credits]]
- Link: <https://what-is-rag.net/blogs/monitoring-rag-quality-production/>

## What it says

The page argues that offline evaluation against a frozen set cannot see what breaks in production, so production monitoring monitors shape, not correctness, and pairs a small set of labelled canaries with eight unlabelled signals. It lists the eight signals (top-1 retrieval score distribution, weak-retrieval rate, refusal rate, answer length distribution, query novelty, retrieval concentration, reformulation rate, escalation rate), gives the sampled-judging recipe, restricts canaries to 20-50 narrow questions on a real serving path, alerts on shape rather than quality, and closes the loop by pulling traces and counting failure codes. Query novelty is named as the trigger to refresh the eval set from logs.

## Claims drawn from this source

- **Offline evaluation cannot see production breakage.** A frozen set cannot see the corpus drifting, the query mix shifting, a model updating under you, or a config change that only exists in the serving path; production has those and no labels.
- **Eight unlabelled signals detect change while infrastructure metrics look healthy.** Top-1 retrieval score distribution, weak-retrieval rate, refusal rate, answer length distribution, query novelty, retrieval concentration, reformulation rate, and escalation rate; none measures correctness, and all can move while infrastructure stays flat.
- **Query novelty is the trigger to refresh the eval set.** Query novelty is the share of live queries unlike anything in the eval set, measured as distance to the nearest eval question in embedding space; when it climbs, offline numbers describe an increasingly different population and the set should be refreshed from logs.
- **Sampled judging gives a real quality number on live traffic.** A small uniformly random per-hour sample of production answers is scored with claim-level faithfulness and relevance, using the same judge and prompt version as the offline suite, with the spend capped explicitly; divergence between the online and offline numbers is itself a key signal.
- **Narrow canaries catch config-level breakage within minutes.** Twenty to fifty questions with known good answers, fired every few minutes at the real production endpoint, are scored automatically against expected retrieved documents and expected key points; they are the only listed signal that catches a missing index rebuild, an overbroad filter, a permission change, or an embedding version mismatch within minutes.
- **Canaries stay narrow and go through the real serving path.** Exact expected document IDs and facts are kept deliberately; a canary that fails ambiguously gets muted, and routing through auth and filters defeats bypassing the path.
- **Alert on shape, not on quality.** Week-over-week distribution shift against the same weekday, step changes with no deploy, canary failures immediately and loudly, and a sampled-judge floor on a daily aggregate block false alarms from absolute thresholds.
- **The dashboard and failure taxonomy close the loop.** The four panels run in order: canary pass rate, weak-retrieval and refusal rates, daily sampled faithfulness drawn next to the offline number, and query novelty with retrieval concentration; every wrong production case gets a trace and a failure code, and monitoring that never produces eval cases decays into a wall of graphs.
