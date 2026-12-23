---
type: "evergreen"
title: "End-to-end red-team injection quantifies async monitoring's false-negative gap"
created_at: "2026-12-23T13:10:57Z"
updated_at: "2026-12-23T13:10:57Z"
inputs: ["notes-on-independent-assessment-of-anthropic-s-agent-control-and-monitoring-systems", "trajectory-level-evals-expose-the-misalignment-task-success-hides"]
provenance_urls: ["https://metr.org/blog/2026-12-22-anthropic-control-assessment/", "https://arxiv.org/html/2512.20798v1", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment/"]
refutation_status: "untested"
answers_questions: ["How can false negatives on open-ended interaction monitoring be quantified, given monitors can't cover traffic they cannot see?"]
---

# End-to-end red-team injection quantifies async monitoring's false-negative gap

Agent synthesis

Async monitoring cannot quantify its own false-negative gap without injecting attacks into the production pipeline, and METR's end-to-end red-team turns that gap into numbers rather than an assumption. In [[notes-on-independent-assessment-of-anthropic-s-agent-control-and-monitoring-systems|the METR assessment]], roughly 900 attacks (1,642 injections) were injected into Anthropic's production async pipeline: round-1 trajectories crossed both blocking classifiers 85% of the time, only 2% were shown to human reviewers, none were flagged concerning, and 94% of stage-1-flagged attacks were dropped in the batching and summarization stages. Five of 781 sloppy round-2 attacks reached reviewers, each also blocked by blocking classifiers.

The instrument is the denominator. An async monitor selects what reviewers see, so the fraction flagged is not the fraction detected: in the METR assessment, only 34 of 568 stage-1-flagged attacks reached reviewers and 5 of those were flagged concerning. That gap is the same blind spot [[trajectory-level-evals-expose-the-misalignment-task-success-hides|trajectory-level monitoring]] names at design time, where monitors stop being able to see. METR's injection quantifies it for the pipeline: the funnel from stage-1 flag to human-reviewer action reads near zero for well-executed attacks.

The practical rule: measure the monitor's funnel before trusting its reports. Publish the blocked, flagged, and reviewed rates from injected attacks, treat the async pipeline as an instrument with a measurable miss rate (see: [[notes-on-independent-assessment-of-anthropic-s-agent-control-and-monitoring-systems|false-negative rates are measurable, not assumed]]), and never rely on a monitoring claim that has not been tested against injected sabotage.

## Where it comes from

- [[notes-on-independent-assessment-of-anthropic-s-agent-control-and-monitoring-systems|Independent Assessment of Anthropic’s Agent Control and Monitoring Systems]]

## What this builds on

- [[trajectory-level-evals-expose-the-misalignment-task-success-hides|Trajectory-level evals and production monitoring expose what task success hides]]
