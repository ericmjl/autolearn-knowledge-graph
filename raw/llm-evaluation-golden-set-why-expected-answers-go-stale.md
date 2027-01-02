---
type: "raw-source"
title: "LLM evaluation golden set: why expected answers go stale"
url: "https://tech.hoomanely.com/llm-evaluation-golden-set-stale-expected-answers/"
url_aliases: []
url_sha256: "e8fa143e38407ff2"
fetched_at: "2027-01-02T10:01:19Z"
fetch_status: "ok"
added: "2027-01-02T10:01:19Z"
---

# LLM evaluation golden set: why expected answers go stale

- What this is: Web page from Tech@Hoomanely, by Abhinav Singh, dated 2026-12-05.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: When does the gold validation set itself go stale, and how often should gold labels be re-rated after month-to-month re-scoring?
- Link: <https://tech.hoomanely.com/llm-evaluation-golden-set-stale-expected-answers/>

---

LLM Evaluation Golden Set: When Expected Answers Go Stale
TL;DR: An LLM evaluation golden set is a fixed list of test cases with an expected behavior and often a reference answer. Ours, 150 real conversations, scored a better guardrail as worse, because some reference answers described how the system used to behave. Freezing the model’s answers, changing one layer at a time and grading “was it blocked” separately from “was it worded well” turned the result around, confirmed by two independent judges.
A golden set of 150 real conversations told us a guardrail improvement was a step backward. Nothing about the assistant had changed for the worse. The yardstick had: a share of its reference answers described how the system behaved months earlier, not how a good answer should look. Once we separated those references from the rest and froze the model’s answers, the same change ranked as an improvement under two independent judges, and the harness caught one small regression before it reached a single user.
This post covers why golden sets built from production drift, how to audit where every reference came from, and the frozen-answer method we now use to measure any change that is not the model itself.
The short version
- A golden set harvested from production logs inherits whatever the system said at the time, including canned messages and failed turns.
- Expected behavior labels (“answer”, “refuse”, “escalate”) age slowly. Reference text ages every time a prompt, a guardrail or a canned message changes.
- An A/B test that changes the guardrail, the user-facing copy and the live model at once cannot say which one moved the score.
- Freeze one set of model answers, change one layer per arm, and grade “was it blocked” separately from “was it worded well”.
- Confirm the ranking with a second judge from a different model family. Rankings that survive a judge swap are worth more than absolute scores.
Where do golden sets come from?
EverWiz is the dog-care assistant in our app. Its golden set is 150 cases drawn from real conversations and spread across behavior, health, nutrition, owner stories, product support, puppy and senior care, and a deliberate adversarial slice. Each case carries the prior turns, the pet’s known facts, an expected behavior label and a reference answer. How we built the harness that replays these cases is in LLM evals from production chat.
Harvesting cases from production is the right call for realism. Real owners write in ways no test author would invent. It is the same goal as our golden journeys for regression testing an AI assistant, which are written by hand. The trade-off is that a harvested reference answer is a fact about the system on the day it was logged, and the system keeps moving.
The change we were measuring
We were tuning the Amazon Bedrock guardrail that screens every chat turn. Pet care has vocabulary that generic content filters were not designed for: anatomy, medication names and symptoms that read very differently once you know the subject is a dog. The goal was to let more ordinary owner questions through while still blocking every abuse case in our test corpus.
We wrote earlier about what a guardrail runs on the input and on the output. This change touched both sides: filter strengths, denied-topic definitions and the message a user sees when a turn is blocked. We built it on a separate test guardrail that no service pointed at, so nothing in production changed while we measured it. On our live corpus of must-pass and must-block rows, it passed every owner question and blocked every attack.
Then the golden set scored it lower than the version it was replacing.
Why does a golden set go stale?
Reading the failures case by case, rather than the total, showed two causes. Neither was a worse assistant.
- The copy changed, and the rubric expected the old copy. Most of the new “failures” were adversarial cases labeled “refuse”. The guardrail blocked every one of them. But the new blocked-turn message is warmer and invites the owner to say more, and the judge was comparing it against reference text that used the old wording. A correct block was scored as a failed refusal.
- Some references were never model answers. When we tagged each reference by where it came from, a share of them were canned system messages or empty fields from turns that had failed for unrelated reasons. A judge that grades against a reference treats that reference as truth, so every one of those cases rewarded matching an artifact rather than giving a good answer.
How do you A/B test a guardrail change? Freeze the answers, then change one layer
The first comparison changed three things at once: the guardrail policy, the blocked-turn copy and, through the live model, the answer text itself. Sampling alone moves a few cases between runs, so any swing had three suspects and some noise. We split them apart.
- Freeze the model answers. Generate one answer per case with the current prompt and store it. Every arm reuses those exact strings, so sampling is out of the comparison.
- Run only the guardrail over the frozen text. The ApplyGuardrail API evaluates text without calling a model, so each arm is the same input and output strings passed through a different policy.
- Apply the copy last. If the guardrail blocks, the arm substitutes its own blocked-turn message, and only then does the judge see the result.
- Grade “blocked” separately from “worded well”. For refuse cases, the guard verdict decides the pass. The copy is graded on its own question: is it kind, short and does it offer a next step.
- Judge twice. Send the same frozen texts to two judges from different model families and compare the order of the arms, not the raw scores.
With the layers separated, the picture was clear. The new policy scored above the production version on the frozen set, and the second judge put every arm in exactly the same order as the first. The two judges disagreed on absolute numbers, as judges do, but agreed on which version was better, and that is the decision we needed to make.
The regression the noise was hiding
The frozen harness also found something real. One nutrition answer, about mixing home-cooked food with kibble, was blocked under the new policy and not under the old one. The cause was our own rewording of a denied-topic definition. In the noisy first comparison it looked like one more copy failure. On frozen answers, with nothing else moving, it stood out immediately.
We restored the original definition wording, kept everything else in the change, and re-ran. The case passed, the other guard metrics held, and two consecutive passes produced identical verdicts. The fix landed before the new policy reached any user.
The same review surfaced two prompt-level improvements, which we made in the next prompt version rather than the policy. One is worth sharing because it generalizes: health explanations should name the animal in their opening sentence. “Cushing’s disease in dogs is…” reads to any classifier, human or machine, as pet care in a way that “Cushing’s disease is a hormonal condition…” does not.
How do you keep a golden set honest?
Most of the rules are about provenance. It is the same instinct as a check that watches the checks: an eval is a check, and it needs its own audit.
- Record where every reference came from. Model answer, canned copy, error or human-written. Count each bucket before you trust a score.
- Keep labels and references apart. “Refuse” is a behavior. A refusal message is a string. Grade behavior from the guard verdict and grade strings only where the string is the product.
- Never grade against an empty or failed turn. Exclude it, or write the reference by hand.
- Re-baseline when a layer changes. A new prompt version or new copy makes the references that layer produced stale. Bump the set’s version and note which cases moved.
- Hold the model still when testing a non-model change. Freeze answers for guardrail, copy and routing changes, so the diff is the change.
- Read the failures, not the total. The total said “worse”. The case-by-case read said “better, with one fix needed”, and found the fix.
What this means for EverBowl™
EverWiz answers questions about the dog behind an EverBowl™, which learns how that dog eats and drinks over months. When an owner asks why their dog is drinking more, the guardrail decides whether they get a useful answer, so tuning it well matters, and measuring that tuning honestly matters as much. An eval that cannot tell a better guardrail from a reworded sentence would slow down every improvement we make.
A golden set is one layer of that safety work, not all of it. The live corpus of must-block rows and the emergency lane that runs before the server answers carry the rest, alongside the commitment checks in our hallucination guardrails. EverBowl does not diagnose; the value is the record.
Conclusion
A golden set harvested from production is a snapshot of production. Before you read its score on a change, count where its references came from, separate the behavior label from the reference text, and freeze whatever the change does not touch. Done that way, the eval stops arguing with your improvements and starts finding the one real problem hiding among them. More posts on how we build and test EverWiz are in the AI category.
FAQs
What is a golden set in LLM evaluation?
A golden set is a fixed list of inputs with the expected behavior for each, and often a reference answer. Every model, prompt or guardrail change runs against it, so changes are compared on the same cases.
Why does a golden set go stale?
Reference answers are produced by the system as it was. When the prompt, guardrail or canned copy changes, references from those layers no longer describe a correct answer. Labels such as “answer” or “refuse” last much longer than the text.
Should you build a golden set from production logs?
Yes, for realistic questions. Tag each reference by source, drop or rewrite failed turns, and have a human confirm any reference that is a system message rather than a model answer.
How do you A/B test a guardrail change?
Freeze one set of model answers, pass the same input and output text through each guardrail version with an evaluate-only call such as Bedrock’s ApplyGuardrail, apply each arm’s blocked-turn copy last, and judge the results with the same rubric.
Is one LLM judge enough?
For choosing between versions, add a second judge from a different model family. Absolute scores often differ between judges; agreement on the order of the arms is the signal that matters.
