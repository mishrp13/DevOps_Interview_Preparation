# You are working as a DevOps engineer. Your manager asks you to write a Python script that monitors disk usage across multiple Linux servers.

# You receive the following data:
# servers = {    "web01": 65,    "web02": 92,    "db01": 78,    "db02": 45,    "app01": 88}



# The numbers represent disk usage percentages.

# Your tasks:
# 1. Use a for loop to check each server.
# 2. If disk usage is above 90%, print "CRITICAL ALERT".
# 3. If disk usage is above 80%, print "WARNING".
# 4. Otherwise, print "Disk usage normal".
# 5. Count how many servers have critical disk usage.
# 6. At the end, print the total number of critical servers.


servers = {
    "web01": 65,
    "web02": 92,
    "db01": 78,
    "db02": 45,
    "app01": 88
}

count = 0

for server, disk_usage in servers.items():

    if disk_usage > 90:
        count += 1
        print(f"{server}: CRITICAL ALERT")

    elif disk_usage > 80:
        print(f"{server}: WARNING")

    else:
        print(f"{server}: Disk usage normal")

print(f"\nTotal critical servers: {count}")
