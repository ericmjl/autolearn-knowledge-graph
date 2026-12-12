---
type: "raw-source"
title: "Do Coding Agents Make Developers Faster? The Trials | MetaRoles"
url: "https://metaroles.ai/posts/coding-agents-developer-productivity"
url_aliases: []
url_sha256: "c1de2f2c46774e05"
fetched_at: "2026-12-12T16:02:06Z"
fetch_status: "ok"
added: "2026-12-12T16:02:06Z"
---

# Do Coding Agents Make Developers Faster? The Trials | MetaRoles

- What this is: Web page from MetaRoles, dated 2026-10-13.
- Topics it supports: [[Loop engineering]], [[Agent design patterns]]
- Why you kept it: Q1: Do the junior-vs-experienced AI productivity findings replicate on current frontier models, and does the perception-gap shrink or invert?
- Link: <https://metaroles.ai/posts/coding-agents-developer-productivity>

---

Do Coding Agents Make Developers Faster? What the Trials Show
Controlled trials of AI coding tools range from a 19% slowdown for experienced open-source developers to 26% more completed tasks at three large employers. Tool generation, task, measure and who ran the study explain much of the gap.
Role scorecard
Software Developers SOC 15-1252.00
- Core tasks AI does in production1 of 6
- Most mature evidenceIn production
- Cost$19 per seat a month (Copilot Business list price)
- Benefit26.08% more tasks completed (3 field RCTs)
As of · Tasks: O*NET 31.01
Extent and grade follow our evidence grades: "Does it" needs a production case where AI performs the task on its own; "Assists" means AI helps a person do it; "Not yet" means only prototypes, vendor claims or nothing. Six of the 11 core tasks O*NET lists are shown; the five left out (conferring with analysts and engineers, consulting customers or other departments, conferring with project managers, determining system performance standards, and storing and manipulating data for analysis) had no case in the sources below. "Does it" for correcting errors rests on Stripe's statement that its agents' merged pull requests contain no human-written code; an engineer still starts each run, and another engineer reviews the pull request, as for human-written code. New development counts as "Assists" because engineers direct and approve the code.
Costs and benefits
Seen at work
As of · Randomized trials of AI coding tools with software developers; results as each study states them
The outcomes differ (minutes on one task, tasks per week, time on tasks developers chose, quiz scores), so the rows can't be compared with each other or ranked. Signs are as each study reports them: METR reports the change in completion time, so +19% means slower and −18% means faster; the others report time saved or output gained. "Year" is the year of the publication cited.
As of · Observational studies of coding agents, kept apart from the randomized trials above
In both studies adopters chose to use the tools, so the comparisons can be biased in ways a randomized trial avoids; the Microsoft authors report a placebo test that their estimate passed.
Four trials, four answers
A coding agent is AI software that can read a codebase, run commands and write or change code toward a goal a developer sets, rather than only suggesting the next line. Whether these tools, and the code assistants before them, make software developers faster has been tested in a handful of randomized trials, and the answers disagree. In the strictest test on experienced developers, METR, an independent nonprofit research group, randomly allowed or banned AI on each of 246 real tasks that 16 developers chose from mature open-source projects they had worked on for five years on average. With AI allowed (mostly Cursor Pro with Claude 3.5 and 3.7 Sonnet, between February and June 2025), tasks took 19% longer.14
GitHub's 2022 experiment pointed the other way. Of 95 freelance developers recruited on Upwork to build an HTTP server in JavaScript, those given GitHub Copilot finished 55.8% faster; the authors worked at Microsoft Research, GitHub and MIT.16 Field experiments that Microsoft, Accenture and an anonymous Fortune 100 company ran in the ordinary course of business, pooled across 4,867 developers, found 26.08% more completed tasks a week among developers given Copilot's code completions.12 A Google trial of 96 of its own engineers, using three internal AI features on one enterprise-grade task, put the time saving at about 21%, with what its Google authors call a large confidence interval.17
Why the results diverge
The studies differ on almost everything that matters. They tested different generations of tools: Copilot's 2022 code completions, Google's 2024 internal features, and the early-2025 editor-and-chat tools in METR's study. They measured different things: minutes on one lab task, tasks completed per week, or time on tasks developers picked themselves. And they studied different people. The Google authors note that about 45% of the Upwork sample in GitHub's trial were self-employed,17 while METR's developers knew their projects intimately.14
Experience keeps coming up. GitHub's experiment found that less experienced developers benefited most,16 and the field experiments found that less experienced developers both adopted the tool more and gained more.12 METR examined 20 properties of its setting that might explain the slowdown, including project size and quality standards and developers' prior AI experience, and concluded the effect was unlikely to be mainly an artifact of its design.14 Self-reports were a poor guide: before starting, METR's developers forecast that AI would cut their time by 24%, and afterwards they estimated it had cut it by 20%.14
Agents broke the old study design
METR began a larger follow-up in August 2025 with 10 returning and 47 new developers. In February 2026 it said the results were an unreliable signal. More developers declined to take part because they did not want to work without AI, 30% to 50% of those surveyed said they held back tasks they didn't want to do without it, and time records were unreliable for people running several agents at once.15 The raw estimates point toward speedup, a time change of −18% for returning developers and −4% for new ones, but both confidence intervals include zero, and METR calls the data only very weak evidence while saying the true effect may be larger among the developers and tasks that dropped out.15
A later METR note adds a measurement problem. When AI makes some tasks cheaper, people shift their time toward them, so a speedup measured on the old mix of tasks understates the value gained, and one measured on the new mix overstates it.20
What operators report from production
With randomization harder, the newest evidence comes from operators measuring their own rollouts. Microsoft researchers studied tens of thousands of the company's engineers after two command-line coding agents, Claude Code and GitHub Copilot CLI, took off internally from January 5, 2026. Against a synthetic control (a modelled estimate of what adopters would have done without the tools), adopters merged 24.0% more pull requests per engineer per day, with no statistically distinguishable fade over four months.8 The authors caution that adopters chose themselves and that merged pull requests are an imperfect proxy that rewards small, frequent changes and can miss quality costs.8
Company statements go further, but they are not measurements. Google's chief executive said in October 2024 that more than a quarter of all new code at Google was generated by AI, then reviewed and accepted by engineers,21 and in April 2026 that the share had reached 75%, up from 50% the previous fall.9 Spotify says more than 99% of its engineers use AI coding tools every week, 94% report that AI has made them more productive, and pull-request frequency is up 76%.13 Stripe says its in-house unattended agents, called minions, produce more than a thousand merged pull requests a week that are reviewed by humans but contain no human-written code.4 These figures are company-stated, and none is counted against a common standard, so they can't be compared with each other or with the trials.
Speed is not the only outcome
A Carnegie Mellon study of open-source repositories found that adopting coding agents brought large, front-loaded gains in commits and lines added only where agents were a project's first AI tool; repositories already using AI editors saw small or short-lived gains. In both groups, static-analysis warnings rose by about 18% and cognitive complexity, a measure of how hard code is to follow, by about 39%.19 Google Cloud's 2025 DORA survey of nearly 5,000 technology professionals found that 90% use AI at work and more than 80% believe it has raised their productivity, yet 30% report little or no trust in AI-generated code, and AI adoption still showed a negative relationship with software delivery stability.22 In one of Google's AI-assisted migrations, engineers usually had to revert at least some changes the model made.5
Skills are a cost under study too. In an Anthropic randomized trial, 52 mostly junior engineers learning an unfamiliar Python library scored 17% lower on a quiz afterwards when they had an AI assistant, and the speed gain did not reach statistical significance. Participants who used the assistant to ask for explanations retained more.18
What benchmarks can and can't show
A benchmark measures what a model can do on fixed tasks, not how fast a person works. SWE-bench Verified asks a model to resolve real GitHub issues from 12 open-source Python repositories (see the SWE-bench Verified profile). Epoch AI, which runs it independently on the 484 of its 500 tasks that work on Epoch's infrastructure, lists scores ranging from 31.0% for GPT-4o (released November 2024) to 83.5% for Claude Opus 4.7 at maximum effort (April 2026) in its current data; it significantly upgraded its setup in February 2026.23 Epoch now rates the benchmark "Flawed". It cites an OpenAI audit, released February 23, 2026, which found that 59.4% of the 27.6% of tasks it examined had tests that rejected functionally correct fixes, and OpenAI's conclusion that gains on the benchmark increasingly reflect how much a model saw it in training.24 Model makers' own published scores have used different task counts (477 for GPT-5 and 489 for Claude 3.7 Sonnet, by Epoch's account), one reason vendor-reported scores and independent runs are never mixed here.23
Who stands behind each result
Most large positive results come from tool makers or the companies that deploy them. GitHub and Microsoft Research staff wrote the 2023 experiment; two Microsoft Research economists co-wrote the field-experiment paper, whose trials the companies ran themselves; Google engineers ran Google's trial; Microsoft researchers measured Microsoft's rollout; and Anthropic, which makes Claude Code, ran the skills trial. METR and the Carnegie Mellon team are independent of the tools they studied. Usage data carries the same caveat: Anthropic's first Economic Index found that 37.2% of conversations on Claude.ai fell in computer and mathematical occupations, covering tasks such as software modification and debugging. That measures observed use of one product, not time saved.25
The role behind the numbers
O*NET, the US occupational database, lists 11 core tasks for software developers. The scorecard above shows AI in production in three of the six tasks it covers, and doing one of them, correcting errors in existing code, without a person writing the change, at Stripe.14 Bureau of Labor Statistics data shown on O*NET count 1,717,800 software developers in 2025 with a median annual wage of $135,980, and BLS's 2025–2035 projections class the occupation's growth as much faster than average.1 None of the studies above measured employment; they measured the output of developers who kept working. This page describes what the evidence shows; it isn't advice about anyone's career or about which tool to buy.
Sources
- O*NET OnLine (O*NET 31.0; wages and employment from the Bureau of Labor Statistics), 15-1252.00 Software Developers: tasks, wages and employment, retrieved 2026-10-13.
- GitHub Docs, Research, plan, and iterate on code changes with Copilot cloud agent (vendor documentation), retrieved 2026-10-13.
- Alshahwan N, et al. (Meta), arXiv, Automated Unit Test Improvement using Large Language Models at Meta, February 14, 2024.
- Stripe, Minions: Stripe's one-shot, end-to-end coding agents, February 9, 2026.
- Nikolov S, et al. (Google), arXiv, How is Google using AI for internal code migrations?, January 12, 2025.
- GitHub Docs, Creating a pull request summary with GitHub Copilot (vendor documentation), retrieved 2026-10-13.
- Anthropic, Claude Code Docs, Common workflows: plan before editing (vendor documentation), retrieved 2026-10-13.
- Murphy-Hill E, Butler J, Savelieva A (Microsoft), arXiv, Adoption and Impact of Command-Line AI Coding Agents: A Study of Microsoft's Early 2026 Rollout of Claude Code and GitHub Copilot CLI, July 1, 2026.
- Google, Cloud Next '26: Momentum and innovation at Google scale (CEO remarks), April 22, 2026.
- GitHub Docs, Plans for GitHub Copilot (vendor pricing), retrieved 2026-10-13.
- Anthropic, Claude pricing (vendor pricing), retrieved 2026-10-13.
- Cui ZK, Demirer M, Jaffe S, Musolff L, Peng S, Salz T, Management Science, The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers, February 27, 2026 (abstract and funding note via Crossref; experiment details from the authors' working-paper draft at MIT Economics).
- Spotify Engineering, Code with Claude: Coding is no longer the constraint, June 3, 2026.
- Becker J, Rush N, Barnes E, Rein D (METR), arXiv, Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, July 12, 2025.
- METR, We are Changing our Developer Productivity Experiment Design, February 24, 2026.
- Peng S, Kalliamvakou E, Cihon P, Demirer M, arXiv, The Impact of AI on Developer Productivity: Evidence from GitHub Copilot, February 13, 2023.
- Paradis E, et al. (Google), arXiv, How much does AI impact development speed? An enterprise-based randomized controlled trial, October 16, 2024 (revised November 11, 2024).
- Anthropic, How AI assistance impacts the formation of coding skills, January 29, 2026 (paper: Shen JH, Tamkin A, How AI Impacts Skill Formation, arXiv).
- Agarwal S, He H, Vasilescu B (Carnegie Mellon University), arXiv, AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development, January 27, 2026 (v2; MSR '26).
- METR, Task Substitution and Uplift, May 8, 2026.
- Google, Q3 earnings call: CEO's remarks, October 29, 2024.
- Google Cloud, Announcing the 2025 DORA Report, September 23, 2025.
- Epoch AI, SWE-bench Verified (methodology) and benchmark data, retrieved 2026-10-13.
- Epoch AI, SWE-bench Verified: Benchmark review, September 3, 2026 (summarizing OpenAI's audit of February 23, 2026).
- Anthropic, The Anthropic Economic Index, February 10, 2025.
