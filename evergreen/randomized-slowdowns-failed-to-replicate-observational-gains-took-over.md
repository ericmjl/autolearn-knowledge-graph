---
type: "evergreen"
title: "Randomized slowdowns failed to replicate; observational gains took over"
created_at: "2026-12-12T16:12:54Z"
updated_at: "2026-12-12T16:12:54Z"
inputs: ["notes-on-do-coding-agents-make-developers-faster-the-trials-metaroles", "ai-helps-juniors-on-familiar-work-slows-experienced-engineers", "surveys-overstate-ai-productivity-because-they-measure-speed-not-value"]
provenance_urls: ["https://metaroles.ai/posts/coding-agents-developer-productivity", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876", "https://metr.org/blog/2026-05-11-ai-usage-survey/"]
refutation_status: "untested"
answers_questions: ["Do the junior-versus-experienced AI productivity findings replicate on current frontier models, and does the perception-gap (expecting speedup while losing time) shrink or invert?"]
---

# Randomized slowdowns failed to replicate; observational gains took over

Agent synthesis

The randomized AI productivity slowdown broke under re-testing, leaving observational production gains as the only uplift signal left standing. METR's early-2025 trial found experienced developers 19% slower with AI while expecting 24% faster, and that finding still anchors how the field reads evidence. [[notes-on-do-coding-agents-make-developers-faster-the-trials-metaroles|The MetaRoles trial review]] shows the follow-up collapsing: developers refused the no-AI arm, 30% to 50% held back tasks they did not want to run without AI, and time records turned unreliable for people running several agents at once. The raw estimates (-18% for returning developers, -4% for new ones) carry confidence intervals that include zero, so the honest reading is that no randomized uplift verdict survives. Production studies filled the gap. Microsoft researchers found adopters of Claude Code and GitHub Copilot CLI merged 24.0% more pull requests per engineer per day against a synthetic control, and three employers pooled over 4,867 developers reported 26.08% more weekly completed tasks. Both numbers are self-selected and both use proxies that miss quality cost, so they measure reported productivity, not verified speedup. METR's task-substitution problem adds the measurement trap: on the old mix of tasks a speedup understates value, on the new mix it overstates it. The junior-versus-experienced asymmetry in [[ai-helps-juniors-on-familiar-work-slows-experienced-engineers|the sampled slowdown note]] survives in the RCT arm, where mostly junior engineers scored 17% lower on a quiz after AI assistance, yet it is now impossible to test that asymmetry in a randomized way. [[surveys-overstate-ai-productivity-because-they-measure-speed-not-value|The speed-not-value survey note]] names the same gap on the surveys side. Treat every production gain as a self-selected ratio that must carry its denominator, placebo test and missing quality cost beside it, and stop quoting a randomized uplift verdict that no live control can reproduce.

## Where it comes from

- [[notes-on-do-coding-agents-make-developers-faster-the-trials-metaroles|Do Coding Agents Make Developers Faster? The Trials | MetaRoles]]

## What this builds on

- [[ai-helps-juniors-on-familiar-work-slows-experienced-engineers|AI helps juniors on familiar work, slows experienced engineers]]
- [[surveys-overstate-ai-productivity-because-they-measure-speed-not-value|Surveys overstate AI productivity because they measure speed, not value]]
