# Juspay Hiring Challenge
# Week 1 - Environment Verification

import sys
import subprocess

print("====================================")
print("JUSPAY HIRING CHALLENGE")
print("WEEK 1 - ENVIRONMENT VERIFICATION")
print("====================================")

# Check Python
print("\nPython Verification")
print("Python Version:", sys.version)
print("Python Executable:", sys.executable)

# Check Git
print("\nGit Verification")

try:
    result = subprocess.run(
        ["git", "--version"],
        capture_output=True,
        text=True,
        check=True
    )
    print("Git:", result.stdout.strip())
    print("Git is installed successfully.")

except Exception as error:
    print("Git verification failed:", error)

print("\nEnvironment verification completed.")