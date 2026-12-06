#!/bin/bash
# Hourly knowledge-wiki job: run the agent, then guard, sync, and commit locally.
# After a passing run, pipeline/publish_site.sh pushes this repo to GitHub; GitHub Actions renders and deploys the site.
set -u
REPO_DIR="${KG_BASE:-$HOME/autolearn-knowledge-graph}"
KG_CACHE="${KG_CACHE:-$HOME/.cache/kg-wiki}"
cd "$REPO_DIR" || exit 1
export PATH="$HOME/.local/bin:$HOME/.opencode/bin:$PATH"
UV="${UV:-$HOME/.local/bin/uv}"
OPENCODE="${OPENCODE:-$HOME/.opencode/bin/opencode}"
GIT="git -c user.name=kg-hourly -c user.email=kg-hourly@users.noreply.github.com"
echo "[job] start $(date -Is)"
# One lock for every writer (hourly job, nightly lint, backfills). Wait up to 10 min, then skip the hour.
mkdir -p "$KG_CACHE"
exec 9>"$KG_CACHE/kg.lock"
if ! flock -w 600 9; then
  echo "[job] skip: another kg writer (nightly lint or backfill) still holds the lock after 10 minutes."
  exit 0
fi
if ! "$REPO_DIR/pipeline/wait_for_ready.sh"; then
  echo "[job] skip: still in the boot window, or network/Inkling not ready. Will try next hour."
  exit 0
fi
mkdir -p .kg-tmp
# Search preflight: retries and fallback engines live in kg.py. If search is still down, skip this
# hour cleanly instead of spending an agent run that the guard would fail.
if ! timeout 120 $UV run python3 pipeline/kg.py search-health >.kg-tmp/search-health.json 2>&1; then
  echo "[job] skip: web search is returning no results. $(tr -s ' \n' ' ' <.kg-tmp/search-health.json | cut -c1-400)"
  exit 0
fi
if [ -n "$(git status --porcelain)" ]; then
  # The pre-commit hook (scripts/check_public.py) can refuse this commit. Then skip the hour, so the guard does not
  # treat the leftover files as this run's changes.
  if ! { $GIT add -A && $GIT commit -qm "Snapshot of manual changes before hourly run $(date -Is)"; }; then
    echo "[job] skip: the public-content check blocked the snapshot commit. Fix the files it lists and commit by hand."
    exit 0
  fi
fi
BASE_SHA=$(git rev-parse HEAD)
mkdir -p .kg-tmp && rm -f .kg-tmp/run.json
timeout 2400 "$OPENCODE" run -m inkling/inkling-2-mini -- "$(cat pipeline/hourly_prompt.md)"
AGENT_RC=$?
echo "[job] agent exit $AGENT_RC"
$UV run python3 pipeline/kg.py guard --base "$BASE_SHA"
GUARD_RC=$?
$UV run python3 pipeline/etl_pipeline.py sync
SYNC_RC=$?
rm -f .kg-tmp/run.json
$GIT add -A
$GIT commit -qm "Hourly run $(date -Is): agent=$AGENT_RC guard=$GUARD_RC sync=$SYNC_RC" \
  || echo "[job] commit failed or was blocked by the public-content check; the next run skips until it is fixed"
echo "[job] done guard=$GUARD_RC sync=$SYNC_RC"
if [ $GUARD_RC -eq 0 ] && [ $SYNC_RC -eq 0 ]; then
  # Publish to GitHub Pages; never affects this run's exit code or the local commit.
  "$REPO_DIR/pipeline/publish_site.sh" || echo "[job] publish error ignored"
else
  echo "[job] publish skipped (guard=$GUARD_RC sync=$SYNC_RC)"
fi
# Entity layer: after publish, extract + verify entities for notes new or changed in this run.
# Runs under the shared kg lock this job already holds; has its own time budget (ends before the next :00);
# always exits 0, so it can never fail this run or block publish.
if [ $GUARD_RC -eq 0 ] && [ $SYNC_RC -eq 0 ] && [ -x "$REPO_DIR/pipeline/entity_step.sh" ]; then
  "$REPO_DIR/pipeline/entity_step.sh" "$BASE_SHA" || echo "[job] entity step error ignored"
  # Publish the entity data the step wrote, so entity pages go out with the notes instead of an hour later.
  "$REPO_DIR/pipeline/publish_site.sh" entities || echo "[job] entity publish error ignored"
fi
[ $GUARD_RC -eq 0 ] && [ $SYNC_RC -eq 0 ]
