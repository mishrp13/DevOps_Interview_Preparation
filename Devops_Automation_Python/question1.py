
servers = {
    "web01": 65,
    "web02": 92,
    "db01": 78,
    "db02": 45,
    "app01": 88
}

# Initialize critical server counter
critical_count = 0

# Check disk usage of each server
for server, usage in servers.items():

    if usage > 90:
        print(f"{server}: CRITICAL ALERT - Disk usage is {usage}%")
        critical_count += 1

    elif usage > 80:
        print(f"{server}: WARNING - Disk usage is {usage}%")

    else:
        print(f"{server}: Disk usage normal - {usage}%")

# Print total critical servers
print("\nTotal critical servers:", critical_count)
