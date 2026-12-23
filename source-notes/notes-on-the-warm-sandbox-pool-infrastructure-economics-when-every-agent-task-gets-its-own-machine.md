---
type: "source-note"
title: "Notes on: The Warm Sandbox Pool: Infrastructure Economics When Every Agent Task Gets Its Own Machine - TianPan.co"
raw: "the-warm-sandbox-pool-infrastructure-economics-when-every-agent-task-gets-its-own-machine"
url: "https://tianpan.co/blog/2026/07/02/the-warm-sandbox-pool"
created_at: "2026-12-23T02:03:02Z"
updated_at: "2026-12-23T02:03:02Z"
---

# Notes on: The Warm Sandbox Pool: Infrastructure Economics When Every Agent Task Gets Its Own Machine - TianPan.co

- Source: [[the-warm-sandbox-pool-infrastructure-economics-when-every-agent-task-gets-its-own-machine]]
- Link: <https://tianpan.co/blog/2026/07/02/the-warm-sandbox-pool>

## What it says

The TianPan.co post frames every agent platform as a small cloud provider, with warm pools as a traffic bet, copy-on-write as the filesystem strategy, duration-aware bin-packing, and reaping as a first-class subsystem. The per-task isolation model wins because model-generated code must never run inside the application's trust boundary, and the cost it moves somewhere else, the unit economics of the fleet, becomes product-level. Cold starts are solved by snapshot restore (single-digit milliseconds) over cold boot (tens of seconds), three orders of magnitude apart, and warm pools buy the fast end at the cost of idle memory and a sizing bet on traffic the team does not control.

## Claims drawn from this source

- **Per-task isolation wins because agents are untrusted code generators.** An agent is an untrusted code generator wired to an execution loop, so every task gets its own sandbox (microVM or hardened container), preloaded with the repository, destroyed when the task completes, with network access off by default. Shared environments fail in both security (rm -rf, credential exfiltration, corrupted state) and correctness (conflicting dependency installs that no one can reproduce).
- **A service handling 10,000 tasks a day boots 10,000 machines a day.** A sandbox that takes 30 seconds to provision is a 30-second tax on every task; agent loops that spin up sandboxes for a single tool call pay it dozens of times per session.
- **Cold boot is 110-200ms median, p99 past 300ms; a realistic cold environment is tens of seconds.** A Firecracker microVM cold boot lands around 110-200ms at the median, with p99s past 300ms, before cloning a repo or installing dependencies. Restoring the same environment from a memory snapshot takes single-digit milliseconds for the VM itself; Lambda SnapStart reports around 3ms at p50.
- **Warm pool sizing is a bet on traffic the team does not control.** Too small, and burst traffic falls through to the cold path - a queue of tasks each waiting 30 seconds is an outage, not a latency problem. Too large, and you pay for idle memory around the clock; RAM does not oversubscribe gracefully. Too generic, and warmth does not help: a pre-booted Ubuntu image saves 200ms of kernel boot but not the 40 seconds of npm install.
- **The valuable snapshot is a booted VM with the repo's dependency tree already installed.** The pool is a cache keyed by environment fingerprint, with invalidation when the lockfile changes, popularity-based retention, and a long tail of environments never worth pre-warming. Suspend/resume pricing models (Fly's suspended machines bill like storage) make a large, mostly-idle cache affordable.
- **Copy-on-write layering is the filesystem answer.** A read-only base image holds the OS, toolchain, and dependency tree; each sandbox gets a thin writable overlay capturing only what that task changes. OverlayFS is the workhorse; one vendor documented cutting per-sandbox memory 75% by sharing the read-only base across sandboxes on the same host.
- **Snapshot taxonomy changes the choice of platform.** Filesystem-only snapshots (Daytona's model) restore files instantly but rebuild process state - the language server re-indexes, the REPL restarts. Memory-plus-filesystem snapshots (E2B, Modal, Together) restore running processes, and restored memory snapshots clone things that must be unique (random seeds, TLS session state, machine IDs), so post-restore re-seeding hooks are inherited.
- **Duration-aware bin-packing replaces Kubernetes lore.** Task durations are bimodal and unknown at admission; correlated spikes defeat oversubscription math; killing an agent mid-task throws away hours of paid tokens, so every sandbox is effectively a pod with a do-not-evict annotation. Practical fleets segregate by expected duration and oversubscribe CPU honestly on RAM.
- **Abandonment is the default, and the reaper is a first-class subsystem.** Most sandboxes do not end, they get abandoned; idle-looking sandboxes are often just waiting on a model response, so naive CPU timeouts kill sandboxes mid-thought. Workable reapers combine no attached client plus no in-flight model call plus no filesystem writes for N minutes, with suspend-first instead of kill-first because a false positive costs a resume instead of hours of tokens.
