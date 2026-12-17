---
type: "source-note"
title: "Notes on: Your Eval Set Is Rotting: A Theme-Fingerprint Drift Check"
raw: "your-eval-set-is-rotting-a-theme-fingerprint-drift-check"
url: "https://dev.to/codepro_9661/your-eval-set-is-rotting-a-theme-fingerprint-drift-check-1d03"
created_at: "2026-12-17T06:02:29Z"
updated_at: "2026-12-17T06:02:29Z"
---

# Notes on: Your Eval Set Is Rotting: A Theme-Fingerprint Drift Check

- Source: [[your-eval-set-is-rotting-a-theme-fingerprint-drift-check]]
- Link: <https://dev.to/codepro_9661/your-eval-set-is-rotting-a-theme-fingerprint-drift-check-1d03>

## What it says

The author describes a weekly theme-fingerprint check that compares the prompt vocabulary of a frozen eval set against real production logs to detect when eval scores have stopped reflecting production reality. Freeze-vs-drift: production prompts drift while eval prompts stay frozen, so scores climb while real quality sinks, and leaderboards never see current users. The detector has three steps: lowercase and extract word tokens, drop stopwords and words shorter than four characters, and turn the survivors into sets compared with Jaccard. A Jaccard score below 0.6 signals that the eval set no longer represents production, and the weekly job writes one JSON line with a verdict (stale or fresh) that feeds a dashboard or Slack bot. A stale verdict triggers eval-set rebuild before any model comparison, because a rotting set actively sells the wrong model. The check assumes a stable product: synonyms are invisible (payment vs billing never overlap), short prompts and tiny samples make noisy bags, and weekly-shipping teams need threshold tuning. Minimum a few hundred prompts per side. The author runs the job on MonkeyCode's free model access and free server with weekly scheduling and discloses the MonkeyCode outreach.

## Claims drawn from this source

- **Frozen eval prompts drift away from drifting production prompts, so scores rise while real quality sinks.** The author watches a support bot score 84% on the benchmark while users complain; the eval set still measured the old product while the users had moved on.
- **The theme fingerprint is three steps: lowercase, token-bag with stopword and short-word filtering, Jaccard comparison.** Lowercase every prompt and extract word tokens; drop stopwords and words shorter than four characters; compare eval and production sets with a Jaccard score. No vector database, no GPU, just filtered words.
- **A Jaccard score below 0.6 means the eval set no longer represents production.** The author treats the score as a verdict, not a number: below 0.6 the set no longer represents production and trusting its numbers is a habit, not a measurement.
- **The weekly job writes one JSON line with a verdict column that feeds a dashboard or Slack bot.** The job runs python drift_check.py --eval data/eval_prompts.jsonl --prod data/production_prompts.jsonl --threshold 0.6, and writes a line like {"date": "2026-08-28", "jaccard": 0.51, "eval_n": 400, "prod_n": 1200, "verdict": "stale"}. Train the team to read the verdict column first.
- **A stale verdict is a trigger to rebuild the eval set before spending tokens on model comparison.** A rotting eval set does not just mislead; it actively sells the wrong model because the score difference seen is noise plus drift. The fresh verdict means model shopping can proceed.
- **The check needs a few hundred prompts per side and breaks on synonyms, short prompts, and weekly-shipping cadence.** A keyword fingerprint ignores synonyms, so a pure rename looks like drift; short prompts produce noisy bags; and teams that ship a major feature every week will scream constantly, needing threshold tuning. Use at least a few hundred prompts per side.
- **Ask whether the eval set still describes this week before asking which model is better.** The author's closing decision: do not ask which model is better this week; ask whether your eval set still describes this week. The fingerprint answers the second question cheaply, and the answer decides whether the first is even worth asking.
