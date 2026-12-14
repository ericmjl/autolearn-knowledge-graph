---
type: "raw-source"
title: "pass@k and pass^k – AI Evals Tutorial | AI Evals Academy"
url: "https://aievalsacademy.com/lessons/pass-at-k"
url_aliases: []
url_sha256: "fbb8f6b186ddc315"
fetched_at: "2026-12-14T15:04:35Z"
fetch_status: "ok"
added: "2026-12-14T15:04:35Z"
---

# pass@k and pass^k – AI Evals Tutorial | AI Evals Academy

- What this is: Web page from AI Evals Academy, dated 2026-01-01.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How do you operationalize pass^k estimation on production traces without re-running every case k times?
- Link: <https://aievalsacademy.com/lessons/pass-at-k>

---

pass@k and pass^k
By the end you’ll be able to
- Run a case several times and read pass@k (can it?) against pass^k (does it always?)
- Choose which of the two matters for your product
- Estimate pass@k from n samples without bias
Includes a live lab. A run on the free model usually takes a few seconds; the lab shows a timer while it works.
A single pass rate assumes the model gives one answer per case. But you can sample a model many times, and that changes the question you are asking. pass@k asks "can it do this at all?"; pass^k asks "does it do this every time?". They are different measurements of the same model, and mixing them up is one of the most common reporting errors in evals.
The playground below is preset for this lesson: arithmetic problems, a "contains" scorer, and three cases. It is the setting where these two metrics matter most.
One letter, two questions. pass@k (with an at-sign) is capability: did any of k attempts succeed? pass^k (with a caret) is reliability: did all k attempts succeed?
Sample the model k times
Most evals score each case once. That treats the model as deterministic, which it usually is not: sample twice and you can get two different answers. So instead of one attempt per case, draw k attempts and look at the pattern of correct and incorrect results.
For a single case, draw k attempts and count how many were correct. That little vector — say [correct, wrong, correct] — is all either metric needs.
pass@k: capability
pass@k is the probability that at least one of k attempts is correct. It measures the ceiling of what the model can do, ignoring how often it actually gets there on the first try.
This is the metric research and coding benchmarks use, because a model that solves a hard problem one time in ten has a different capability profile from one that never solves it. As k grows, pass@k only ever rises toward 1.
pass^k: reliability
pass^k is the probability that all k attempts are correct. It measures consistency — the thing you actually care about when a single failure is costly, like an assistant that must not leak a secret or an agent that must finish a task.
As k grows, pass^k only ever falls. A model with 90% per-attempt accuracy has a pass^2 of roughly 0.81 and a pass^10 of about 0.35. Reliability is brutal in the tail.
Estimating pass@k
You rarely want to generate exactly k samples per case; it is wasteful and the estimate at a single k is noisy. Instead draw n samples, count c correct, and use the unbiased estimator from the Codex paper:
# The unbiased pass@k estimator from n samples, plus the meaning of each variable.
            C(n - c, k)
pass@k = 1 - -----------
              C(n, k)
n = samples drawn   c = samples correct   k = attempts allowed
C(a, b) is the binomial coefficient, "a choose b".
If n - c < k the estimate is 1: there aren't enough wrong samples.
When n == k this collapses to "did any attempt succeed," but with n larger you get a low-variance pass@k for any k you like from the same set of samples. pass^k is simpler: estimate per-attempt reliability as c / n and raise it to the k-th power.
# Compute both metrics: pass@k (capability) and pass^k (reliability) from n samples, c correct.
from math import comb
def pass_at_k(n, c, k):
    if n - c < k:
        return 1.0   # too few wrong samples to rule out a success
    return 1.0 - comb(n - c, k) / comb(n, k)   # chance at least one of k attempts is correct
def pass_power_k(n, c, k):
    return (c / n) ** k   # per-attempt reliability raised to k: all k must pass
print(pass_at_k(10, 3, 1))    # 0.30
print(pass_at_k(10, 3, 5))    # ~0.83
print(pass_power_k(10, 8, 3)) # ~0.51// Compute both metrics: pass@k (capability) and pass^k (reliability) from n samples, c correct.
function choose(n, k) {
  if (k < 0 || k > n) return 0;
  k = Math.min(k, n - k);
  let r = 1;
  for (let i = 1; i <= k; i++) r = (r * (n - k + i)) / i;   // "n choose k"
  return r;
}
const passAtK = (n, c, k) =>
  n - c < k ? 1 : 1 - choose(n - c, k) / choose(n, k);   // chance at least one of k passes
const passPowerK = (n, c, k) => Math.pow(c / n, k);   // per-attempt reliability ^ k: all must pass
console.log(passAtK(10, 3, 1));    // 0.3
console.log(passAtK(10, 3, 5));    // ~0.833
console.log(passPowerK(10, 8, 3)); // ~0.512
Report the k. "pass@k" without the k is meaningless — the number only climbs as k grows. Always write pass@1, pass@5, pass@32, and say how many samples you drew.
The cost of k is real. Drawing k samples per case multiplies tokens, latency, and dollars by k. That is why capability evals report pass@k for a few small k from a shared pool of n samples, not a fresh batch for every k.
Try it yourself
The playground below is preset for this lesson: three arithmetic problems, a "contains" scorer, and a single "Run eval" button. Use it to feel the difference between one attempt and many:
- Switch to the Batch tab and run all three cases once. That is pass@1 — the rate you get from a single attempt per case.
- Click Run eval again several times without changing anything. Each click is a fresh sample per case, so the score is a different draw of "pass@1" from the same model.
- Do it roughly ten times and write down each score. One success anywhere across those draws is the capability pass@k is after; the share of runs that passed is a rough per-attempt rate.
- Count how often the arithmetic cases pass across all your runs. If every case passes every time, pass^k is near 1; one repeat failure drags it down fast.
- Skip the clicking: set Runs per case to 5. The summary now reports pass@5 and pass^5 directly, and each case shows its five runs as dots. A case with one green dot counts toward pass@5 but not pass^5, which is the capability-versus-reliability split this lesson is about.
Runs per case still gives you an estimate. Setting it to 5 draws five samples per case, which is enough to see the pass@5 / pass^5 split — but a sample of five on a handful of cases is still noisy. A real measurement draws n samples per case in a script (see the estimator above), computes pass@k from the counts, and repeats the whole run to see how stable that estimate is.
Key terms
- pass@k — probability at least one of k attempts is correct; a capability measure.
- pass^k — probability all k attempts are correct; a reliability measure.
- Sample — one stochastic model call for one case.
- n — the number of samples drawn per case to estimate these metrics.
- Unbiased estimator — the 1 - C(n-c,k)/C(n,k) formula that estimates pass@k from n samples.
Next, we ask how much you can trust any of these numbers given how few cases produced them, in Confidence intervals and sample size.
Finish this lesson
Check it, then move on
Passing the quick check marks the lesson complete. You can still mark it complete by hand.
- 1 Quick check Did it stick? Two questions on this lesson. Your answers stay in this browser.
- 2 Optional: run it locally Runnable versions of this lesson's code: python/stats.py and js/stats.mjs. They use the same model() adapter, which runs offline with MODEL_PROVIDER=mock before you add a key. Stuck? Ask in the examples repo's Discussions. Browse all examples on GitHub →
- 3 Mark it complete Progress is saved in this browser only.
