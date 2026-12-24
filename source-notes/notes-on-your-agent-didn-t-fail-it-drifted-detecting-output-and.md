---
type: "source-note"
title: "Notes on: Your agent didn't fail, it drifted. Detecting output and…"
raw: "your-agent-didn-t-fail-it-drifted-detecting-output-and"
url: "https://runvouch.com/blog/agent-drift-detection-output-size-duration"
created_at: "2026-12-24T16:02:44Z"
updated_at: "2026-12-24T16:02:44Z"
---

# Notes on: Your agent didn't fail, it drifted. Detecting output and…

- Source: [[your-agent-didn-t-fail-it-drifted-detecting-output-and]]
- Link: <https://runvouch.com/blog/agent-drift-detection-output-size-duration>

## What it says

RunVouch is a watchdog for unattended AI agents: a dead man's switch, a cost cap and an outcome check with a drift detector that compares every run against the last seven. The article argues that the worst agent failure is drift - a run that exits 0 and quietly produces something different from its recent history - and that the obvious mean and standard deviation approach misses it because the history is where the previous incidents live. The detector uses median absolute deviation of the last seven successful runs, with floors and known-mode rules to stay quiet, and names the numbers in the alert. Honest limit: it watches shape, not meaning, so an outcome check of one's own is still required.

## Claims drawn from this source

- **Drift is a run that completes but no longer resembles the runs before it.** The three shapes the author saw: collapse (a summariser prints 40 bytes instead of 40 KB after an upstream 403, exit 0), short circuit (a six-minute job finishes in 11 seconds after a prompt change, exit 0), and bloat (a 90-second job takes 25 minutes and triples output because a tool description changed). Exit code and 'it ran' look fine in all three; duration and output size are the two signals that move, and they are cheap to measure and hard to fake.
- **Mean and standard deviation miss agent drift.** With last seven sizes 41, 39, 42, 40, 38, 41 and 40 KB, mean 40.1 and stdev about 1.3, a 0.04 KB run is thirty deviations out and caught. But with one bad 2 KB run in the history, the mean drops to 34.7 and the stdev jumps to about 14, so the same 0.04 KB run is now 2.5 deviations out and inside the three-sigma band. One bad run in the history hides the next one.
- **Median absolute deviation resists heavy-tailed run histories.** The 2013 paper 'Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median' makes the same point; the NIST Engineering Statistics Handbook says extreme values do not distort MAD because it is based on ranks, giving a more stable spread estimate when the tails are heavy. Agent run histories always have heavy tails because the history is where previous incidents live.
- **The detector runs MAD twice after every successful run.** RunVouch computes MAD once for duration and once for output size, against the median of the previous seven successful runs, and flags DRIFT when a run sits more than four MADs from that median. Four is deliberately wide: a watchdog that pages at 3 AM needs to be more conservative than a journal, and Leys suggests 2.5 for research data.
- **Floors and known-mode rules keep the detector quiet.** The MAD is never allowed below 10 percent of the median (5 seconds for duration or 512 bytes for size), deviations under 25 percent of the median are ignored outright, jobs with a median under 30 seconds or under 2 KB are not checked, nothing fires until there is a history (at least four runs), a value reached at least twice in the last 25 runs is treated as a known mode (an incremental pass ~350s vs a full pass ~700s), and any value between the second lowest and second highest of the last 25 runs is accepted. The alert names the numbers: DRIFT nightly-report: output size 40 vs trailing median 40960 (MAD 4096).
- **Drift detection is independent of the agent and fails open.** The detector needs nothing but a history: wrap the command with rv agent nightly-report --cadence 24h and rv run ...; the client records start, end and size of what the command printed. With the Claude Code plugin or a claude -p run with JSON output, cost and tokens come along, so BUDGET_RUN sits next to DRIFT. The evidence file adds a third, independent check: if the file was not modified or is empty, NO_EVIDENCE fires regardless of the drift maths. Drift is an alert (Telegram, Slack, webhook), never a kill - only a crossed cost cap pauses the agent, and the brake is applied to the next rv run, never the current one; the client fails open if the watchdog is unreachable.
- **Drift detection watches shape, not meaning.** An agent that writes 40 KB of confident nonsense at the usual speed passes the detector. For that, an outcome check of one's own is needed: a schema, a test, a diff against yesterday. What the 7-run baseline buys is the morning after the first bad run, instead of the morning the file is finally opened.
