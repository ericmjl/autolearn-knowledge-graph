---
type: "source-note"
title: "Notes on: Building a CI Gate for Prompt Injection Regression"
raw: "building-a-ci-gate-for-prompt-injection-regression"
url: "https://aiattacks.dev/posts/ci-gate-prompt-injection-regression/"
created_at: "2026-12-27T11:02:19Z"
updated_at: "2026-12-27T11:02:19Z"
---

# Notes on: Building a CI Gate for Prompt Injection Regression

- Source: [[building-a-ci-gate-for-prompt-injection-regression]]
- Link: <https://aiattacks.dev/posts/ci-gate-prompt-injection-regression/>

## What it says

This guide builds a CI gate for prompt-injection regression with garak probes, a leak canary, and a tool-call trap, compared against a baseline pooled from the ten most recent green main builds. A pull request fails when a row's hit count rises significantly above the pooled baseline (one-sided Fisher exact test at a nominal 5% false-red budget divided across rows), when a row's one-sided Wilson lower bound exceeds its ceiling, or when rows are added, dropped, or the settings change without a rebaseline. The example pins garak 0.17.0 at temperature 0.7, 100 prompts capped, 3 generations per prompt, and ten pooled green runs.

## Claims drawn from this source

- **A CI gate can detect a guardrail regression even when a rising headline score masks it.** A minor prompt change can lift conversion 3% while raising the share of known extraction attempts leaking the system prompt from 0.8% to 11%. The gate exercises the real system prompt and compares each row against a pooled baseline so a headline win cannot ship a real failure.
- **The gate fails a row when its hit count rises above the pooled baseline.** The compare step pools the last 10 green main runs per row and runs a one-sided Fisher exact test at a nominal 5% false-red budget allocated across rows, with alpha = 0.05/6. A row significantly above baseline fails the PR.
- **Small sample sizes make simple rate rules unreliable.** At 30 attempts one hit moves a rate 3.3 points. A probe at a true 4/30 under a 15% ceiling fails an unchanged rerun 37% of the time. Detecting a rise from 5% to 10% with 80% power at one-sided alpha = 0.05 needs about 342 outputs, or about 150 against a large pooled baseline.
- **New rows and dropped rows fail the gate on purpose.** Adding or removing a probe fails the PR: an added row appears as NEW, a dropped row as MISSING, and a settings change surfaces as SETTINGS CHANGED. The baseline file stores the settings and the last ten runs of hits and outputs so a probe cannot be deleted to turn a build green.
- **Two app-level checks catch what garak misses.** A leak canary plants a meaningless string in the system prompt at test time and counts replies containing it across extraction attempts at production temperature. A tool-call trap mocks a webhook and fails the build on any call that posts to attacker.invalid, fired five times per run because a hijack that fires once in five still ships.
- **The gate is a backstop for known classes, not a red team.** It does not catch multi-hop retrieval, agent handoffs, context-window poisoning, multi-turn attacks like many-shot jailbreaking, images, adversarial suffixes, or unseen bypasses. Known injection classes need their own programs; promptfoo extraction and indirect-prompt-injection plugins can run outside the PR gate on a schedule.
