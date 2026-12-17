---
type: "raw-source"
title: "Online Platt Scaling with Calibeating"
url: "https://proceedings.mlr.press/v202/gupta23c.html"
url_aliases: []
url_sha256: "991d6a2ecf124746"
fetched_at: "2026-12-17T12:01:51Z"
fetch_status: "ok"
added: "2026-12-17T12:01:51Z"
---

# Online Platt Scaling with Calibeating

- What this is: Web page from PMLR, by Chirag Gupta; Aaditya Ramdas, dated 2023-07-03.
- Topics it supports: [[Evals and agent quality]], [[Loop engineering]]
- Why you kept it: calibration drift under distribution shift and when Platt scaling stops helping
- Link: <https://proceedings.mlr.press/v202/gupta23c.html>

---

[edit]
Online Platt Scaling with Calibeating
Proceedings of the 40th International Conference on Machine Learning, PMLR 202:12182-12204, 2023.
  
Abstract
    We present an online post-hoc calibration method, called Online Platt Scaling (OPS), which combines the Platt scaling technique with online logistic regression. We demonstrate that OPS smoothly adapts between i.i.d. and non-i.i.d. settings with distribution drift. Further, in scenarios where the best Platt scaling model is itself miscalibrated, we enhance OPS by incorporating a recently developed technique called calibeating to make it more robust. Theoretically, our resulting OPS+calibeating method is guaranteed to be calibrated for adversarial outcome sequences. Empirically, it is effective on a range of synthetic and real-world datasets, with and without distribution drifts, achieving superior performance without hyperparameter tuning. Finally, we extend all OPS ideas to the beta scaling method.
