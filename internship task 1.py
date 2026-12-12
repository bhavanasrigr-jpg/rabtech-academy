```python
import platform
import shutil
import os
import json
import sys

# 1. Python Version
python_version = platform.python_version()

# 2. Disk Space
disk = shutil.disk_usage("C:/")
free_space = round(disk.free / (1024 ** 3), 2)

# 3. Environment Variables
environment = {
    "PATH": os.environ.get("PATH") is not None,
    "HOME": os.environ.get("USERPROFILE") is not None
}

# 4. Developer Tools
tools = ["git", "java", "node", "npm", "docker"]

tool_status = {}

for tool in tools:
    tool_status[tool] = shutil.which(tool) is not None

# 5. Overall Status
if all(tool_status.values()) and free_space >= 2:
    status = "HEALTHY"
else:
    status = "WARNING"

# 6. Create Report
report = {
    "Python Version": python_version,
    "Free Disk Space (GB)": free_space,
    "Environment Variables": environment,
    "Developer Tools": tool_status,
    "Overall Status": status
}

# 7. Display Human-Readable Report
print("\n===== DEVELOPER HEALTH REPORT =====")

print("Python Version:", python_version)
print("Free Disk Space:", free_space, "GB")

print("\nEnvironment Variables:")
for key, value in environment.items():
    print(key, ":", "Configured" if value else "Missing")

print("\nDeveloper Tools:")
for key, value in tool_status.items():
    print(key, ":", "Installed" if value else "Not Installed")

print("\nOverall Status:", status)

# 8. Save JSON Report
with open("health_report.json", "w") as file:
    json.dump(report, file, indent=4)

print("\nJSON report saved successfully!")

# 9. Exit Codes
if status == "HEALTHY":
    sys.exit(0)
else:
    sys.exit(1)
```
