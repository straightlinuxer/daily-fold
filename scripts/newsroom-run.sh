#!/usr/bin/env bash
# Daily Fold autonomous cycle: scout -> agent writes/verifies -> publish.
# Invoked by the systemd user timer (systemd/dailyfold.timer) or by hand.
set -euo pipefail
cd "$(dirname "$0")/.."
LOG="data/newsroom.log"
mkdir -p data
{
  echo "=== $(date -Is) cycle start ==="
  python3 scripts/scout.py
  if command -v opencode >/dev/null 2>&1; then
    # Headless agent run: it reads NEWSROOM.md + data/candidates.json, verifies
    # with web fetch/search, writes posts/*.md, updates data/posts.json.
    opencode run "You are the Daily Fold newsroom. Follow NEWSROOM.md exactly. Run scripts/scout.py if data/candidates.json is stale, pick 3-5 undone stories from data/candidates.json, verify each against >=2 fetched sources, write original posts/*.md, update data/posts.json, then run scripts/publish.sh. If nothing passes the editor check, publish nothing and say why." || echo "agent run failed (newsroom will retry next cycle)"
  else
    echo "opencode CLI not on PATH - candidates scouted; run the newsroom manually per NEWSROOM.md"
  fi
} >>"$LOG" 2>&1
tail -5 "$LOG"
