# Write a Python script to check whether a Linux server is reachable or not using its IP address.

# Requirements:
# 1. Accept an IP address as input.
# 2. Use the subprocess module to execute the Linux ping command.
# 3. If the server is reachable, print "Server is UP".
# 4. Otherwise, print "Server is DOWN".
# Bonus: How would you modify this script to check the availability of 100 servers from a list of IP addresses?


# import subprocess

# def check_server(ip):

#     try:
#         result = subprocess.run(
#             ["ping", "-c", "4", ip],
#             stdout=subprocess.PIPE,
#             stderr=subprocess.PIPE
#         )

#         if result.returncode == 0:
#             print("Server is UP")
#         else:
#             print("Server is DOWN")

#     except Exception as e:
#         print("Error:", e)


# check_server("8.8.8.8")


import subprocess
from concurrent.futures import ThreadPoolExecutor

ip_list = [
    "8.8.8.8",
    "1.1.1.1",
    "192.168.1.10",
    "192.168.1.20"
]

def check_server(ip):
    try:
        result = subprocess.run(
            ["ping", "-c", "2", "-W", "2", ip],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        if result.returncode == 0:
            print(f"{ip} - Server is UP")
        else:
            print(f"{ip} - Server is DOWN")

    except Exception as e:
        print(f"{ip} - Error: {e}")


with ThreadPoolExecutor(max_workers=10) as executor:
    executor.map(check_server, ip_list)