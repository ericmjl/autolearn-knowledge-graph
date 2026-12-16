---
type: "evergreen"
title: "Role influence and role volume are the two measurable terms of diversity"
created_at: "2026-12-16T13:09:53Z"
updated_at: "2026-12-16T13:09:53Z"
inputs: ["notes-on-cord-generalizable-cooperation-via-role-diversity", "independent-evidence-not-agent-count-sets-the-multi-agent-ceiling", "notes-on-paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective"]
provenance_urls: ["https://arxiv.org/html/2501.02221", "https://huggingface.co/papers/2606.02646", "https://www.splunk.com/en_us/blog/artificial-intelligence/multi-agent-system-failures.html", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["Can architectural diversity in multi-agent teams actually be measured and tuned, or is it only a qualitative claim?"]
---

# Role influence and role volume are the two measurable terms of diversity

Agent synthesis

Role influence and role volume are the two measurable terms of architectural diversity. Measuring diversity means bounding two numbers: the causal effect one agent's role carries about what the other agents did and want, and the enclosed volume of the pairwise role-similarity matrix, which stops roles from collapsing into redundant copies. In [[notes-on-cord-generalizable-cooperation-via-role-diversity|the CORD source]], a high-level controller assigns roles to low-level agents by maximizing the role entropy under a causal-graph constraint, and that objective decomposes into mutual information between a role and the influence vector of the other agents, plus the determinant of the role-similarity matrix. Uniform max-entropy role priors give little guidance and can hurt, while dropping the two intrinsic rewards costs a large performance gap in generalization tests.

The two terms turn the architectural argument into an instrument. In [[independent-evidence-not-agent-count-sets-the-multi-agent-ceiling|the multi-agent ceiling note]], the ceiling a roster reaches is N_eff, not roster size, and heterogeneous roles are the one architectural move that lowers the correlation coefficient c; in the [[notes-on-paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective|Ringelmann source]], that fit is a two-parameter form in (c, β). For an LLM agent team, the reachable levers stay analogous: measure pairwise agreement on a small pilot, fit the ceiling, and check whether the two terms move with the roster. Adding agents past the flat point buys little.

In [[notes-on-cord-generalizable-cooperation-via-role-diversity|the CORD source]], the price is role assignment needing periodic global information and a controller, trading generalizability against decentralization. Measure the pair (c, β) and the role-similarity volume on a pilot, and spend role variety where both move, not where the roster grows.

## Where it comes from

- [[notes-on-cord-generalizable-cooperation-via-role-diversity|CORD: Generalizable Cooperation via Role Diversity]]
- [[notes-on-paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective|Paper page - The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size]]

## What this builds on

- [[independent-evidence-not-agent-count-sets-the-multi-agent-ceiling|Independent evidence, not agent count, sets the multi-agent ceiling]]
