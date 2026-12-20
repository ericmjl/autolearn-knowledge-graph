---
type: "raw-source"
title: "The Golden Dataset Decay Problem: When Your Eval Set Becomes a Liability - TianPan.co"
url: "https://tianpan.co/blog/2026/04/20/golden-dataset-decay-eval-liability"
url_aliases: []
url_sha256: "925188d6ab70cbac"
fetched_at: "2026-12-20T16:02:38Z"
fetch_status: "ok"
added: "2026-12-20T16:02:38Z"
---

# The Golden Dataset Decay Problem: When Your Eval Set Becomes a Liability - TianPan.co

- What this is: Web page from Tianpan_Co, by Tian Pan, dated 2026-04-20.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: When a golden set decays across a re-chunk, does that mean the model's scores are invalid too, and how do you re-score?
- Link: <https://tianpan.co/blog/2026/04/20/golden-dataset-decay-eval-liability>

---

Most teams treat their golden eval set like a constitution — permanent, authoritative, and expensive to touch. They spend weeks curating examples, getting domain experts to label them, and wiring them into CI. Then they move on.
Six months later, the eval suite reports 87% pass rate while users are complaining about broken outputs. The evals haven't regressed — they've decayed. The dataset still measures what mattered in October. It just no longer measures what matters now.
This is the golden dataset decay problem, and it's more common than most teams admit.
Eval sets don't fail dramatically. They erode quietly through three overlapping mechanisms.
Prompt leakage is the most insidious. Every time you debug a failure using an eval example — tweaking prompts, adjusting system messages, tuning retrieval parameters — you're implicitly optimizing toward that example. No one intends to overfit the eval. But when a team iterates on the same 200-case golden set for six months, those cases stop being blind test cases. The prompt is shaped around them. The model configuration is tuned against them. At some point, your eval is measuring how well you've memorized your own test suite.
Cherry-picked composition compounds this over time. When an engineer adds a new example to the eval set, they typically grab one that's representative of a recent failure. That's sensible. But "representative of recent failures" skews toward cases the team already understands well — the ones that fit the current mental model of what the system should do. The genuinely hard long-tail cases, the ambiguous queries where even experts disagree, the inputs that arrive in production but don't match any known pattern — these rarely make it into the golden set because they're uncomfortable to label and hard to agree on.
Label schema ossification is the third mechanism. When you built your eval set, you defined what "correct" meant based on your understanding of the task at that time. Your labeling guidelines said: a good response is concise, cites sources, and answers the literal question asked. A year later, your users want the system to ask clarifying questions before answering, because you've learned that literal interpretation causes expensive mistakes. The label schema hasn't caught up. Your evals still reward the old behavior. Your pass rate looks fine because the system is doing exactly what the old rubric said.
Together, these mechanisms create a dataset that measures a distribution you've already solved, rather than the distribution your system encounters today.
The first challenge is knowing when your eval set has drifted from production. A few signals reliably surface this.
Score ceiling creep is the earliest warning. When your pass rate climbs steadily toward 90%+ without any corresponding improvement in user outcomes or production metrics, you've likely saturated the eval. The benchmark can no longer distinguish between your system getting better and your team getting better at gaming the eval. Public benchmarks exhibit the same pattern — frontier models now exceed 90% on HumanEval and GSM8K, which is why those benchmarks have stopped being useful for comparing top-tier systems.
Embedding distribution divergence is more rigorous. Embed your golden eval examples and embed a random sample of recent production queries. Compute Jensen-Shannon divergence or just plot the clusters. If the two distributions have diverged significantly — if production queries form clusters not represented in your golden set — your eval is testing the wrong inputs. This check can be automated as part of your monitoring pipeline, running weekly against a rolling production sample.
Judge calibration drift applies when you use LLM-as-judge scoring. Periodically take 50 cases from your eval set and have a domain expert re-score them manually. Compare to the LLM judge's scores. If agreement has dropped below ~80%, either your judge has drifted (often caused by model updates on the judge model) or the scoring criteria embedded in the judge's prompt no longer match expert intuition. Either way, you need to recalibrate.
Failure mode coverage gaps are the most actionable signal. When engineers investigate production failures, they should tag each failure by root cause. Track whether each root cause type is represented in the eval set. If a category of failure appears repeatedly in production but has zero eval coverage, your golden set has a systematic blind spot. This usually indicates that the failures are in the long tail — cases that felt too edge-case to add to the eval set when you built it.
The goal isn't to rebuild your eval set every quarter. That's too expensive and destroys continuity. The goal is to maintain a dataset that degrades gracefully — one where you can identify staleness, rotate in fresh examples, and decontaminate without starting from scratch.
Expiry tagging is the cheapest intervention. When you add an example to the golden set, tag it with a creation date and an expiry date — typically 90 days. Before expiry, a reviewer re-validates the example: is the label still correct under current labeling guidelines? Is this case still representative of a production scenario? Examples that fail re-validation get updated or retired. This doesn't eliminate all decay, but it forces periodic contact with the dataset rather than letting it fossilize.
Production sampling pipelines address the cherry-picking problem at the source. Instead of waiting for engineers to manually add examples, build a pipeline that regularly pulls random samples from production traffic, runs them through your LLM-as-judge, and flags cases where the judge disagrees with itself (low confidence, mixed scores on re-runs). These high-uncertainty production examples are the most valuable additions to your eval set — they represent the cases your current system doesn't handle cleanly, and they come from the actual distribution rather than the mental model of your team.
Contamination checks prevent prompt leakage from corrupting scores. Before every significant prompt change, run an overlap check: compute embedding similarity between the modified prompt and each example in the eval set. Examples with high similarity scores should be flagged for review, because they may be cases your prompt was implicitly tuned against. A stricter version of this check is a "continuation test" — ask the model to complete the beginning of an eval query. If it completes it accurately, the example may have leaked into fine-tuning data or prompt construction.
Versioned eval splits borrow a practice from traditional ML. Maintain a fixed holdout split that you never touch for iteration — only for final evaluation. Use a rotation pool for day-to-day development. Periodically promote examples from production sampling into the rotation pool, and refresh the holdout from the pool on a scheduled cadence. This mirrors train/validation/test discipline, applied to eval set management rather than model training.
Rather than running eval set maintenance on a fixed schedule, it's more reliable to run it in response to specific triggers. Scheduled maintenance tends to get deprioritized. Trigger-based maintenance happens when it matters.
Rebuild or significantly rotate your eval set when any of these conditions hit:
Your system prompt, model, or major retrieval configuration changes. These are inflection points where the old eval set is measuring a system that no longer exists.
Production failure rate rises more than 10-15% without a corresponding change in your eval pass rate. The gap between those two numbers is the signal that your eval has stopped tracking what users experience.
Embedding divergence between your golden set and recent production traffic crosses a threshold you've set during a period when you knew the eval was healthy. That baseline gives you a reference point for how much drift is normal versus alarming.
Your team ships a feature that opens a new query surface or user persona. New user populations bring different input distributions. Your existing golden set won't cover them.
Each trigger should initiate a structured response: sample production data, check coverage gaps, retire stale examples, add new ones, re-run calibration. The process takes a few days, not weeks.
A practical eval maintenance system for a mid-size team looks like this:
A core golden set of 200-400 examples, tagged with creation dates and expiry markers. A production sampling job that runs daily, pulls 50 random queries, scores them with the LLM judge, and writes uncertain cases to a review queue. A weekly script that checks embedding divergence between the golden set and the previous week's production sample, alerting if divergence crosses threshold. A monthly review session where two engineers spend two hours processing the review queue — retiring expired examples, promoting high-value production examples, and updating labeling guidelines to reflect any schema changes.
That's four lightweight processes. Together, they prevent the silent rot that turns a valuable eval suite into a compliance theater.
The fundamental issue is that eval sets are treated as infrastructure rather than as living artifacts. Infrastructure is built once and maintained reactively. Living artifacts require active stewardship — regular attention to whether they still represent what they claim to represent.
A golden dataset that was carefully constructed nine months ago is not, by default, a good golden dataset today. It's a record of what your team understood about the problem nine months ago. Whether it's still useful depends on how much the problem, the users, and the system have changed since then.
Most teams discover this only when the eval suite gives them a green light while production is on fire. By then, the gap between eval reality and production reality has been widening for months. The fix isn't just adding more examples — it's building the cadence and tooling that keeps the gap from opening in the first place.
Eval debt compounds quietly. The teams that stay ahead of it are the ones who treat "does this eval still measure what we think it measures?" as an engineering question with a rigorous answer, not a rhetorical one answered with a shrug.
For members
The rest is for members.
Members get the rest — the frameworks, decisions, and reasoning behind every idea I publish in public.
Complete essays, including the parts I keep off the public archive
Working frameworks with the trade-offs spelled out
