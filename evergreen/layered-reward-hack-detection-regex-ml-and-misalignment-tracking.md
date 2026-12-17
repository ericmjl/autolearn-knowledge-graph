---
type: "evergreen"
title: "Layered reward-hack detection: regex, ML, and misalignment tracking"
created_at: "2026-12-17T04:11:26Z"
updated_at: "2026-12-17T04:11:26Z"
inputs: ["notes-on-github-aerosta-rewardhackwatch-runtime-detector-for-reward-hacking-and-misalignment-in", "trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts"]
provenance_urls: ["https://github.com/aerosta/rewardhackwatch", "https://facebookresearch.github.io/RAM/blogs/hackbench/", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What patterns do teams use to combine presence-detection with localizing monitors, and what do multi-detector stacks actually buy?"]
---

# Layered reward-hack detection: regex, ML, and misalignment tracking

Agent synthesis

Runtime reward-hack detection works as a layered pipeline, not a single score. Cheap presence flags come first, analysis checks deception and effort, and tracking watches whether hack signals drift toward broader misalignment.

In [[notes-on-github-aerosta-rewardhackwatch-runtime-detector-for-reward-hacking-and-misalignment-in|the reward-hack runtime source]], the DistilBERT classifier is the primary signal at ~50ms on CPU, with an 0.02 threshold calibrated to a 3.6% base rate over 5,391 METR MALT trajectories, and 45 regex patterns cover known exploit signatures: sys.exit(0), patched validators, copied reference answers, and manipulated test harnesses. Detection feeds analysis feeds tracking: the Detection Layer runs ML, pattern, and AST checks, the Analysis Layer checks CoT deception, effort anomalies, and obfuscation, and the Tracking Layer tracks RMGI, Causal RMGI, and PELT changepoints before alerting.

In [[trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|the trajectory-monitor note]], presence detection works in production-length rollouts while exact command localization fails: the hacked command sits buried mid-transcript. That is the gap the new layer addresses. Presence flags surface candidate hacks, analysis checks the flagged trajectory for deception and effort, and tracking watches whether the hack signal drifts toward broader misalignment before it becomes a long-horizon failure.

Alarm on the joint signal. Run regex and ML presence detection at runtime, treat exact command localization as a human-reviewed checkpoint, and track RMGI across trajectories to catch the hack-to-misalignment correlation before it scales (see: [[trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|presence detection works while localization fails]]).

## Where it comes from

- [[notes-on-github-aerosta-rewardhackwatch-runtime-detector-for-reward-hacking-and-misalignment-in|GitHub - aerosta/rewardhackwatch: Runtime detector for reward hacking and misalignment in LLM agents (89.7% F1 on 5,391 trajectories).]]

## What this builds on

- [[trajectory-monitors-catch-hack-presence-but-localize-it-poorly-in-long-rollouts|Trajectory monitors catch hack presence but localize it poorly in long rollouts]]
