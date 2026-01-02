#!/usr/bin/env python3
"""Detect environment and run the appropriate test script, logging output and final status."""
import os
import sys
import subprocess
from datetime import datetime
import platform

LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
LOG_FILE = os.path.join(LOG_DIR, 'test_run.log')


def is_docker() -> bool:
    if os.path.exists('/.dockerenv'):
        return True
    try:
        with open('/proc/1/cgroup', 'rt') as fh:
            data = fh.read()
            if 'docker' in data or 'kubepods' in data:
                return True
    except Exception:
        pass
    return False


def run_cmd(cmd, shell=False):
    proc = subprocess.run(cmd, shell=shell, capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


def ensure_log_dir():
    os.makedirs(LOG_DIR, exist_ok=True)


def timestamp() -> str:
    return datetime.utcnow().isoformat() + 'Z'


def main():
    ensure_log_dir()
    env = 'docker' if is_docker() else platform.system().lower()
    if env == 'windows':
        script = os.path.join(os.path.dirname(__file__), 'run_test.bat')
        cmd = [script]
        shell = True
    else:
        script = os.path.join(os.path.dirname(__file__), 'run_test.sh')
        cmd = ['bash', script]
        shell = False

    start = timestamp()
    with open(LOG_FILE, 'a', encoding='utf-8') as logf:
        logf.write(f"[{start}] Running tests in environment: {env}\n")

        ret, out, err = run_cmd(cmd, shell=shell)

        logf.write(out)
        if err:
            logf.write('\nSTDERR:\n')
            logf.write(err)

        final = 'TEST PASSED' if ret == 0 else 'TEST FAILED'
        logf.write(f"\n[{timestamp()}] {final} (exit_code={ret})\n")

    # Also print final status and exit with same code for CI
    print(final)
    sys.exit(ret)


if __name__ == '__main__':
    main()
