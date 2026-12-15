---
type: "source-note"
title: "Notes on: microVM Snapshotting: Warm Starts, No Warm Pool"
raw: "microvm-snapshotting-warm-starts-no-warm-pool"
url: "https://www.pandastack.ai/blog/microvm-snapshotting-warm-starts/"
created_at: "2026-12-15T23:02:58Z"
updated_at: "2026-12-15T23:02:58Z"
---

# Notes on: microVM Snapshotting: Warm Starts, No Warm Pool

- Source: [[microvm-snapshotting-warm-starts-no-warm-pool]]
- Link: <https://www.pandastack.ai/blog/microvm-snapshotting-warm-starts/>

## What it says

PandaStack argues that snapshot-restore beats warm pools for microVM sandboxes: boot and fully initialize one guest, freeze its RAM (vm.mem), device and CPU state (vm.state), and a copy-on-write rootfs to disk, then restore a fresh copy per request. Restore maps the memory file with MAP_PRIVATE and resumes the vCPUs, landing around 179ms p50 / ~203ms p99 versus ~3s for a cold boot, and idle cost rounds to zero because nothing runs between requests. userfaultfd streams vm.mem from object storage on demand, so a host can restore a template it never held locally.

## Claims drawn from this source

- **Warm pools pay for peak-sized idle capacity continuously.** A parked VM holds RAM and a scheduled vCPU whether or not anyone uses it; sizing N for a burst means most of the time most of the pool is idle, so the bill is set by peak and paid continuously, including the 3am trough.
- **Snapshot-restore lands at a 179ms p50 with no standing cost.** On PandaStack, the snapshot-load step is about 49ms and unpausing vCPUs ~6ms, a full create lands at a 179ms p50 and roughly 203ms p99, versus ~3s for a genuine cold boot. Between requests nothing runs, so idle cost is ~0 and you pay only for sandboxes that exist.
- **Restore is far faster than boot because it skips the boot phases.** A boot runs firmware, kernel decompression and init, device enumeration, and userspace startup — real time at every step, often the slowest in userspace. Restore maps the memory file and unpauses the vCPUs, so processes mid-execution keep running with no init handshake.
- **MAP_PRIVATE copy-on-write makes restore scale with the working set, not the image.** The mapping is lazy, nothing is eagerly copied at load time; a read fault maps the 4 KiB page straight from the file, a write fault copies just that one page privately, and identical read-only pages are shared across many guests in the host page cache.
- **userfaultfd streams vm.mem from object storage without downloading gigabytes first.** Firecracker is handed a userfaultfd and backs guest memory itself; on a fault the agent fetches the surrounding 4 MiB chunk over an HTTP Range GET and installs it with UFFDIO_COPY. Zero chunks are elided, and a prefetch trace warms hot pages into a shared per-host cache.
- **userfaultfd streams memory but not the disk.** The rootfs still has to be a local file because copy-on-write disk cloning (reflink or dm-snapshot) needs a local block device; streaming removes the big vm.mem download specifically.
- **Snapshot-fork is near-zero-overhead fan-out.** create() restores a baked template; snapshot() freezes a specific running sandbox; fork() restores that same frozen machine copy-on-write. A same-host fork runs in roughly 400-750ms because memory is already resident; a cross-host fork is 1.2-3.5s because the artifacts have to move over the network.
- **The first spawn cold-boots and bakes, every restore after is fast.** The very first spawn of a brand-new template does a real ~3s cold boot to produce the snapshot; every restore after takes the fast path, so you cold-boot rarely and restore constantly.
