# Check whether multiple Linux services are running or stopped.


import subprocess

services = ["ssh", "cron", "docker", "nginx"]

for service in services:
    try:
        result = subprocess.run(
            ["systemctl", "is-active", service],
            capture_output=True,
            text=True,
            check=False
        )

        status = result.stdout.strip()

        if status == "active":
            print(f"{service}: RUNNING")
        elif status == "inactive":
            print(f"{service}: STOPPED")
        else:
            print(f"{service}: UNKNOWN ({status})")

    except Exception as e:
        print(f"{service}: ERROR - {e}")
