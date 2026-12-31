---
type: "evergreen"
title: "Agent-level D-study sizing moves the variance unit from a call to a trajectory"
created_at: "2026-12-31T20:05:48Z"
updated_at: "2026-12-31T20:05:48Z"
inputs: ["notes-on-github-regulusv-agentic-gtheory", "judge-variance-is-a-named-component-budget-problem-not-a-temperature-problem"]
provenance_urls: ["https://github.com/regulusv/agentic-gtheory", "https://arxiv.org/html/2604.11581v3", "https://qabattle.com/blog/debugging-flaky-llm-judge-scores-ci", "https://tianpan.co/blog/2026-07-02-flaky-tests-poison-agent-loops", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://konghq.com/blog/engineering/how-we-used-agentic-ai-to-fix-kong-gateways-flakiest-tests"]
refutation_status: "untested"
answers_questions: ["Does D-study variance decomposition transfer to agentic loops where the unit of variance is a whole trajectory, not a single call?"]
---

# Agent-level D-study sizing moves the variance unit from a call to a trajectory

Agent synthesis

Agent-level D-study sizing moves the variance unit from a scored call to a whole tool-use trajectory. In [[notes-on-github-regulusv-agentic-gtheory|the agentic-gtheory source]], pre-computed ToolBench trajectories are parsed into records and fit with a logit-scale GLMM: Bernoulli sampling variance stands in as the implicit residual, and the variance components are Model, Task, Skill, and Judge facets. Once the facets are named, a Decision Study forecasts how many tasks, skills, and judges a benchmark needs to reach a target dependability, output as dependability Phi against number of tasks for n_s in {1, 3, 5}.

The mechanics match the call-level version in [[judge-variance-is-a-named-component-budget-problem-not-a-temperature-problem|the judge-variance evergreen]], where a crossed-random-effects model splits one score into item, prompt, temperature, judge, and replication components. The agentic version keeps the same logic but points it at benchmark design instead of a single prompt: the p facet is the evaluated model, the real.method_filter default keeps a single inference method so the model-by-task design stays clean, and nulling the filter lets method become an extra facet. The ANOVA-EMS estimator treats the outcome as continuous and serves only as the baseline the source itself critiques, plus the per-domain Figure 1.

The practical difference is scale. A D-study on a scored item tells a team where to spend annotation budget. A D-study on trajectories tells a team whether the benchmark is sized to expose what it claims to measure. A benchmark too small to resolve a judge effect will miss judge drift regardless of how the per-class alarms are tuned, the trap the call-level decomposition warns about. Run the pipeline on synthetic trajectories with a known variance structure before real annotation, then read the dependability curve and check the 95% credible intervals on the variance components before trusting the design. (see: [[judge-variance-is-a-named-component-budget-problem-not-a-temperature-problem|judge variance is a named-component budget problem, not a temperature problem]])

## Where it comes from

- [[notes-on-github-regulusv-agentic-gtheory|GitHub - regulusv/agentic-gtheory]]

## What this builds on

- [[judge-variance-is-a-named-component-budget-problem-not-a-temperature-problem|Judge variance is a named-component budget problem, not a temperature problem]]
