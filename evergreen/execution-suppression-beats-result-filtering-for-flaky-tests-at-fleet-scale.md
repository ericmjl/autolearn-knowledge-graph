---
type: "evergreen"
title: "Execution suppression beats result filtering for flaky tests at fleet scale"
created_at: "2026-12-24T08:13:15Z"
updated_at: "2026-12-24T08:13:15Z"
inputs: ["notes-on-handling-flaky-tests-at-scale-auto-detection-suppression", "flaky-test-substrate-poisons-agent-loops-quarantine-and-attribution-precede-the-loop"]
provenance_urls: ["https://slack.engineering/handling-flaky-tests-at-scale-auto-detection-suppression/", "https://tianpan.co/blog/2026-07-02-flaky-tests-poison-agent-loops", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["How do fleets compute flakiness scores and attribution records automatically, without manual reruns?"]
---

# Execution suppression beats result filtering for flaky tests at fleet scale

Agent synthesis

Execution suppression beats result filtering for flaky tests at fleet scale: the flakiness signal belongs in the detection pipeline, where a fleet can contain a flake before the build fails, instead of being filtered out of the test result after the failure fires.

In [[notes-on-handling-flaky-tests-at-scale-auto-detection-suppression|the Slack DevXp source]], the pre-automation main branch hovered at a 20% pass rate, with manual triage at 28 minutes per failure and developers ignoring unrelated red Xs. A threshold-based filter on the last 50 runs scored PR stability up from 71% to 88% and main from 61% to 90%, then rolled back: new tests entered with no history and were classified flaky, a broken new test leaked into the main branch, and the team lost the ability to know when a test changed state. Hiding a failure is not fixing it.

The replacement suppresses execution, not output: detection excludes backend/API failures, crashes and infrastructure incidents, a test-ownership map routes each failing test to its feature team, and an auto-created Jira ticket plus an auto-approved PR renames the test (iOS) or marks it @Ignore (Android) before merge. Main-branch stability rose from 19.82% to 96% and test-job failures fell from 56.76% to 3.85%, saving 553 hours of triage across 693 Android and 492 iOS suppression PRs, with a quarantine-rerun phase to re-enable tests that fall back to stable.

The discipline in [[flaky-test-substrate-poisons-agent-loops-quarantine-and-attribution-precede-the-loop|the flaky-substrate note]] is that quarantine and attribution precede the loop, because an agent with no tribal context takes a red X as ground truth. The attribution record the agent would get from a retry is produced by the detection pass before any merge gate decides, and the execution pipeline owns that decision, not the result filter. The rollback is the guardrail: suppression must not hide a real failure.

Give the pipeline the authority to suppress, not the agent: wire quarantine and attribution into the detector, let quarantine reruns trigger re-enablement, and keep the agent's view clean (see: [[flaky-test-substrate-poisons-agent-loops-quarantine-and-attribution-precede-the-loop|flaky test substrate poisons agent loops; quarantine and attribution precede the loop]]).

## Where it comes from

- [[notes-on-handling-flaky-tests-at-scale-auto-detection-suppression|Handling Flaky Tests at Scale: Auto Detection & Suppression]]

## What this builds on

- [[flaky-test-substrate-poisons-agent-loops-quarantine-and-attribution-precede-the-loop|Flaky test substrate poisons agent loops; quarantine and attribution precede the loop]]
