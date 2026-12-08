---
type: "raw-source"
title: "Paper page - The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size"
url: "https://huggingface.co/papers/2606.02646"
url_aliases: []
url_sha256: "d084b44754b489f7"
fetched_at: "2026-12-08T15:03:37Z"
fetch_status: "ok"
added: "2026-12-08T15:03:37Z"
---

# Paper page - The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size

- What this is: Web page from Huggingface, by Blaž Bertalanič, dated 2026-09-30.
- Topics it supports: [[Agent design patterns]], [[Agent economics]]
- Why you kept it: When does the coordination tax of specialist agents outweigh the gains of specialization, and is there a measurable threshold?
- Link: <https://huggingface.co/papers/2606.02646>

---

The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size
Abstract
A two-parameter scaling law classifies multi-agent LLM inference into asymptotic diversity regimes, showing that dense debate often hits a hard ceiling and only architectural diversity escapes it.
Inference-time multi-agent LLM scaling lacks a shared unit: counting nominal agents conflates cost with independent evidence. We derive a two-parameter scaling law R(N) = N_eff/N = 1/(1+c(N-1)N^{-β}) where the regime exponent β classifies any configuration into one of three asymptotic regimes -- hard-ceiling at 1/c (β= 0), sublinear at N^β/c (0 < β< 1), or linear (βge 1), and a mean-field theorem predicts that peer count k and rounds τ during agent debate enter the dynamics only through their product kτ. The law applies at two levels: answer diversity and correctness redundancy. Across 44 (model times task times condition) cells spanning peer debate, self-correction, random-noise placebo, self-consistency, three open-weight families (Qwen, Llama, Ministral) at scales from 7B to 32B with a frontier API check (Gemini), thinking models, heterogeneous teams, and sparse communication, the functional form fits every condition at R^2 > 0.99; only (c, β) shifts. On free-form math, dense peer influence collapses the answer-level regime from sublinear into hard-ceiling; correctness-level fits remain hard-ceiling throughout. Three findings have practical implications. (i)~Thirty dense debating agents produce no more answer diversity than one on MMLU-Hard. (ii)~A noise placebo tracks self-correction on free-form math and at 4times scale, so within homogeneous teams the gain commonly attributed to ``debate'' comes from re-evaluation, not peer content. (iii)~A single N le 5 pilot predicts the N=30 structural ceiling, and within the configurations tested only architectural diversity (heterogeneous teams) lowers c and escapes the hard-ceiling regime, communication-mode interventions do not.
Community
Thrilled to share that our paper has been accepted to the NeurIPS Main Track! 🎉
If you put 30 LLM Agents in a room to debate, they don't get 30x smarter, they basically form a corporate committee, nod along, and fall victim to classic social loafing also observed in humans 100 years ago (the Ringelmann effect).
In "The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size", we show that adding more agents rapidly hits a hard capacity ceiling. And that in the end 30 agents act effectively the same as 1 agents.
Get this paper in your agent:
hf papers read 2606.02646 Don't have the latest CLI?
curl -LsSf https://hf.co/cli/install.sh | bash Models citing this paper 0
No model linking this paper
Datasets citing this paper 0
No dataset linking this paper
Spaces citing this paper 0
No Space linking this paper
Collections including this paper 0
No Collection including this paper
