# Monitor server uptime and identify servers with uptime below 24 hours.


import subprocess

# List of servers
servers = ["server1", "server2", "server3"]

for server in servers:
    try:
        result = subprocess.run(
            ["ssh", server, "cat /proc/uptime"],
            capture_output=True,
            text=True,
            check=True
        )

        # Get uptime in seconds
        uptime_seconds = float(result.stdout.split()[0])

        # Convert seconds into hours
        uptime_hours = uptime_seconds / 3600

        if uptime_hours < 24:
            print(f"{server}: ALERT - Uptime below 24 hours ({uptime_hours:.2f} hours)")
        else:
            print(f"{server}: OK - Uptime is {uptime_hours:.2f} hours")

    except subprocess.CalledProcessError:
        print(f"{server}: ERROR - Unable to check uptime")
