# Write a Python script to monitor CPU utilization across multiple Linux servers. The script should:
# 1. Collect CPU usage from multiple servers.
# 2. Identify servers with critical CPU usage.
# 3. Identify servers with warning CPU usage.
# 4. Count critical, warning, and healthy servers.
# 5. Display a monitoring report.




# CPU Monitoring Across Multiple Servers

servers = {
    "server-01": 35,
    "server-02": 65,
    "server-03": 92,
    "server-04": 45,
    "server-05": 85
}

critical_count = 0
warning_count = 0
healthy_count = 0

for server, cpu in servers.items():

    if cpu > 80:
        status = "CRITICAL"
        critical_count += 1

    elif cpu >= 60:
        status = "WARNING"
        warning_count += 1

    else:
        status = "HEALTHY"
        healthy_count += 1

    print(f"{server} : CPU = {cpu}% : {status}")

print("\n----- CPU MONITORING SUMMARY -----")

print("Critical Servers:", critical_count)
print("Warning Servers:", warning_count)
print("Healthy Servers:", healthy_count)



#--------------------------------------------



import psutil

# Get memory utilization
memory = psutil.virtual_memory()

ram_usage = memory.percent

print("RAM Utilization:", ram_usage, "%")

if ram_usage > 80:
    print("CRITICAL: RAM usage is above 80%")

else:
    print("HEALTHY: RAM usage is normal")

