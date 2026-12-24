---
type: "source-note"
title: "Notes on: Approval Fatigue in AI Agents and How to Test for It"
raw: "approval-fatigue-in-ai-agents-and-how-to-test-for-it"
url: "https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates"
created_at: "2026-12-24T06:02:30Z"
updated_at: "2026-12-24T06:02:30Z"
---

# Notes on: Approval Fatigue in AI Agents and How to Test for It

- Source: [[approval-fatigue-in-ai-agents-and-how-to-test-for-it]]
- Link: <https://jeremycleland.com/blog/approval-fatigue-ai-agent-action-gates>

## What it says

Jeremy Cleland argues that an AI agent approval gate only works as oversight when a human approves an action with bounded scope, visible evidence and blast radius, a payload-and-revision-bound approval, and fresh post-execution verification. Approval fatigue is the failure mode where the gate stops separating safe from unsafe actions: high approval rates hide missed exceptions, and neither training nor instructions fix automation bias. The article maps published evidence (Anthropic's ~93% approval telemetry, clinical alert fatigue, DORA's approval-process null result) and a concrete test: name what the gate measures per action type and what the human owns.

## Claims drawn from this source

- **Approval fatigue: the same approval rate hides missed exceptions.** Two hypothetical review sessions with 95 valid and 5 refused requests each produce identical approval rates, yet one catches all five exceptions and the other catches none; a dashboard dividing approvals by prompts cannot distinguish them.
- **High approval rates coexist with inattention.** Anthropic reports that users approved roughly 93% of permission prompts, that approval fatigue showed up within weeks, and that experienced users auto-approve roughly twice as often as new users.
- **Automation bias persists despite training and instructions.** Parasuraman and Manzey found complacency under multi-task load in naive and expert participants that cannot be overcome with simple practice, and automation bias that cannot be prevented by training or instructions; Goddard et al pooled four healthcare studies and found erroneous decision-support advice raised incorrect-decision risk by 26% (risk ratio 1.26, 95% CI 1.11 to 1.44).
- **Override rates are high, and most overrides are appropriate.** A 2020 systematic review of 23 studies found average alert override rates of 46.2 to 96.2 percent, with 29.4 to 100 percent of overrides judged appropriate; clinicians became less likely to accept alerts as they received more of them.
- **Approval gates wrap around the same fatigue budget as pages.** Google's SRE monitoring chapter states that every page should be actionable and that people second-guess, skim, or ignore incoming alerts when pages arrive too often, with the author unable to react with urgency more than a few times a day before fatiguing.
- **Formal approval processes do not reduce change failure rates.** DORA's 2019 Accelerate report found no evidence that a more formal approval process lowers change failure rates; respondents whose organizations required approval from an external body were 2.6 times more likely to be low performers.
- **The operating-system sandbox, not the prompt, is the mitigation.** Anthropic's response to its 93% approval rate was to enforce boundaries with an OS sandbox, cutting permission prompts by 84 percent in internal usage; Microsoft guidance suggests graduating consistently approved triggers to autonomous after two to four weeks in review mode.
- **Auto-mode classifiers are one layer, not a substitute.** Anthropic's Claude Code auto mode blocked 0.4 percent of benign actions while missing 17 percent of a set of 52 real overeager actions, and the containment post describes the classifier as one layer of defense inside a sandbox, not a substitute for one.
- **Approval should bind to the exact payload and state revision.** OpenAI's Agents SDK documentation notes that a paused run can be serialized and resumed but that loading the state does not authenticate the snapshot or the person submitting it, so the application must authenticate reviewers and validate decisions against stored pending items.
