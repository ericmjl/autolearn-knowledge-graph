---
type: "raw-source"
title: "A quiet benchmark isn’t clean. It’s unaudited."
url: "https://posttrain.dev/blog/benchmark-health"
url_aliases: []
url_sha256: "fceebb0e416c7e4a"
fetched_at: "2026-12-21T00:02:26Z"
fetch_status: "ok"
added: "2026-12-21T00:02:26Z"
---

# A quiet benchmark isn’t clean. It’s unaudited.

- What this is: Web page from Quiet Benchmarks Aren’t Clean. They’re Unaudited., dated 2026-06-03.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How often should agentic benchmark auditing re-run as benchmarks evolve, and does the drift it finds recur on a measurable cadence?
- Link: <https://posttrain.dev/blog/benchmark-health>

---

Update, December 2026: Defect Hub is now Open Defect. This post describes the May–June 2026 version; see /open-defect for how it works today.
A quiet benchmark isn’t clean. It’s unaudited.
Benchmark health isn’t a defect count. It’s whether discovery closes into a fix.
An empty issue tracker looks healthy, and a hundred open defect threads look broken. Usually it’s the reverse. The quiet benchmark is the one nobody has stress-tested; the noisy one is run hard enough to surface what’s wrong.
So don’t count complaints. Track the loop: how many defects are found, how many move into a fix, how many ship, and how many stay open. Our last post covered who does the finding: 744 public auditors across 62 agentic benchmark repos. This one follows the same 1,874 defect threads (1,616 genuine on a full re-read) to see what happens next.
Ranked by defect threads, the list looks less like the buggiest evals than the most stress-tested ones. Color shows where each one’s defects sit in the loop, and closure varies widely.
reasoning-gym has a merged fix behind ~90% of its reports. Spider2 has ~50 “wrong gold query/answer” reports still open, and reading every commit confirmed they’re unresolved, not just unlinked. A health view shows users how much of the known defect surface is retired in the version they’re about to run.
Found, fixing, fixed
Where all 1,616 genuine defects sit:
- 315 open. An Issue filed, no fix in flight yet.
- 132 fixing. An open PR with a proposed fix in review.
- 817 fixed. Merged-PR evidence: a merged fix PR, or an Issue closed by one.
- 352 closed with no merged PR. Out of the loop.
Most reported defects do get fixed. The fourth bucket isn’t evidence of a fix, but it isn’t all noise either: won’t-fix, duplicates, fixes by an unlinked commit, the occasional report that didn’t hold up. Closed isn’t fixed, so a health view has to track merge evidence, not GitHub state.
Fixing doesn’t stop after launch
Defects cluster after release, but they don’t taper. 882 (62%) surfaced in the first year, 547 (38%) after it, and ~137 in the last 90 days alone.
Stronger agents keep probing benchmarks in new ways, and the stack underneath drifts. A base image updates, a dependency pin goes stale, an external API changes, and a task that used to reproduce no longer does. So a one-time audit can’t be the end of it. BenchJack (Wang et al., 2026) shows the same on the exploit side: after one round of patches, re-auditing drives the hack rate back up, and a couple of benchmarks needed several iterations to fully close (§5.3, Fig. 7).
Static benchmarks have bugs too. Agentic ones give them more places to live.
We re-read every Issue and PR across 10 well-known static benchmarks and found genuine defects in each: wrong gold answers, duplicate labels, ambiguous questions, scoring bugs. They’re just far less dense. Among the top 10 by GitHub stars in each class, agentic benchmarks average about 266 defects per 1,000 tasks and static ones 57. That’s roughly 4.6× (~7× for the median benchmark).
The multiplier is a direction, not a precise number: small, hard-run outliers (terminal-bench, ARC-AGI-2) pull both averages. Static benchmarks aren’t fine. Agentic ones give a defect more places to live (task setup, tools and APIs, the environment, the harness, verifier/oracle logic, the trajectory itself), and all of it lands on the score. So health has to be a loop of capture → triage → fix → versioned fix, not an errata page.
Where Defect Hub fits
Everything here lived in GitHub Issues and PRs, the right place for discussion and patches. But a benchmark defect has a task, a version, a run trajectory, and an effect on the score, and an Issue carries none of them. It’s the same split that put model weights on Hugging Face instead of a plain Git repo. Defect Hub covers the three things that fall through.
One defect, one managed thread. Spider2’s ~50 open “wrong gold” reports include the same defect filed more than once, none tied to a run or a version. Elsewhere a direct commit fixes a defect but never closes its Issue, so it still reads as open. GitHub’s open/closed state isn’t the truth. With Defect Hub you file a defect from your coding agent with one /report-defect, trajectory attached. It gets deduped, routed to the maintainer, and tracked through the fix and the versioned re-release. Shipped last week.
A public health record. The found → fixing → fixed loop per benchmark lets maintainers show the benchmark is maintained instead of asserting it. Ships this week.
A leaderboard that moves with fixes. Terminal-Bench fixed 28 of its 89 tasks, and the top agent jumped about 12 points while the ranking largely held (writeup). A frontier number measured once on the buggy version doesn’t survive that. A fix touches only a handful of tasks, so re-scoring just those for each model keeps the score on the current version without a full re-run. Ships next week.
One caveat: raw counts aren’t a health score. A real metric normalizes by task count and adoption (stars, clones, runs), because an unaudited benchmark looks clean only because nobody has hit its defects yet. That’s next. The 744 people already doing this work are why these benchmarks hold up. If you hit a broken eval task, reporting it should take one command.
Methodology & caveats
On 2026-06-01 we snapshotted 6,245 parent GitHub Issue/PR threads across 62 agentic benchmark repos. Of those, 1,874 were flagged as defect-like, and a full re-read kept 1,616 genuine defects. The companion post covers how coding agents (not keyword matching) read, scored, and attributed each thread. “Fixed” requires merged-PR evidence: a merged PR, or an Issue closed by a linked merged PR.
- Open counts were checked against commits. Some repos fix defects by direct commit, so subagents read all 7,722 commits across the 36 repos and checked every still-open defect against the diffs. Only ~5% had been silently fixed, so the open figures are real.
- Every count is a genuine defect, re-read independently. After a maintainer flagged an ambiguous count, we re-read all 1,874 threads in full (bodies and diffs, agentic and static) and had a different model re-classify them. About 86% are genuine (80% strict to 96% inclusive). The rest were repo construction (language ports, CI, test scaffolding), concentrated in a few older repos. QuixBugs, for instance, was 14 of 42; it and other static repos are excluded. The per-task gap barely moves (~4.6× genuine vs ~4.8× flagged) because the over-count was roughly proportional.
- This is a sample, not a census. It covers a seed set of agentic benchmarks from our Harbor index plus hand-picked well-known static ones. “Top 10 by stars” means within that set; popular benchmarks we haven’t indexed would shift the numbers.
- Per-task comparison. Top 10 by GitHub stars per class, chosen on popularity rather than defect count, with task counts read from each repo and paper (one gradeable item = one task). Drop either outlier (terminal-bench, ARC-AGI-2) and the gap is still a few× in the same direction. Excluded as not task-comparable: DAMO-ConvAI (48-project monorepo), SWE-smith (52k synthetic set), reasoning-gym (procedural generator), BIG-bench (204 task-types), and a few single-shot-with-execution harnesses on the boundary.
- The counting unit is the parent thread. “Fixing” means open PRs, so an Issue and its in-flight PR count as one open and one fixing; we lack reliable linkage to merge them.
- The time axis uses each repo’s created_at, which can differ from paper or release dates.
Jongwon Park, founder of Delphik. RL engineer (Krafton PUBG). Managed 300+ labelers at a startup.
