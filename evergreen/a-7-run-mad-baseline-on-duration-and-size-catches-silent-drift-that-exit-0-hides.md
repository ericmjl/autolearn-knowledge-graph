---
type: "evergreen"
title: "A 7-run MAD baseline on duration and size catches silent drift that exit 0 hides"
created_at: "2026-12-24T16:13:57Z"
updated_at: "2026-12-24T16:13:57Z"
inputs: ["notes-on-your-agent-didn-t-fail-it-drifted-detecting-output-and", "long-running-agents-should-abort-and-salvage-not-retry-past-the-50-horizon"]
provenance_urls: ["https://runvouch.com/blog/agent-drift-detection-output-size-duration", "https://jatinbansal.com/ai-engineering/long-horizon-reliability/", "https://arxiv.org/html/2603.29231v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How should a long-running agent detect drift and meltdown precursors before retrying, and what signals are reliable enough to gate an abort?"]
---

# A 7-run MAD baseline on duration and size catches silent drift that exit 0 hides

Agent synthesis

An agent that exits 0 can still drift, and the scheduler sees only the exit code and that the job ran. The two signals that move are the duration and the size of what the job produced. According to [[notes-on-your-agent-didn-t-fail-it-drifted-detecting-output-and|the RunVouch source]], three shapes recur: collapse (a summariser that prints 40 bytes instead of 40 KB after an upstream 403), short circuit (a six-minute job that finishes in 11 seconds after a prompt change), and bloat (a 90-second job that takes 25 minutes and triples its output after a tool description changed).

The mean and the standard deviation miss this drift. With one bad 2 KB run in the last seven, the mean drops to 34.7 and the standard deviation jumps to 14, and the next 0.04 KB collapse sits inside the three-sigma band. The detector computes median absolute deviation of the last seven successful runs, twice per run, once for duration and once for output size, and flags DRIFT when a run sits more than four MADs from the median. Floors and known-mode rules keep it quiet: the MAD never drops below 10 percent of the median, deviations under 25 percent of the median are ignored, jobs with a median under 30 seconds or under 2 KB are not checked, nothing fires until at least four runs exist, a value reached at least twice in the last 25 runs is a known mode, and any value between the second lowest and second highest of the last 25 runs is accepted. Agent histories are heavy-tailed by construction, where standard deviation misleads and MAD is the stable spread estimate.

According to [[long-running-agents-should-abort-and-salvage-not-retry-past-the-50-horizon|the long-running-agents note]], context drift dilutes critical turns, hallucination cascades turn a wrong fact into a corrupted premise, goal drift re-reads the task as adjacent, and meltdown ends the coherent-but-wrong phase. The abort checklist runs drift score over threshold, an independent audit that recent actions still serve the goal, compensable side effects accumulating, non-compensable side effects imminent, and wall-clock or budget breach. Detection fires after the run completes and says the shape changed; the abort policy decides what happens next. Retry does not recover drift because the retry re-runs in the same drifted context (see: [[long-running-agents-should-abort-and-salvage-not-retry-past-the-50-horizon|abort-and-salvage, not retry, once drift crosses threshold]]). Shape watches speed and size, not meaning: an agent that writes 40 KB of confident nonsense at the usual speed passes the detector, so an outcome check of one's own (a schema, a test, a diff against yesterday) carries the meaning layer. Run a 7-run MAD baseline on every scheduled agent, wire it to the abort policy, and keep a semantic check alongside it.

## Where it comes from

- [[notes-on-your-agent-didn-t-fail-it-drifted-detecting-output-and|Your agent didn't fail, it drifted. Detecting output and…]]

## What this builds on

- [[long-running-agents-should-abort-and-salvage-not-retry-past-the-50-horizon|Long-running agents should abort-and-salvage, not retry, past the 50% horizon]]
