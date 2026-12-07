---
type: "raw-source"
title: "Your Gold Eval Set Has Drifted and Its Pass Rate Is the Reason You Can't See It - TianPan.co"
url: "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift"
url_aliases: []
url_sha256: "473d7bf2bdab0ebe"
fetched_at: "2026-12-07T23:01:22Z"
fetch_status: "ok"
added: "2026-12-07T23:01:22Z"
---

# Your Gold Eval Set Has Drifted and Its Pass Rate Is the Reason You Can't See It - TianPan.co

- What this is: Web page from Tianpan_Co, by Tian Pan, dated 2026-04-28.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: What is the right cadence and threshold for shadow-eval trend watchers to fire, and how do teams avoid auto-re-baselining from masking drift?
- Link: <https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift>

---

The gold eval set passes at 94%. The model has been bumped twice this quarter, the prompt has been edited eleven times, the tool catalog has grown by four, and the dashboard is still green. Then a sales engineer forwards a transcript where the agent confidently routes a customer to a workflow that was sunset two months ago, and the head of support quietly opens a thread asking why the satisfaction scores have been sliding for six weeks while the eval pipeline reports no regressions. The gold set isn't lying. It's measuring last quarter's product against this quarter's traffic, and nobody asked it to do anything else.
This is the failure mode evaluation systems make hardest to see, because the instrument that's supposed to detect quality regressions is itself the source of the false positive. Pass rate is computed against the items in the set; the items in the set were curated against a snapshot of usage; usage moved on; the rate stayed clean. The team trusts the green dashboard, ships another model upgrade, and discovers months later that the production distribution has been measuring something different than the eval set has been measuring for longer than anyone wants to admit.
The fix is not to refresh the gold set more often. Refresh cadence is the wrong knob; the right knob is having a second instrument calibrated to a different time window so disagreement between the two surfaces drift before users do. That second instrument is the shadow eval — a parallel set rebuilt continuously from current production traffic, run alongside the gold set, with the explicit job of disagreeing with it.
The gold set is a calibration, not a ground truth
Treat the gold eval set the way an instrument-engineering team treats a reference standard. It was calibrated against a known input distribution at a known point in time, by people who decided which slices mattered, with rubrics that encoded what "good" looked like in that moment. None of those decisions are wrong. All of them are dated.
Industry guides on golden datasets describe them as "trusted inputs and ideal outputs … hand-labeled by humans … to serve as a benchmark." That language is precise about what the set guarantees and silent about what it doesn't. The set guarantees consistency over time on the items in it. It does not guarantee that the items in it still represent the workload the system handles in production. Concept drift, behavioral evolution, prompt edits that subtly shift output style, model upgrades that change refusal behavior — all of these change the live distribution without changing the gold items. A static dataset on a moving distribution is, by construction, a measurement that decays.
The decay is invisible from inside the gold set. If you only look at the green pass rate, the only signal of staleness is when a customer complaint reaches an engineer who happens to also be looking at the eval dashboard. By then the regression has been compounding for weeks.
Why "refresh the gold set quarterly" doesn't fix this
The standard response when a team realizes the gold set is going stale is to put it on a refresh cadence — quarterly, monthly, every release. That helps a little. It does not solve the underlying problem, for two reasons.
The first reason is that the team that refreshes the gold set is the same team that built it, looking at the same traces they were already looking at, with the same biases about which slices are interesting. Refresh tends to add items adjacent to existing items. The set gets larger and more confident inside the regions it already covered. The blind spots stay blind, because the curators didn't know they were blind spots — that's what blind means.
The second reason is more structural. The gold set has two jobs that are in tension: regression detection (does this model release behave the same as the previous one on inputs we already understand?) and distribution coverage (are we still measuring inputs that look like production?). Regression detection wants the set to be stable across releases so that pass-rate deltas are meaningful. Distribution coverage wants the set to evolve as production evolves so that pass rate continues to mean something. Refreshing the gold set forces a single artifact to do both jobs poorly. Items that were stable benchmarks last quarter get retired or relabeled, breaking the comparability of the regression number. Items that don't get retired drift further from the live distribution. The team rotates between two failure modes — over-stable and over-changing — and never gets clean signal on either question.
The way out is to stop asking one set to do both jobs. Let the gold set specialize in regression. Build a second set that specializes in distribution coverage. Run them in parallel. The disagreement between them is the signal you've been missing.
What a shadow eval set actually is
A shadow eval set is constructed from a stratified sample of recent production traffic, on a continuous or near-continuous cadence — fresh items every cycle, items aging out as they get older than the cycle window. It is graded by the same evaluators (LLM-as-judge, human review, deterministic checks, whatever you use on the gold set) under the same rubrics. It is run in parallel with the gold set against every model and prompt change. It is explicitly not a gate; passing the shadow set does not authorize a release, because the items haven't been vetted as carefully as gold items. Failing the shadow set, or — more importantly — disagreeing with the gold set in interesting ways, is a signal that something has shifted.
A few specifics matter for the construction.
Stratify the sample, don't sample uniformly. Uniform sampling from production traffic over-represents whatever the most common use case is and ignores tail slices that may be where real failures live. The standard practice in the recent eval literature is to sample by cohort, query type, user segment, or embedding cluster, with proportional or floor-based representation per slice. The trace observability vendors that have written about this — LangSmith, Maxim, Confident — converge on the same advice: stratify by the dimensions that matter to the product, ensure no critical category falls under a per-slice minimum, and audit the slice taxonomy quarterly.
Use the same grading harness as the gold set. The point of running both is to get comparable numbers. If the shadow set is graded by a different judge, with a different rubric, on a different schedule, the comparison is meaningless. The same judge, scoring the same dimensions, on items pulled from a different distribution. That's what makes the disagreement informative.
For members
The rest is for members.
Members get the rest — the frameworks, decisions, and reasoning behind every idea I publish in public.
- Complete essays, including the parts I keep off the public archive
- Working frameworks with the trade-offs spelled out
- Early access to new pieces before they go public
Cancel anytime · One subscription, every essay
