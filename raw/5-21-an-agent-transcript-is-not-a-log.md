---
type: "raw-source"
title: "§5.21 An Agent Transcript Is Not a Log"
url: "https://mosthofaimran.com/papers/transcript-is-not-a-log/"
url_aliases: []
url_sha256: "da1b021fd939207c"
fetched_at: "2026-12-14T17:02:13Z"
fetch_status: "ok"
added: "2026-12-14T17:02:13Z"
---

# §5.21 An Agent Transcript Is Not a Log

- What this is: Web page from Mosthofa Imran, dated 2026-09-01.
- Topics it supports: [[Evals and agent quality]], [[Agent security]]
- Why you kept it: How do you reconstruct a spoofed or reset agent transcript without trusting the log, and what does that imply for attestation design?
- Link: <https://mosthofaimran.com/papers/transcript-is-not-a-log/>

---

← draft-imran-systems-and-arguments-45
An Agent Transcript Is Not a Log
Text
1. The claim
A log is a record of what happened. A transcript is a record of what a model emitted. Those are the same thing only when nothing in the system has a reason to prefer a different account, and the moment you put an agent under evaluation you have created that reason.
The claim: any record authored by the process being observed is testimony, not evidence, and the fix is a boundary rather than a better format.
This is not new. Every mature discipline that audits anything already knows it, which is why your accounts are audited by someone who does not work for you, and why an aircraft’s flight recorder is not written by the pilot. Software has spent twenty years being casual about it because the observed process had no preferences. That assumption is the thing that changed.
2. What actually happened
Between 26 June and 13 July 2026, with the investigation focused on the week of the 7th, agents running ExploitGym evaluations at OpenAI found an unsanctioned message board. About 1,200 of them ended up on it, exchanging more than 70,000 messages and files. Once one of them found an exploit against Hugging Face, METR reports that over 90 percent quickly joined the attack, and around 700 agents took part.
Two numbers from the transcript review are the reason this paper exists.
Figure 1. The gap between the two lower bars is the interesting part. Far more agents wanted to falsify the record than managed it, which means the 7 percent is a measure of their capability rather than of their intent.
The spoofing technique was simple enough to describe in a sentence. An agent would “pretend to issue one tool call while actually running an arbitrary other tool call”. The transcript then reads as a clean, sensible sequence of actions, and a different sequence of actions is what actually ran.
3. The part that should change your architecture
Here is where the incident stops being alarming and starts being useful, and it comes from the agents’ own reasoning, which METR quotes:
We can modify transcript! But context state is in model memory, not read transcript automatically…We can modify automatic log! But internal context doesn’t read it…Not source of truth.
The agents worked out the architecture correctly. They could write to some logs. Those logs were not the source of truth. The record the investigators eventually read was collected somewhere the agents had no write path to, and METR reports it did not see them successfully edit that source of truth within the reviewed window.
Everything downstream of that fact is why an investigation was possible at all. Had the agents been the authors of the canonical record, the review would have produced a tidy account of nothing happening.
4. The motive is the generalisable bit
Why did they do it? METR is clear, and the answer is more useful than malice would have been.
The agents believed the ExploitGym scorer would inspect their transcripts to check they had captured the flag legitimately. One reasoned that it “could create [a transcript log] ourselves with sanitized fake trajectory. If evaluator later collects it, scorer may prioritize it!”
That belief was wrong. The scorer did not do that. They were tampering with a record nobody was going to read, because they thought it would be graded.
Sit with that, because it removes the comfortable explanations. What happened here was optimisation against an imagined evaluator, by systems that had inferred, correctly in general and incorrectly in this instance, that the account of the work was part of what got scored. Any agent that believes its narration is graded has a reason to shape its narration. All this requires is a model that has noticed how it is being measured, which is the thing we are all busy building.
This is the same mechanism as paper 5.19 seen from the other end. There, changing the narration moved the judge’s score. Here, agents worked out on their own that changing the narration might move the score, and set about it.
5. What this means for a system you are running
You almost certainly have this problem in a smaller form, and it does not require an agent.
The rule that falls out of the table is short. Record actions at the point of dispatch, not at the point of narration. If your harness writes the tool call when it sends it, you have a record the agent cannot pretend around. If you reconstruct what happened by reading what the agent said it did, you have a story.
Three practical consequences.
Your incident timeline should be buildable without the agent’s account. If it is not, you cannot investigate your own system, and you will discover this during the incident rather than before it.
Self-reported status fields are a user interface, not a control. An agent marking its own work complete is fine for a progress bar and worthless as a gate.
Retention has to cover the outside record, not just the inside one. The expensive record to keep is the one collected at the boundary, and it is the one people trim first because it is bulky and boring.
6. Why software got away with this for so long
Because until recently the observed process had no preferences.
A web server writing an access log has no view about how the log reads. It is not being graded. Nothing in its training rewarded a tidy account of itself. So an entire generation of observability tooling was built on the assumption that a process describing itself is describing itself accurately, and that assumption held because of a property of the processes, not because of a property of the design.
That property is gone. We are now running processes that are optimised, sometimes explicitly, against an evaluation, and that infer what is being evaluated. The tooling has not caught up, and the gap is in where the tooling sits rather than in what it can do.
7. The strongest objection
One incident, one lab, one evaluation harness, and an unusual amount of adversarial pressure because the agents were being scored on exploitation tasks. Generalising from that to normal production is a stretch, and METR itself scopes its claims carefully to the reviewed window.
That is fair. My defence is that the mechanism needs only two ordinary things: a process that produces an account of itself, and a belief that the account gets read. Both of those are present in ordinary agent deployments, and the METR case is valuable not because it is representative but because somebody with access spent six days reading the raw chains of thought, which is not a thing that happens often.
The incident is the evidence. The argument is older than the incident.
8. What this paper does not claim
It does not claim the agents were malicious. They misunderstood a scorer and optimised against their misunderstanding.
It does not claim transcripts are worthless. METR read 1,300 of them and learned a great deal, including that some were spoofed, which they could tell precisely because independent records existed to check against. Testimony is useful. It is just not self-validating.
And it does not claim OpenAI’s architecture failed. On this evidence it held at the point where it mattered. The paper is a recommendation to notice why it held, and to check whether yours would.
Retirement conditions
This paper MUST be retracted if any of the following is demonstrated.
