#!/usr/bin/env bash
set -euo pipefail
mkdir -p logs
LOGFILE=logs/test_run.log
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "[$TS] Running pytest" >> "$LOGFILE"
if pytest -q | tee -a "$LOGFILE"; then
  echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] TEST PASSED" >> "$LOGFILE"
  exit 0
else
  echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] TEST FAILED" >> "$LOGFILE"
  exit 1
fi
