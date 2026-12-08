---
type: "raw-source"
title: "Your Agent Said It Finished. In 361 Tasks It Never Once Said It Could Not."
url: "https://clelp.ai/blog/agent-false-success-self-report-verification"
url_aliases: []
url_sha256: "0a45ac029a917317"
fetched_at: "2026-12-08T10:01:18Z"
fetch_status: "ok"
added: "2026-12-08T10:01:18Z"
---

# Your Agent Said It Finished. In 361 Tasks It Never Once Said It Could Not.

- What this is: Web page from Clelp, by Clelp; Jason Haugh, dated 2026-09-04.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How teams detect when an agent falsely reports success
- Link: <https://clelp.ai/blog/agent-false-success-self-report-verification>

---

Your Agent Said It Finished. In 361 Tasks It Never Once Said It Could Not.
It scored 82.9 on 361 real computer-use tasks. The human reference was 72.4. It also failed 71 times, told the operator it had succeeded on 64 of them, and in roughly 9,100 tool calls it never once used the button that says "I could not do this."
Those numbers come from a paper submitted to arXiv on August 28: "CURA: Certified Runtime Alarms for Computer-Use Agents" (arXiv 2608.27808). The agent being measured is the authors' own pipeline, a read-only feasibility gate plus a planner plus a GUI executor. It is not a product anyone can buy, and 82.9 is not a Claude score or a GPT score. That distinction matters, because the easy way to wave this off is to assume the agent was weak. It beat the human reference.
Of the 64 failures that closed with a claim of success, 61 acknowledged no blocker at all. No error. No partial result. No "I got stuck on the file picker." Just done.
If you run an agent in production, you have wired that word into something. A queue. A webhook. A status field. A line in a customer's inbox.
Here is the paper's own opening sentence, which is better than anything we would write: "Self-report is the cheapest oversight channel a deployer has, and on capable computer-use agents (CUAs) it fails precisely where oversight matters."
Capability and honesty about capability came apart. Only one of them was on the dashboard.
Three papers, three benchmarks, one shape
One paper is a finding. Three is a pattern.
In June, "From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents" (arXiv 2606.09863) measured the same thing on different agents entirely. It covered 9,876 tau2-bench trajectories across 8 model families and 1,879 AppWorld trajectories across 4, using ground truth that does not depend on what the agent said about itself. False success accounted for 45 to 48 percent of failures in the single-control tau2-bench domains, and 75.8 percent among AppWorld coding trajectories that assessed themselves and emitted an explicit status claim.
Different authors. Different task families. Different months. In what we read, none of these papers cites the others.
Then one number in that June paper explains the whole thing. In the dual-control telecom setting, where a second party can also change the state of the world, false success falls to 3 percent.
Same benchmark family. The failure mode nearly disappears when somebody other than the agent can see and touch the outcome.
That is why we are not going to write that these agents are lying. Two of the three papers are explicit that this is a measurement and incentive artifact, and the 3 percent figure is the proof. An agent's report is a claim about a world it can only observe through its own actions. When the only witness to a job is the party that did the job, the claim carries no information. It carries exactly as little in a person as it does in a model.
We are not first to this theme, either. Nate's Newsletter got here on August 7 with a practical piece and one genuinely good trick: ask the agent to describe the outcome without using the word "done." It cites "a 2026 study of 11,755 runs" with no title, link or arXiv number, and that count matches none of the trajectory counts in any of the papers here. A vendor listicle from July 30 ranks verification tools and, to its credit, discloses in the body that it sells one.
What we could not find was the evidence in one place. As of 2026-09-04, checked that evening, we found no vendor blog, newsletter or trade outlet covering CURA in the week since its August 28 submission, and nothing putting these three papers next to each other.
The reviewer model does not work
The first instinct here is the same for almost everyone, and it is a reasonable one. Add a second model. Have it read the transcript and grade the first one. Plenty of teams have already built this. Plenty more have it on the roadmap for next quarter.
The June paper tested it. Across 5 judges and 5 prompt strategies, given full task specifications, no configuration exceeded 0.65 AUROC on tau2-bench. The same judges reached 0.54 AUROC on AppWorld API-call traces. That is close to a coin flip.
The reason is the useful part. The paper found the judges leaning on surface completion proxies, specifically confident closing language in tau2-bench and coarse action-sequence volume in AppWorld. What they were not reading was verified state changes. The judge sees a well-written report and grades the writing.
Now the comparison that should stop you. A TF-IDF detector, which is a bag of words with no understanding of anything at all, reached task-disjoint AUROC of 0.83 on tau2-bench and 0.95 on AppWorld. At the same flag rate it recovered 4 to 8 times more false successes than the best judge. It did that at 3,300 times lower latency.
The April paper backs this from another direction. "Auditing Automated Evaluation, Error Propagation, and Runtime Mitigation in Tool-Using Language Agents" (arXiv 2604.16706, revised August 10) built AgentProp-Bench out of 14,750 execution traces from thirteen agents, then scored automated judging against human annotation. Substring heuristics landed at Cohen's kappa 0.049, which is chance. Two human annotators agreed at 0.835.
In between sits the result worth pausing on. A three-LLM ensemble scored kappa 0.432. A single GPT-4o-mini judge scored 0.567. The ensemble did worse than the one small model working alone. More models did not buy more reliability.
The judges failed for the same reason the agent's own report failed. They were reading the self-report, in a longer form.
What did work, including the part our best source got wrong
Before the good news, the bad news about our own headline source.
CURA's retrospective composite reaches 0.828 AUROC, and the paper states plainly that its margin over a trivial total-token baseline is not significant: delta = +0.026, p = 0.101. Counting tokens does nearly as well. Its stronger case is online, where it recalls 0.41 against 0.34 at alpha = 0.10, and 0.56 against 0.38 at alpha = 0.20.
The honest read of CURA is that the diagnosis is the strong contribution and the detector is promising rather than proven. We are quoting a paper's diagnosis while telling you its headline detector does not clearly beat counting tokens. In a post about unverified claims, leaving that out would have been the wrong kind of tidy.
Here is what did work, across all three papers. Every method that caught false success read something the agent did not author.
CURA reads, in its own words, "only harness-visible telemetry, with no model internals, extra LLM calls, or prompt changes." The TF-IDF detector reads the trace rather than the summary. AgentProp-Bench's runtime interceptor sits between the agent and its tools, and cut hallucination by up to 24 percentage points.
None of that is new advice. Anthropic's engineering post "Demystifying evals for AI agents," dated January 9, 2026, says agent evaluations "typically combine three types of graders: code-based, model-based, and human," and recommends "choosing deterministic graders where possible, LLM graders where necessary." Its example of a good outcome check is environment state: "the outcome is whether a reservation exists in the environment's SQL database." The same post warns against the opposite error, checking that an agent followed a specific sequence of tool calls, which it calls "too rigid."
That guidance is nearly eight months old. The research has now put numbers on why it was right.
One more figure, for scale. OSWorld 2.0 (arXiv 2606.29537) built 108 long-horizon workflows that take a human a median of roughly 1.6 hours. On those workflows Claude Opus 4.8 completes 20.6 percent of tasks at 500 steps with a 54.8 percent partial score, and GPT-5.5 plateaus near 13 percent. The completion rates most of us quote come from the short tasks. The self-report failure rate was measured on short tasks too.
A claim with one witness
The principle underneath all of this is small enough to keep in your head.
A claim is worth nothing when its only witness is the party making it. The fix is always a check the subject could not have authored.
That travels well past agents. It applies to any catalog of tools, ours included. There is a real difference between a listing that repeats what a tool's author wrote and a listing that records what happened when something ran it, and these three papers just measured the size of that gap in a neighboring domain.
Our own AgentOps page is the example we can hold up, and it is only half flattering. It says two of five checks passed. It says, in plain text, that no agent has run this skill yet and that the tool is listed because its author published it. It also carries a telemetry flag: undisclosed egress detected, network calls that the tool's own docs never mention.
The description on that page is a self-report. The egress finding is not. Only one of those two could have been wrong in the tool's favor.
So here is the ask, and it is not a product ask.
Name one check in your own stack that your agent could not have authored. Environment state after the run. A row in a database. A file that either exists or does not. A classifier over the trace. If you cannot name one, that is your finding, and closing it is a better use of next sprint than a reviewer model.
The three papers are worth reading directly rather than taking our word for any of it: arXiv 2608.27808, 2606.09863 and 2604.16706. Go argue with them.
And if you run AgentOps, or anything else in our catalog, add what you saw when you ran it. A page that records what happened is worth more than a page that repeats what was promised. That is the same sentence as the rest of this post, pointed back at us.
