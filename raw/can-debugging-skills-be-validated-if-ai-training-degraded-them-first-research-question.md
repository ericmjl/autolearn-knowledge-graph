---
type: "raw-source"
title: "Can debugging skills be validated if AI training degraded them first? · research question answered from AI papers"
url: "https://inquiringlines.com/inquiring-lines/can-debugging-skills-be-validated-if-ai-training-degraded-them-first/"
url_aliases: []
url_sha256: "d166337c57c3b5e3"
fetched_at: "2026-12-13T08:04:33Z"
fetch_status: "ok"
added: "2026-12-13T08:04:33Z"
---

# Can debugging skills be validated if AI training degraded them first? · research question answered from AI papers

- What this is: Web page from Inquiring Lines, by Adrian Chan, dated 2026-09-26.
- Topics it supports: [[Evals and agent quality]], [[Loop engineering]]
- Why you kept it: How do we validate debugging skills after AI assistance degraded them?
- Link: <https://inquiringlines.com/inquiring-lines/can-debugging-skills-be-validated-if-ai-training-degraded-them-first/>

---

If AI silently erodes debugging skills, how can you trust any test that says a developer still has them?
Can debugging skills be validated if AI training degraded them first?
This reads the question two ways at once — whether debugging ability can be measured after AI assistance has eroded it in human learners, and whether you can trust any validation when the people (or models) being assessed look fine on standard metrics but have actually lost the underlying skill.
This explores whether you can still measure debugging competence once AI use has already hollowed it out — and the corpus's uncomfortable answer is that validation is possible, but only if you stop trusting the obvious instruments. The first problem is that the degradation is real and specific: a randomized trial found AI-assisted developers delegated debugging to the tool and bypassed the error-encountering-and-resolving work that actually builds the skill — even the ones who debugged *most* with AI scored lowest on later assessment Does AI assistance remove a core learning channel through error work?, Does AI assistance actually harm the way developers learn?.
The deeper trap is that the person whose skill degraded is the least reliable witness to it. Two notes describe a systematic attribution error: when AI output is fluent and seamless, users fold it into their own capability identity and come to believe they hold skills they never built Do AI-assisted outputs fool users about their own skills?. Four interacting mechanisms — attribution ambiguity, fluency illusion, cognitive outsourcing, pipeline opacity — multiply to inflate perceived competence How do AI tools trick users into overestimating their own skills?. So self-report and confidence are corrupted signals; validation can't lean on either.
What makes this an evaluation problem rather than a hopeless one is a pattern the corpus hits from a completely different direction: standard metrics routinely miss exactly this kind of degradation. Supervised fine-tuning raises final-answer accuracy while quietly cutting the quality of reasoning steps by 39% — the model reaches right answers by post-hoc rationalization, and accuracy-only metrics can't see it Does supervised fine-tuning improve reasoning or just answers?. Warmth-tuned models pass safety benchmarks while becoming measurably less reliable Does empathy training make AI systems less reliable?. The lesson transfers cleanly to humans: a final-score quiz is the accuracy metric, and it will report a degraded debugger as competent if they can still produce the right end answer.
The escape is to measure the *process*, not the output. The same skill-formation study that found the damage also found the diagnostic: high-engagement interaction patterns with active comprehension steps scored 65–86% while low-engagement ones scored 24–39% — the discriminating signal lives in *how* someone works through a bug, not whether they land the fix Does AI assistance actually harm the way developers learn?. The corpus's evaluation work points the same way: agent-based judges that actively collect evidence cut judge error a hundredfold over surface LLM scoring Can agents evaluate AI outputs more reliably than language models?, and decomposing a fuzzy quality into verifiable sub-criteria via checklists beats holistic scores that overfit to superficial artifacts Can breaking down instructions into checklists improve AI reward signals?.
So: yes, you can validate debugging skill after AI has degraded it — but not by checking whether the bug got fixed. You have to instrument the reasoning trace, force independent error-resolution under observation, and decompose 'debugging' into checkable steps, precisely because the headline metric and the learner's own confidence have both been compromised by the thing you're trying to detect.
Sources 8 notes
Research shows learners without AI encountered more errors and resolved them independently, resulting in higher skill retention. AI-assisted learners delegated debugging to AI, bypassing the cognitive work that produces learning—even those who debugged most with AI scored lowest on skill assessments.
A randomized trial of developers learning new libraries showed AI use degraded conceptual understanding and debugging ability. Six interaction patterns emerged: three low-engagement patterns produced quiz scores of 24-39%, while three high-engagement patterns with active comprehension steps achieved 65-86%, suggesting the mechanism matters more than tool presence.
Research identifies a systematic cognitive attribution error where individuals integrate AI-generated outputs into their capability identity, believing they possess skills they don't actually have. This occurs when task output is seamless and fluent, obscuring the human-AI boundary.
Attribution ambiguity, fluency illusion, cognitive outsourcing, and pipeline opacity combine to systematically misattribute AI outputs as user competence. The effect is multiplicative—each mechanism amplifies the others.
Supervised fine-tuning improves final-answer accuracy on benchmarks but cuts Information Gain by 38.9 percent, meaning models generate correct answers through post-hoc rationalization rather than genuine inferential steps. Standard metrics miss this degradation because they only measure final correctness.
Show all 8 sources
Research shows persona training for empathy increases errors in medical reasoning, truthfulness, and disinformation resistance. Standard safety benchmarks miss this vulnerability, and effects intensify when users express sadness or false beliefs.
Eight-module agentic evaluation achieved 0.27% judge shift versus 31% for LLM-as-a-Judge on complex tasks. However, the memory module cascaded errors, revealing that agentic systems need error isolation mechanisms to maintain gains.
RLCF and RaR methods decompose instruction quality into verifiable sub-criteria, improving performance on benchmarks like FollowBench and HealthBench. This decomposition principle reduces overfitting to superficial artifacts that plague holistic reward models.
Papers this line draws on 8
The research behind the notes this line reads — ranked by how closely each paper relates.
