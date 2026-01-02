#!/usr/bin/env python3
"""
auto_test.py - Automatic test execution script with environment detection
Detects current OS and runs appropriate test scripts, logs results.
"""

import subprocess
import os
import sys
import platform
from datetime import datetime
from pathlib import Path


def detect_environment():
    """
    Detect the current environment (Windows/Linux/Darwin/Docker)
    
    Returns:
        str: Environment type ('Windows', 'Linux', 'Darwin', or 'Docker')
    """
    # Check for Docker environment
    if os.path.exists('/.dockerenv'):
        return 'Docker'
    
    system = platform.system()
    return system


def create_logs_directory():
    """Create logs directory if it doesn't exist"""
    logs_dir = Path('logs')
    logs_dir.mkdir(exist_ok=True)
    return logs_dir


def get_log_file_path():
    """Get the path to the test log file"""
    logs_dir = create_logs_directory()
    return logs_dir / 'test_run.log'


def write_log(message: str, log_file: Path):
    """
    Write message to log file with timestamp
    
    Args:
        message: The message to log
        log_file: Path to the log file
    """
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_message = f"[{timestamp}] {message}"
    
    with open(log_file, 'a') as f:
        f.write(log_message + '\n')
    
    print(log_message)


def run_tests(environment: str) -> bool:
    """
    Run tests based on detected environment
    
    Args:
        environment: The detected environment type
        
    Returns:
        bool: True if tests passed, False otherwise
    """
    log_file = get_log_file_path()
    
    # Clear log file
    with open(log_file, 'w') as f:
        f.write('')
    
    write_log("="*60, log_file)
    write_log(f"Starting test execution - Environment: {environment}", log_file)
    write_log("="*60, log_file)
    
    try:
        if environment == 'Windows':
            write_log("Detected Windows environment", log_file)
            write_log("Running: run_test.bat", log_file)
            
            # Make sure run_test.bat exists
            if not os.path.exists('run_test.bat'):
                write_log("ERROR: run_test.bat not found", log_file)
                write_log("TEST FAILED", log_file)
                return False
            
            # Run batch script using cmd
            result = subprocess.run(
                ['cmd', '/c', 'run_test.bat'],
                capture_output=True,
                text=True
            )
            
        elif environment == 'Docker':
            write_log("Detected Docker environment", log_file)
            write_log("Running: run_test.sh", log_file)
            
            # Make sure run_test.sh exists
            if not os.path.exists('run_test.sh'):
                write_log("ERROR: run_test.sh not found", log_file)
                write_log("TEST FAILED", log_file)
                return False
            
            # Run shell script
            result = subprocess.run(
                ['bash', 'run_test.sh'],
                capture_output=True,
                text=True
            )
            
        else:  # Linux or Darwin (macOS)
            write_log(f"Detected {environment} environment", log_file)
            write_log("Running: run_test.sh", log_file)
            
            # Make sure run_test.sh exists
            if not os.path.exists('run_test.sh'):
                write_log("ERROR: run_test.sh not found", log_file)
                write_log("TEST FAILED", log_file)
                return False
            
            # Run shell script
            result = subprocess.run(
                ['bash', 'run_test.sh'],
                capture_output=True,
                text=True
            )
        
        # Log stdout
        if result.stdout:
            for line in result.stdout.split('\n'):
                if line.strip():
                    write_log(f"STDOUT: {line}", log_file)
        
        # Log stderr
        if result.stderr:
            for line in result.stderr.split('\n'):
                if line.strip():
                    write_log(f"STDERR: {line}", log_file)
        
        # Check return code
        write_log(f"Test script exit code: {result.returncode}", log_file)
        
        if result.returncode == 0:
            write_log("="*60, log_file)
            write_log("TEST PASSED", log_file)
            write_log("="*60, log_file)
            return True
        else:
            write_log("="*60, log_file)
            write_log("TEST FAILED", log_file)
            write_log("="*60, log_file)
            return False
            
    except Exception as e:
        write_log(f"ERROR: {str(e)}", log_file)
        write_log("="*60, log_file)
        write_log("TEST FAILED", log_file)
        write_log("="*60, log_file)
        return False


def main():
    """Main function"""
    print("="*60)
    print("Automatic Test Execution Script")
    print("="*60)
    
    # Detect environment
    environment = detect_environment()
    print(f"Detected environment: {environment}")
    
    # Run tests
    success = run_tests(environment)
    
    log_file = get_log_file_path()
    print(f"\nLog file saved to: {log_file}")
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
