---
type: "raw-source"
title: "From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents"
url: "https://ai.axisterian.com/news/from-confident-closing-to-silent-failure-characterizing-false--0be86ebbe9"
url_aliases: []
url_sha256: "894686aa5be50929"
fetched_at: "2026-12-25T14:01:58Z"
fetch_status: "ok"
added: "2026-12-25T14:01:58Z"
---

# From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents

- What this is: Web page from A+ News by Axisterian, by Laksh Advani, dated 2026-06-10.
- Topics it supports: [[Evals and agent quality]], [[Agent security]]
- Why you kept it: Question 0: how to turn a trained self-report / false-success signal into a production monitoring metric
- Link: <https://ai.axisterian.com/news/from-confident-closing-to-silent-failure-characterizing-false--0be86ebbe9>

---

From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents
LLM agents can fail silently by asserting task completion when the environment state shows otherwise.
We study this failure mode, false success, across two agent benchmarks: 9,876 tau2-bench trajectories from 8 model families and 1,879 AppWorld trajectories from 4 model families with text-independent ground truth.
False success is common but varies by setting: 45--48% of failures in single-control tau2-bench domains, 3% in dual-control telecom, and 75.8% among AppWorld self-assessing coding-agent trajectories with explicit status claims.
LLM judges fail reliably: no configuration across 5 judges, 5 prompt strategies, and full task specifications exceeds AUROC 0.65 on tau2-bench, and the same judges reach only 0.54 AUROC on AppWorld API-call traces. Judges rely on surface completion proxies -- confident closing language in tau2-bench and coarse action-sequence volume in AppWorld -- rather than verified state changes.
Lightweight TF-IDF detectors achieve task-disjoint AUROC 0.83 on tau2-bench and 0.95 on AppWorld, recovering 4--8x more false successes than the best judge at the same flag rate with 3,300x lower latency. These results suggest that production monitoring should use lightweight, domain-calibrated detectors as triage signals rather than relying on LLM judges as the primary monitor for false success.
Sources and verification
- Primary source
- arXiv cs.LG— Tier A — primary / official
- Corroboration
- None at publication.
