#!/bin/bash
# Gate for the hourly knowledge-graph job.
# Waits until the box has been up for 10 minutes, then waits up to 10 more
# minutes for a default route, github.com, and Inkling (localhost:8101/v1/models).
# Exit 0 if ready; exit 1 if not (hourly_job.sh should skip the run with exit 0).
set -u

MIN_UPTIME_SEC=600
WAIT_READY_SEC=600
INKLING_URL=http://localhost:8101/v1/models

log() { echo "[wait_for_ready] $(date -Is) $*"; }

uptime_sec() { awk '{print int($1)}' /proc/uptime; }

have_default_route() {
  ip -4 route show default | grep -q .
}

github_reachable() {
  curl -sS -m 10 -o /dev/null --connect-timeout 8 -I https://github.com
}

inkling_healthy() {
  local code
  code=$(curl -sS -m 10 -o /dev/null -w '%{http_code}' --connect-timeout 8 "$INKLING_URL" || echo 000)
  [ "$code" = 200 ]
}

u=$(uptime_sec)
if [ "$u" -lt "$MIN_UPTIME_SEC" ]; then
  need=$((MIN_UPTIME_SEC - u))
  log "boot window: uptime ${u}s < ${MIN_UPTIME_SEC}s; waiting ${need}s before readiness checks"
  sleep "$need"
fi

deadline=$(( $(date +%s) + WAIT_READY_SEC ))
while true; do
  reasons=()
  have_default_route || reasons+=("no default route")
  github_reachable || reasons+=("github.com not reachable")
  inkling_healthy || reasons+=("${INKLING_URL} not healthy")
  if [ ${#reasons[@]} -eq 0 ]; then
    log "ready: network and Inkling are up (uptime $(uptime_sec)s)"
    exit 0
  fi
  now=$(date +%s)
  if [ "$now" -ge "$deadline" ]; then
    log "giving up after ${WAIT_READY_SEC}s: still not ready (${reasons[*]}). skip this hourly run."
    exit 1
  fi
  left=$((deadline - now))
  log "not ready (${reasons[*]}); retrying, ${left}s left"
  sleep 15
done
