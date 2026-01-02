import os
import platform
import subprocess
import sys
from datetime import datetime

def detect_environment():
    system = platform.system().lower()
    if system == "windows":
        return "windows"
    elif system in ["linux", "darwin"]:
        return "linux"
    else:
        return "unknown"

def run_tests(env):
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "test_run.log")
    
    with open(log_file, "w") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"Test run started at {timestamp}\n")
        
        if env == "windows":
            script = "run_test.bat"
        elif env == "linux":
            script = "./run_test.sh"
        else:
            log.write("Unknown environment\n")
            log.write("TEST FAILED\n")
            return False
        
        try:
            result = subprocess.run([script], capture_output=True, text=True, cwd=os.getcwd())
            log.write(result.stdout)
            log.write(result.stderr)
            if result.returncode == 0:
                log.write("TEST PASSED\n")
                return True
            else:
                log.write("TEST FAILED\n")
                return False
        except Exception as e:
            log.write(f"Error running tests: {e}\n")
            log.write("TEST FAILED\n")
            return False

if __name__ == "__main__":
    env = detect_environment()
    success = run_tests(env)
    sys.exit(0 if success else 1)