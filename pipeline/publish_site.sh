#!/bin/bash
# Publish this repo to github.com/ericmjl/autolearn-knowledge-graph. GitHub Actions renders the notes and deploys
# GitHub Pages; nothing is rendered or copied here.
# Called by hourly_job.sh after a passing guard + sync + local commit, and again after the entity step.
# Usage: publish_site.sh [label]
# Never fails the hourly run: every problem is logged and the script exits 0.
# Safety: the pre-commit and pre-push hooks in .githooks run scripts/check_public.py; a failed check leaves the
# commits local and nothing is pushed.
set -u
REPO_DIR="${KG_BASE:-$HOME/autolearn-knowledge-graph}"
UV="${UV:-$HOME/.local/bin/uv}"
KG_CACHE="${KG_CACHE:-$HOME/.cache/kg-wiki}"
LOG="$KG_CACHE/publish.log"
LABEL="${1:-notes}"
GIT="git -c user.name=kg-hourly -c user.email=kg-hourly@users.noreply.github.com"
log() { echo "[publish] $(date -Is) $*" | tee -a "$LOG"; }
cd "$REPO_DIR" || { log "no $REPO_DIR"; exit 0; }
if [ "$(git config core.hooksPath)" != ".githooks" ]; then
  log "core.hooksPath is not .githooks; refusing to push without the public-content gate"
  exit 0
fi
# Author credits for new raw sources (the one model call in the renderer), cached in site/credits.json so CI can
# render without a model.
if [ "$LABEL" = notes ]; then
  timeout 300 "$UV" run --no-project python3 scripts/render_site.py --credits-only >>"$LOG" 2>&1 \
    || log "credit lookup failed (rc=$?); CI falls back to heuristic credits for new sources"
fi
$GIT add -A
if ! $GIT diff --cached --quiet; then
  $GIT commit -qm "Publish $LABEL $(date -Is)" || { log "commit blocked (see check_public output above); not pushing"; exit 0; }
fi
if [ -z "$(git log --oneline origin/main..HEAD 2>/dev/null)" ] && git rev-parse -q --verify origin/main >/dev/null; then
  log "no changes to publish"; exit 0
fi
# Rebase onto origin/main first so GitHub-side commits (Dependabot merges) are kept and the push does not fail.
if ! timeout 60 git pull -q --rebase origin main >>"$LOG" 2>&1; then
  log "pull --rebase failed; not pushing (will retry next run)"
  git rebase --abort >/dev/null 2>&1 || true
  exit 0
fi
if timeout 90 git push -q origin HEAD:main >>"$LOG" 2>&1; then
  log "pushed $(git rev-parse --short HEAD) ($LABEL)"
else
  log "push failed or blocked by the pre-push check (will retry next run)"
fi
exit 0
