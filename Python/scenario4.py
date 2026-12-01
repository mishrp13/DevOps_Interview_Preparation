# You are a DevOps engineer monitoring 5 servers.

# You receive the following server statuses:
# servers = ["running", "stopped", "running", "failed", "running"]



# Your task:

# Write a Python program that:
# 1. Counts how many servers are running.
# 2. Counts how many servers are stopped.
# 3. Counts how many servers have failed.
# 4. If any server has failed, print "ALERT: Server failure detected!".
# 5. Otherwise, print "All servers are healthy".




servers = ["running", "stopped", "running", "failed", "running"]

failed = 0
running = 0
stopped = 0

for server in servers:

    if server == "stopped":
        stopped += 1

    elif server == "running":
        running += 1

    elif server == "failed":
        failed += 1

print("Running servers:", running)
print("Stopped servers:", stopped)
print("Failed servers:", failed)

if failed > 0:
    print("ALERT: Server failure detected!")
else:
    print("All servers are healthy")
