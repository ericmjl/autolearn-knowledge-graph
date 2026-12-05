---
type: "source-note"
title: "Notes on: Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks"
raw: "claw-swe-bench-a-benchmark-for-evaluating-openclaw-style-agent-harnesses-on-coding-tasks"
url: "https://arxiv.org/html/2606.12344v2"
created_at: "2026-12-01T12:01:25Z"
updated_at: "2026-12-01T12:01:25Z"
created: "2026-12-01T12:01:25Z"
date: "2026-12-01"
---
- Archived full text: [[claw-swe-bench-a-benchmark-for-evaluating-openclaw-style-agent-harnesses-on-coding-tasks|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2606.12344v2>

## What it says

Claw-SWE-Bench is a unified benchmark for general-purpose agent harnesses on real-world GitHub issue-resolution tasks. It holds 350 SWE-bench instances (8 languages, 43 repos) with a shared adapter protocol that lets heterogeneous harnesses be compared under fixed task inputs, outer budgets, and test-based scoring. It also exposes a leakage channel in existing SWE-bench-Multilingual environments: removing the remote origin left local Git history beyond the base commit intact for non-Python repositories, so agents could use PR identifiers from task descriptions to locate repair commits and retrieve reference patches. After removing future commits, scores drop for every model tested (Opus 4.7 by 8.0 pp).

## Claims drawn from this source

- **The benchmark holds 350 instances across 43 repos and 8 language groups.** 350 real-world GitHub issue-resolution instances from SWE-bench-Multilingual and SWE-bench-Verified-Mini, spanning Java, Go, Rust, JavaScript/TypeScript, C/C++, Ruby, PHP, and Python across 43 repositories.
- **A full-adapter output contract (runner exports the patch from repo state) beats bare model-written diffs.** The bare adapter reaches only 19.3% resolved with 69.1% apply failures, while the full adapter cuts apply failures below 1.5% and raises resolved rate to 71.2% under GLM 5.1.
- **Harness choice swings Pass@1 by as much as 24.3 pp at fixed model.** Hermes Agent leads all three models (GLM 5.1 73.1%, Qwen 3.6-flash 62.8%, DeepSeek-V4.1-Flash 81.7%), while the largest gap on Qwen 3.6-flash reaches 24.3 pp (Hermes 62.8% vs GenericAgent 38.5%).
- **SWE-bench-Multilingual containers leak future commits to non-Python repos.** Image building cleaned future history only for Python repositories; for non-Python repositories, removing the remote origin left local history intact, letting agents use pull-request identifiers from task descriptions to locate repair commits and retrieve reference patches.
- **Future-commit cleanup lowers scores for every model, by up to 8.0 pp.** Fixing OpenClaw and comparing eight models before and after cleanup on 300 Multilingual instances: Opus 4.7 drops 8.0 pp, Kimi 2.6 by 5.0 pp, Qwen 3.6-flash by 2.0 pp; no model improved.
- **Lite-80 approximates full-350 at roughly a quarter of the cost.** The 80-instance subset (10 per language group with 2/3/3/2 difficulty-quartile quotas, covering 38 of 43 repos) matches full-350 mean Pass@1 within 0.02 pp on calibration data and within 1.70 pp with six held-out pairs, at 25.3% of full-350 cost.

## Entities mentioned

- [[Entities/Concept/pass-1|pass@1]] (Concept)
- [[Entities/Method/bare-adapter|bare adapter]] (Method)
- [[Entities/Method/full-adapter|full adapter]] (Method)
- [[Entities/Tool/genericagent|GenericAgent]] (Tool)
- [[Entities/Tool/glm-5.1|GLM-5.1]] (Tool)
- [[Entities/Tool/hermes|Hermes]] (Tool)
- [[Entities/Tool/openclaw|OpenClaw]] (Tool)
- [[Entities/Tool/opus-4.7|Opus 4.7]] (Tool)
- [[Entities/Tool/qwen-3.6-flash|Qwen 3.6-flash]] (Tool)
- [[Entities/Dataset/claw-swe-bench|Claw-SWE-Bench]] (Dataset)
- [[Entities/Dataset/lite-80|Lite-80]] (Dataset)
- [[Entities/Dataset/swe-bench-multilingual|SWE-bench Multilingual]] (Dataset)
