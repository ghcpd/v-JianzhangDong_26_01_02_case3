"""Automatic test executor.

- Detects OS / Docker
- Runs the appropriate test script
- Writes logs to logs/test_run.log with timestamp and a final status line
"""
from __future__ import annotations

import datetime
import os
import platform
import shlex
import subprocess
from pathlib import Path
from typing import List


LOG_PATH = Path("logs") / "test_run.log"
TIMEFMT = "%Y-%m-%d %H:%M:%S"


def _detect_runner() -> List[str]:
    # Docker detection (best-effort)
    if Path("/.dockerenv").exists() or os.environ.get("INSIDE_DOCKER"):
        return ["/bin/sh", "-c", "pytest -q"]
    system = platform.system().lower()
    if system == "windows":
        return ["cmd.exe", "/c", "run_test.bat"]
    return ["/bin/bash", "-lc", "./run_test.sh"]


def _log(msg: str) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.datetime.utcnow().strftime(TIMEFMT)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(f"[{ts}] {msg}\n")


def main(timeout: int = 300) -> int:
    runner = _detect_runner()
    _log("Starting test run: %s" % (" ".join(shlex.quote(x) for x in runner)))
    try:
        proc = subprocess.run(runner, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        out = proc.stdout.decode(errors="replace")
        for line in out.splitlines():
            _log(line)
        if proc.returncode == 0:
            _log("TEST PASSED")
            return 0
        _log("TEST FAILED")
        return proc.returncode or 1
    except subprocess.TimeoutExpired as exc:
        _log(f"TEST FAILED (timeout): {exc}")
        return 2
    except Exception as exc:
        _log(f"TEST FAILED (error): {exc}")
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
