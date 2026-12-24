---
type: "source-note"
title: "Notes on: Handling Flaky Tests at Scale: Auto Detection & Suppression"
raw: "handling-flaky-tests-at-scale-auto-detection-suppression"
url: "https://slack.engineering/handling-flaky-tests-at-scale-auto-detection-suppression/"
created_at: "2026-12-24T08:02:30Z"
updated_at: "2026-12-24T08:02:30Z"
---

# Notes on: Handling Flaky Tests at Scale: Auto Detection & Suppression

- Source: [[handling-flaky-tests-at-scale-auto-detection-suppression]]
- Link: <https://slack.engineering/handling-flaky-tests-at-scale-auto-detection-suppression/>

## What it says

Slack's Mobile DevXp team automated flaky-test handling at scale after manual triage cost about 28 minutes per failure and the main branch hovered at a 20% pass rate. A first approach that filtered out flaky-test results by flakiness threshold (failed runs over the last 50 runs) lifted PR stability from 71% to 88% and main from 61% to 90% but was rolled back because failing tests leaked into the main branch and broke developer trust. The winning approach suppresses execution instead: detect failures, exclude backend/API failures and infra crashes, map tests to owner teams, auto-create a Jira ticket, auto-approve and merge a PR that disables the test, and send weekly alerts. Main-branch stability rose from 19.82% to 96%, test-job failure dropped from 56.76% to 3.85%, and 553 hours of triage were saved across 693 Android and 492 iOS suppression PRs. The next phase reruns quarantined tests weekly to re-enable tests that become stable.

## Claims drawn from this source

- **Manual triage of flaky tests cost about 28 minutes per failure.** A survey of developers and DevXp triage members showed each test failure takes about 28 minutes to manually triage, and developers want to merge their own PR rather than investigate an unrelated flake (bystander effect).
- **The first flakiness approach filtered results and was rolled back.** The first system removed flaky tests from results after a threshold (failed runs / N runs over the last 50) and marked the job green, lifting PR stability from 71% to 88% and main from 61% to 90%. It was rolled back because a test failing in main still passed once enough history accumulated, and new tests were classified flaky until they had history.
- **Flaky tests split into independent and systemic types.** Independent flaky tests fail regardless of isolation and reproduce in isolation; systemic flaky tests only fail within the full test set due to shared state or CI environment differences and are harder to detect and debug.
- **The winning approach suppresses execution, not results.** Detection lists failed and flaky-failing tests while excluding backend/API failures, crashes, and infra incidents; suppression then creates a Jira ticket, a branch with the test disabled (renamed for iOS, @Ignore for Android), and an auto-approved PR.
- **Tests are mapped to owner teams for triage.** A test ownership mapping routes each disabled test to its feature team, creates the matching Jira ticket, and attaches failure details to the ticket; specific tests can be excluded so a team can opt out.
- **Auto-detection and suppression reached 96% main-branch stability.** Main-branch stability rose from 19.82% on July 27, 2020 to 96% on Feb 22, 2021, while test job failures dropped from 56.76% to 3.85% and 553 hours of manual triage time were saved across 693 Android and 492 iOS suppression PRs.
- **Suppressed tests are quarantined for regular rerun and re-enablement.** The follow-up phase reruns suppressed tests regularly in quarantine, sends real-time suppression notifications to feature teams, and auto-re-enables tests that stop being flaky so the feature can be re-enabled without manual recreation.
