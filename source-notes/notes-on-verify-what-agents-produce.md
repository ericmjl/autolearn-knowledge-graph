---
type: "source-note"
title: "Notes on: Verify what agents produce"
raw: "verify-what-agents-produce"
url: "https://about.gitlab.com/ai-native-playbook/topics/governing-and-scaling/verify-what-agents-produce/"
created_at: "2026-12-25T04:02:16Z"
updated_at: "2026-12-25T04:02:16Z"
---

# Notes on: Verify what agents produce

- Source: [[verify-what-agents-produce]]
- Link: <https://about.gitlab.com/ai-native-playbook/topics/governing-and-scaling/verify-what-agents-produce/>

## What it says

GitLab's AI-native playbook argues that when agents generate more than people can read, verification must become a layered system rather than one review at merge time: deterministic checks near authoring, small changes, acceptance criteria defined up front, independent review, and risk-tiered review depth, with a ceiling on review iterations. It also covers the tension between agent-written tests and the classic test pyramid, and a production CI verification pipeline with parallel specialized reviewers, retries, telemetry, and human break-glass overrides.

## Claims drawn from this source

- **Verification must be a layered system, not one merge-time gate.** AI makes code cheaper to produce but does not make software cheaper to own; the response is deterministic checks, agent reasoning, and selective human judgment, each doing the part it is best at.
- **Objective checks should run as close to authoring as possible.** Anything checkable by a fixed rule, formatting, type errors, dependency policy, many security and correctness issues, belongs in the editor, not re-discovered at review.
- **Define acceptance criteria and tests before implementation.** The question shifts from 'does this code look reasonable?' to 'does it satisfy the behavior we defined?'; the first spec separates good from bad loosely, and tightening it is the iteration.
- **Ask what the agent verified against.** Agents sometimes build functionality to support the tests instead of testing the functionality you want, so write the requirements and test plan first; when an agent reports tests pass, ask what it checked against and who decided what correct means.
- **Independence breaks shared-assumption review.** A review agent that shares the author's assumptions tends to find the same things plausible and miss the same edge cases; a separate model or separate session with no access to the author's reasoning evaluates the result the way an unfamiliar senior engineer would.
- **Cap review iterations and pass early findings forward.** Without original review context, models find something new each time: one merge request run through an agent 10 times produced 10 different sets of findings; a fixed number of iterations with the merge request marked reviewed avoids the loop, and long AI-written comments cost tokens to write and more to read.
- **Separate context-gap failures from capability-limit failures.** When a check fails, fold context and guardrail fixes back in right away if the agent is missing something, but set capability gaps aside for revisit as models improve and keep a human checkpoint in the meantime.
- **Err toward a cylinder test shape as agent effort cheapens.** Agents are weak at structure so fewer unit tests may hold, but work still shrinks into small units, and end-to-end tests cost much less because agent effort is cheaper than human effort; agents that write slow tests well but fast tests poorly stall the verify loop.
