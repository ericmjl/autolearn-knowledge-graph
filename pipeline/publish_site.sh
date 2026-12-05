#!/bin/bash
# Publish the wiki to github.com/ericmjl/autolearn-knowledge-graph (GitHub Pages).
# Called at the end of hourly_job.sh after a passing guard + sync + local commit.
# Never fails the hourly run: every problem is logged and the script exits 0.
set -u
SITE=$HOME/kg-site
UV=$HOME/.local/bin/uv
LOG=$SITE/publish.log
GIT="git -c user.name=kg-hourly -c user.email=kg-hourly@example.invalid"
log() { echo "[publish] $(date -Is) $*" | tee -a "$LOG"; }
cd "$SITE" || { log "no $SITE"; exit 0; }
timeout 300 $UV run --no-project python3 scripts/sync_content.py >>"$LOG" 2>&1
RC=$?
if [ $RC -ne 0 ]; then log "sync failed rc=$RC (3 = possible secret); not publishing"; exit 0; fi
# Code snapshot (allowlist + sanitize + secret scan). If it fails, skip the copy and still publish the notes.
timeout 120 $UV run --no-project python3 scripts/sync_pipeline.py >>"$LOG" 2>&1 || log "pipeline copy skipped (rc=$?); notes still publish"
$GIT add -A
if $GIT diff --cached --quiet; then log "no changes to publish"; exit 0; fi
$GIT commit -qm "Publish wiki $(date -Is)" || { log "commit failed"; exit 0; }
# Rebase onto origin/main first so GitHub-side commits (Dependabot merges)
# are not overwritten and the push does not fail.
if ! timeout 60 git pull --rebase origin main >>"$LOG" 2>&1; then
  log "pull --rebase failed; not pushing (will retry next run)"
  git rebase --abort >/dev/null 2>&1 || true
  exit 0
fi
if timeout 90 git push -q origin main >>"$LOG" 2>&1; then
  log "pushed $(git rev-parse --short HEAD)"
else
  log "push failed (will retry next run)"
fi
exit 0
