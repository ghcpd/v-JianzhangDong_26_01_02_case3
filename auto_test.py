"""auto_test.py
Detect environment, run the appropriate test script, and write logs to logs/test_run.log
"""
import os
import sys
import subprocess
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "test_run.log")


def _ensure_log_dir():
    os.makedirs(LOG_DIR, exist_ok=True)


def _is_docker() -> bool:
    # common heuristics
    if os.path.exists("/.dockerenv"):
        return True
    try:
        with open("/proc/self/cgroup", "r") as fh:
            return any("docker" in line or "kubepods" in line for line in fh)
    except Exception:
        return False


def run_tests() -> int:
    _ensure_log_dir()
    if os.name == "nt":
        cmd = ["cmd", "/c", "run_test.bat"]
    elif _is_docker():
        cmd = ["/bin/sh", "-c", "pytest -q"]
    else:
        cmd = ["/bin/sh", "-c", "./run_test.sh"]

    start = datetime.utcnow().isoformat() + "Z"
    with open(LOG_FILE, "a", encoding="utf-8") as out:
        out.write(f"\n=== TEST RUN START: {start} ===\n")
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        out.write(proc.stdout)
        status_line = "TEST PASSED" if proc.returncode == 0 else "TEST FAILED"
        out.write(f"\n{status_line}\n")
    return proc.returncode


if __name__ == "__main__":
    rc = run_tests()
    sys.exit(rc)
