---
type: "raw-source"
title: "Your Eval Set Is a Frozen Photograph of Traffic Your Users Already Left - TianPan.co"
url: "https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph"
url_aliases: []
url_sha256: "cc38cad143ebc4c9"
fetched_at: "2026-12-18T13:01:08Z"
fetch_status: "ok"
added: "2026-12-18T13:01:08Z"
---

# Your Eval Set Is a Frozen Photograph of Traffic Your Users Already Left - TianPan.co

- What this is: Web page from Tianpan_Co, by Tian Pan, dated 2026-05-17.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: When does a sealed holdout eval suite go stale relative to production traffic?
- Link: <https://tianpan.co/blog/2026-05-17-eval-set-staleness-frozen-photograph>

---

You shipped a model upgrade. The eval suite went from 87% to 91%. The release notes wrote themselves, leadership clapped, and then the dashboards that actually matter — user satisfaction, escalation rate, thumbs-down ratio — did nothing. Flat. Maybe slightly worse.
This is one of the most disorienting failure modes in AI engineering, because nothing is broken. The eval ran correctly. The numbers are real. The model genuinely improved on the 600 examples you tested it against. The problem is that those 600 examples are a photograph of traffic from the week you built the suite, and your users have spent the months since then walking out of frame.
An eval set is not a measurement of quality. It is a measurement of quality on a specific distribution of inputs. When you quote a benchmark number without quoting the distribution it was computed over, you are doing the equivalent of reporting a temperature without saying where the thermometer was. The number is precise and the number is useless, and the gap between those two facts is where weeks of engineering effort quietly disappear.
When you assemble an eval set, you sample from whatever your users were doing at that moment. You curate it, label it, freeze it, and check it into the repo. From that point on it is a static artifact. It does not change.
Your users do not extend the same courtesy. Production traffic is a moving river, and it moves in at least three distinct ways.
It moves because users discover new use cases. You built a support agent for password resets and billing questions. Six weeks in, people are pasting entire error logs into it and asking it to diagnose integrations. Nobody asked permission. The traffic mix shifted under you, and your eval set still thinks the job is password resets.
It moves because users abandon old patterns. The query type that made up 30% of your eval set might be 4% of live traffic now, because you shipped a UI change that handles it without the model, or because a competitor trained users to phrase things differently. Your eval is still spending 30% of its weight grading a question almost nobody asks.
It moves because users probe the edges adversarially. Not always maliciously — often just curiously. They find the phrasings that confuse the model and, because confusion is interesting, they keep doing it. The hard cases in production compound over time. The hard cases in your eval set were fixed in amber the day you wrote them.
A benchmark gain, then, measures progress on a distribution your users have already left. It is a real gain. It is just a gain in a place nobody is standing anymore.
The most dangerous version of this is silent. There is no alarm, no failed CI check, no red number. The eval suite is passing. It passes more emphatically than it used to. That green checkmark is doing active harm, because it is the thing leadership looks at to decide whether the AI feature is healthy.
Consider the arithmetic. Suppose your eval set was 85% representative of production traffic when you built it. Each month, drift erodes that — new use cases, retired patterns, shifted phrasing — by a few percentage points. After two quarters, maybe 55% of your eval still reflects what users actually send. Your 91% score is now 91% on a little over half of reality, and a coin flip on the rest.
Meanwhile the half of production your eval no longer covers is exactly the half that is growing, because growth is what made it diverge in the first place. The eval is brightest precisely where the action is thinnest. Teams have reported models that looked fine on static suites while quietly accumulating subtly degraded answers, slow retrieval decay, and edge-case hallucinations — all of it invisible in the aggregate because the aggregate was computed over stale inputs.
You do not get a warning for this. You get a series of normal-looking weekly eval reports and a slow, unattributable decline in the metrics that come from actual humans. By the time someone connects the two, the eval suite has lost credibility, and rebuilding trust in a number is much harder than rebuilding the number.
The survivorship trap: your eval over-represents solved problems
There is a second, subtler distortion, and it is a form of survivorship bias.
When you build an eval set, you tend to populate it with queries you can confidently label. You need a ground-truth answer to score against, so you gravitate toward questions with clean, checkable answers — which are disproportionately the questions the current model already handles well. The genuinely hard, ambiguous, where-even-is-the-answer queries are harder to label, so they get under-sampled or quietly dropped.
The result is an eval set skewed toward solved problems. It is the machine-learning equivalent of studying returning bombers to decide where to add armor: you are looking at the planes that made it back. The queries that "made it back" into your eval are the ones that were tractable enough to label. The ones that crashed — the messy, novel, genuinely confusing inputs — never entered the dataset, so the eval cannot see them.
This makes new model versions look better than they are in a specific way. A model upgrade improves most on inputs that were already near the decision boundary — borderline cases nudged to correct. Your eval is full of those, because borderline-but-labelable is exactly its sweet spot. So the upgrade posts a healthy delta. But the inputs your users find painful are the ones well past the boundary, deep in the region your eval never sampled. The model may not have improved there at all. The benchmark cannot tell you, because the benchmark never looked.
Survivorship bias plus distribution drift is a compounding error. One says you are testing the wrong inputs; the other says even within the right inputs you over-weight the easy ones. Together they can produce an eval that is enthusiastically, confidently wrong.
The fix is not a better one-time eval set. Any static set, however carefully built, starts decaying the moment you freeze it. The fix is to treat the eval set as a living artifact that tracks the river instead of the photograph.
Concretely, that means sampling live production traffic into the eval set on a recurring schedule. Pick a cadence — weekly or biweekly is reasonable for most products — and on each cycle pull a fresh sample of real user inputs. Common practice is to randomly sample a small slice of production, on the order of 1–5% per endpoint, and stratify it so rare-but-important query paths are weighted up rather than drowned out by the high-volume head.
A few things make this work in practice rather than in theory:
Stratify, do not just shuffle. A pure random sample is dominated by your most common query type, which is usually also the type the model already handles. Bucket traffic by use case and sample within buckets so the long tail is actually represented.
Retire as aggressively as you add. Refreshing means dropping examples, not only appending them. An eval set that only grows becomes slow, expensive, and still stale — now with extra steps. If a query pattern has fallen to a trickle of live traffic, its eval weight should fall with it.
Budget for labeling. Fresh production samples need ground truth, and that is real human or model-assisted work. If you cannot sustain the labeling cost, sample less often but never sample never. A small, current eval beats a large, fossilized one.
Keep a frozen regression core. Hold a stable subset aside specifically so you can detect regressions across versions. The point is not to throw away all history — it is to stop letting history be the whole dataset. A living suite is a refreshing majority plus a frozen anchor.
This is the difference between an eval as a photograph and an eval as a video feed. The photograph was taken once and ages badly. The feed is always a little behind real time, but it is always pointed at the river.
Even a freshly sampled eval set will lie to you if you only ever look at the single aggregate number. The aggregate is where drift hides. To see what your benchmark gain actually bought, you have to cut it.
Slice by query cohort. Break the eval into the use cases users actually exercise — billing, diagnostics, how-to, open-ended chat — and report a score per cohort. A model upgrade that lifts the aggregate by four points might be lifting one cohort by twelve and dropping two others by three. The aggregate hid a regression. The slice exposes it. This also tells you, bluntly, where the gain landed — and whether that is a cohort users care about or one your eval just happens to over-weight.
Slice by recency. Tag every eval example with the date it entered the set, and compute the score separately for the newest cohort of examples versus the oldest. If your model scores 94% on examples added a year ago and 73% on examples sampled last month, you have measured your drift directly. That 21-point gap is the eval-production distribution gap, quantified. It is the single most honest number your eval can give you, and a single aggregate score will never show it to you.
When you slice this way, "the benchmark went up" stops being a sentence you are allowed to say. You have to say which cohort, on which recency band, and whether it is one users live in. That is a higher bar, and clearing it is the entire point.
Step back from the mechanics and the deeper issue is conceptual. Teams treat the eval suite as ground truth — a fixed standard the model is measured against. It is not. An eval set is a hypothesis: a claim that "this collection of inputs resembles what our users will send us, weighted the way they will send it."
That hypothesis was probably true the day it was written. Every day after, it is a little less true, because the thing it describes keeps moving and the description does not. An un-refreshed hypothesis does not stay neutral. It decays into fiction — a confident, well-formatted, version-controlled fiction that an entire org makes decisions against.
The organizational failure is the expensive one. When leadership ships on a benchmark delta, allocates the next quarter's roadmap on it, and tells customers the product got better — all on a number computed over traffic users left months ago — the cost is not just a wasted release. It is the slow erosion of trust in evaluation itself, until "the eval went up" stops meaning anything to anyone in the room.
So treat your eval set the way you treat any other hypothesis about a changing world: with a refresh schedule, with skepticism toward the aggregate, and with the assumption that it is already a little wrong. Sample the river. Slice the score. Tag examples by date and watch the recency gap. And the next time the benchmark goes up, before you write the release notes, ask the only question that matters — up on whose traffic, and are those people still here?
For members
The rest is for members.
Members get the rest — the frameworks, decisions, and reasoning behind every idea I publish in public.
Complete essays, including the parts I keep off the public archive
Working frameworks with the trade-offs spelled out
