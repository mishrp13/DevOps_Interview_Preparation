# Suppose you are a System Administrator responsible for monitoring 10 Linux servers in an organization's production environment.

# You need to monitor RAM utilization across all servers. If any server uses more than 80% of its total RAM, the script should:
# - Identify the server name and IP address.
# - Calculate RAM utilization percentage.
# - Display servers exceeding 80% memory usage.
# - Generate a warning alert.
# - Display a healthy status for servers below the threshold.

# Library	Purpose	                    Example
# psutil	Monitor server performance	RAM, CPU, disk
# socket	Get network/server identity	Hostname, IP address



import psutil
import socket
from datetime import datetime

# Memory threshold
THRESHOLD = 80

def monitor_memory():

    # Get server hostname
    hostname = socket.gethostname()

    # Get server IP address
    ip_address = socket.gethostbyname(hostname)

    # Get memory information
    memory = psutil.virtual_memory()

    # Calculate memory utilization
    total_ram = memory.total / (1024 ** 3)
    used_ram = memory.used / (1024 ** 3)
    memory_usage = memory.percent

    print("=" * 50)
    print("SERVER MEMORY MONITORING REPORT")
    print("=" * 50)

    print(f"Date       : {datetime.now()}")
    print(f"Server     : {hostname}")
    print(f"IP Address : {ip_address}")
    print(f"Total RAM  : {total_ram:.2f} GB")
    print(f"Used RAM   : {used_ram:.2f} GB")
    print(f"RAM Usage  : {memory_usage}%")

    # Check memory threshold
    if memory_usage > THRESHOLD:

        print("\nWARNING: HIGH MEMORY UTILIZATION!")
        print("Server RAM usage is above 80%.")

    else:

        print("\nSTATUS: HEALTHY")
        print("Server memory utilization is normal.")

    print("=" * 50)


# Execute monitoring
if __name__ == "__main__":
    monitor_memory()
