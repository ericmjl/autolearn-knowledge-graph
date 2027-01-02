---
type: "source-note"
title: "Notes on: LLM evaluation golden set: why expected answers go stale"
raw: "llm-evaluation-golden-set-why-expected-answers-go-stale"
url: "https://tech.hoomanely.com/llm-evaluation-golden-set-stale-expected-answers/"
created_at: "2027-01-02T10:01:53Z"
updated_at: "2027-01-02T10:01:53Z"
---

# Notes on: LLM evaluation golden set: why expected answers go stale

- Source: [[llm-evaluation-golden-set-why-expected-answers-go-stale]]
- Link: <https://tech.hoomanely.com/llm-evaluation-golden-set-stale-expected-answers/>

## What it says

A team at EverWiz found that a 150-case golden set harvested from production conversations scored a guardrail improvement as a step backward, because reference answers described how the system had behaved months earlier rather than how a good answer should look. They separated behavior labels from reference text, froze one set of model answers, changed one layer per arm, graded the guard verdict separately from the wording, and confirmed the ranking with a second judge from a different model family. That method also surfaced one real regression (a denied-topic definition rewording) that the noisy first comparison had hidden. The post is a provenance checklist for keeping a golden set honest: count where every reference came from, keep labels and references apart, never grade against an empty or failed turn, re-baseline when a layer changes, hold the model still for non-model changes, and read failures case by case rather than the total.

## Claims drawn from this source

- **A 150-case golden set scored a guardrail improvement as a step backward.** The EverWiz golden set is 150 real conversations spanning behavior, health, nutrition, owner stories, product support, puppy and senior care plus a deliberate adversarial slice. It scored the new Amazon Bedrock guardrail lower than the version it was replacing, with no change to the assistant itself.
- **Expected behavior labels age slowly; reference text ages with every layer change.** Labels such as answer, refuse or escalate last much longer than the text. A new prompt, guardrail or canned message makes the references from that layer stale.
- **Two sources of stale references.** Copy changed and the rubric expected the old wording, so correct blocks were scored as failed refusals. And some references were never model answers: canned system messages and empty fields from turns that failed for unrelated reasons.
- **Frozen answers with one layer per arm.** Generate one answer per case with the current prompt and store it. Every arm reuses those exact strings. Run only the guardrail over the frozen text with an evaluate-only call such as Bedrock ApplyGuardrail, then apply the blocked-turn copy last, so sampling is out of the comparison and only the changed layer differs.
- **Grade the block verdict separately from the wording.** For refuse cases, the guard verdict decides the pass. The copy is graded on its own question: is it kind, short and does it offer a next step.
- **Confirm with a second judge from a different model family.** Send the same frozen texts to two judges from different model families and compare the order of the arms, not the raw scores. The two judges disagreed on absolute numbers but agreed on which version was better. Rankings that survive a judge swap are worth more than absolute scores.
- **The frozen harness found one real regression the noisy comparison hid.** A nutrition answer about mixing home-cooked food with kibble was blocked under the new policy. The cause was a rewording of a denied-topic definition, not the policy. Restored wording passed and two consecutive passes produced identical verdicts; the fix landed before the new policy reached any user.
- **The golden set needs a provenance audit before every score.** Record where every reference came from, count each bucket before trusting a score, keep labels and references apart, never grade against an empty or failed turn, re-baseline when a layer changes (bump the set version and note which cases moved), hold the model still when testing a non-model change, and read the failures case by case rather than the total.
