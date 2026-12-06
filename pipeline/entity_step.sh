#!/bin/bash
# Entity-layer step of the hourly job. Called by hourly_job.sh AFTER publish, while the job still holds the
# shared kg lock (fd 9). Extracts + verifies entities for notes that are new or changed since the last hook,
# within a time budget that ends 3 minutes before the next :00. Always exits 0: it must never fail the hourly
# run or block publish. Notes it defers stay pending for the backfill.
# Then it writes definitions for new or changed entities (kgindex.definitions) within the remaining budget.
set -u
REPO="${KG_BASE:-$HOME/autolearn-knowledge-graph}"
KG_CACHE="${KG_CACHE:-$HOME/.cache/kg-wiki}"
UV="${UV:-$HOME/.local/bin/uv}"
BASE="${1:-}"
LOG=$KG_CACHE/entity-hourly.log
export PATH="$HOME/.local/bin:$PATH"
export KG_BASE="$REPO"
cd "$REPO/pipeline/kgindex" || { echo "[entities] no $REPO/pipeline/kgindex"; exit 0; }
# Hard cap: seconds until 2 minutes before the next :00.
NOW=$(date +%s)
NEXT=$(( (NOW / 3600 + 1) * 3600 ))
CAP=$(( NEXT - NOW - 120 ))
if [ "$CAP" -lt 300 ]; then
  echo "[entities] $(date -Is) skip: only ${CAP}s before the next :00" | tee -a "$LOG"
  exit 0
fi
echo "[entities] $(date -Is) start base=$BASE cap=${CAP}s" >> "$LOG"
ARGS=(hourly)
[ -n "$BASE" ] && ARGS+=(--base "$BASE")
timeout -k 30 "$CAP" nice -n 10 "$UV" run python -m kgindex.entities "${ARGS[@]}" >> "$LOG" 2>&1
RC=$?
echo "[entities] $(date -Is) end rc=$RC" | tee -a "$LOG"
# Definitions for entity pages (GM-9): generate + verify definitions for entities that are new or whose mentions
# changed, with whatever is left of the budget (stops starting batches 3 minutes before the cap). No :50-:10 pause
# here, because this step runs inside the hourly job. Always exits 0.
DLOG=$KG_CACHE/entity-definitions.log
NOW=$(date +%s)
DCAP=$(( NEXT - NOW - 120 ))
if [ "$DCAP" -ge 300 ]; then
  echo "[definitions] $(date -Is) start cap=${DCAP}s" >> "$DLOG"
  timeout -k 30 "$DCAP" nice -n 10 "$UV" run python -m kgindex.definitions run \
    --workers 1 --batch 4 --no-pause --deadline-min "$(( DCAP / 60 ))" >> "$DLOG" 2>&1
  echo "[definitions] $(date -Is) end rc=$?" >> "$DLOG"
else
  echo "[definitions] $(date -Is) skip: only ${DCAP}s before the next :00" >> "$DLOG"
fi
# Style lint (GM-10, log only): count notes where a source/note/article is the subject of a verb a person does
# ("The new source answers the audit question directly"). Never edits notes. Appends to ~/.cache/kg-wiki/style-lint.log.
nice -n 10 python3 "$REPO/pipeline/style_lint.py" >> "$KG_CACHE/style-lint.out" 2>&1 || true
exit 0
