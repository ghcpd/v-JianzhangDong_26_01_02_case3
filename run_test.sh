#!/usr/bin/env bash
set -euo pipefail

# Use `python -m pytest` so the repository root is on sys.path when running
python -m pytest -q
exit $?
