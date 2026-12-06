#!/bin/bash
# Nightly lint (03:30 ET, APPLY by default): typed-relation proposals, and quote-checked marks/links.
# Superseded is applied only when the quote checks pass and both judgment orders agree.
# Never deletes a note. Shares the hourly job's lock. Hard deadline 03:50 ET.
#
# Manual dry-run (writes proposals only, does not edit notes or commit):
#   LINT_DRY_RUN=1 LINT_OUT_DIR=$HOME/autolearn-knowledge-graph/.kg-tmp/lint-dry ./pipeline/lint_job.sh
set -u
REPO_DIR="${KG_BASE:-$HOME/autolearn-knowledge-graph}"
KG_CACHE="${KG_CACHE:-$HOME/.cache/kg-wiki}"
cd "$REPO_DIR" || exit 1
export PATH="$HOME/.local/bin:$PATH"
UV="${UV:-$HOME/.local/bin/uv}"
GIT="git -c user.name=kg-lint -c user.email=kg-lint@users.noreply.github.com"
echo "[lint] start $(date -Is)"
mkdir -p "$KG_CACHE"
exec 9>"$KG_CACHE/kg.lock"
if ! flock -w 300 9; then
  echo "[lint] skip: the hourly job still holds the lock after 5 minutes."
  exit 0
fi
if ! "$REPO_DIR/pipeline/wait_for_ready.sh"; then
  echo "[lint] skip: network/Inkling not ready."
  exit 0
fi
DEADLINE=$(date -d "03:50" +%s)
NOW=$(date +%s)
if [ "$NOW" -ge "$DEADLINE" ]; then DEADLINE=$(date -d "tomorrow 03:50" +%s); fi
LEFT_MIN=$(( (DEADLINE - NOW) / 60 - 2 ))
[ "$LEFT_MIN" -gt 18 ] && LEFT_MIN=18
if [ "$LEFT_MIN" -lt 4 ]; then echo "[lint] skip: under 4 minutes before the 03:50 deadline."; exit 0; fi
if [ "${LINT_DRY_RUN:-0}" != 1 ] && [ -n "$(git status --porcelain)" ]; then
  $GIT add -A && $GIT commit -qm "Snapshot of manual changes before nightly lint $(date -Is)"
fi
mkdir -p .kg-tmp
# python -m kgindex only resolves when the cwd is pipeline/kgindex (package = false).
# The Dec 2-4 dry runs failed in one second with "No module named kgindex" because
# `uv run --project pipeline/kgindex python -m kgindex` was started from the repo root.
if [ "${LINT_DRY_RUN:-0}" = 1 ]; then
  MODE=dry-run
  FLAGS=(lint --dry-run --budget-min "$LEFT_MIN")
  if [ -n "${LINT_OUT_DIR:-}" ]; then
    mkdir -p "$LINT_OUT_DIR"
    FLAGS+=(--out-dir "$LINT_OUT_DIR")
  fi
else
  MODE=apply
  FLAGS=(lint --apply --budget-min "$LEFT_MIN")
fi
echo "[lint] mode=$MODE budget-min=$LEFT_MIN cwd=pipeline/kgindex flags=${FLAGS[*]}"
timeout $(( LEFT_MIN * 60 + 90 )) \
  "$UV" run --project "$REPO_DIR/pipeline/kgindex" --directory "$REPO_DIR/pipeline/kgindex" \
  python -m kgindex "${FLAGS[@]}" \
  >.kg-tmp/lint-summary.json 2>.kg-tmp/lint.err
RC=$?
echo "[lint] exit $RC $(tr -s ' \n' ' ' <.kg-tmp/lint-summary.json | cut -c1-600)"
[ $RC -ne 0 ] && tail -20 .kg-tmp/lint.err
if [ "$MODE" = "dry-run" ]; then
  # Forced dry-run: never edit notes, never commit. Revert anything that leaked.
  if [ -n "$(git status --porcelain -- evergreen knowledge-graph/data/graph.json 2>/dev/null)" ]; then
    echo "[lint] dry-run leaked note or graph changes; reverting"
    git checkout -- evergreen knowledge-graph/data/graph.json 2>/dev/null || true
  fi
  echo "[lint] done $(date -Is) (dry-run, no commit)"
  exit $RC
fi
# Apply mode may edit evergreen frontmatter and the How-it-relates section, plus the two log files.
# Never allow deletions. Revert anything outside those paths.
DELETED=$(git status --porcelain | awk '$1 ~ /D/ {print}' || true)
if [ -n "$DELETED" ]; then
  echo "[lint] deletions are not allowed, restoring: $DELETED"
  git checkout -- . 2>/dev/null
fi
OTHER=$(git status --porcelain | grep -v -E ' (knowledge-graph/data/lint-(log|proposals)\.jsonl|evergreen/[^/]+\.md)$' || true)
if [ -n "$OTHER" ]; then
  echo "[lint] unexpected changes, reverting: $OTHER"
  git checkout -- . 2>/dev/null
  git status --porcelain | grep '^??' | grep -v -E 'lint-(log|proposals)\.jsonl' | cut -c4- | xargs -r -I{} mv {} "$HOME/kg-quarantine/" 2>/dev/null
fi
$GIT add knowledge-graph/data/lint-log.jsonl knowledge-graph/data/lint-proposals.jsonl evergreen 2>/dev/null
$GIT commit -qm "Nightly lint (apply) $(date -Is): exit $RC" || true
echo "[lint] done $(date -Is)"
exit 0
