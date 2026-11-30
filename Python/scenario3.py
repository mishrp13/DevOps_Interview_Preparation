# Your production Linux server is running an application. Suddenly, CPU utilization reaches 95%.

# How would you write a Python script to:
# 1. Monitor CPU utilization continuously.
# 2. Check whether CPU usage exceeds 80%.
# 3. Print an alert if CPU usage is above 80%.
# 4. Continue monitoring every 10 seconds.
# Interview expectation: Use Python's psutil module.

# Try writing the code yourself. I'll review your answer like a technical interviewer.


import psutil
import time
     
CPU_THRESHOLD = 80

def cpu_usage():

    while True:
        cpu = psutil.cpu_percent(interval=1)

        if cpu > CPU_THRESHOLD:
            print(f"ALERT: CPU usage {cpu}% is greater than {CPU_THRESHOLD}%")
        else:
            print(f"CPU usage {cpu}% is normal")

        time.sleep(10)

cpu_usage()