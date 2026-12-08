# Create a Python script to check whether a list of required directories exists.


import os

# List of required directories
required_dirs = [
    "/home/devops/logs",
    "/home/devops/backup",
    "/home/devops/scripts",
    "/tmp/deployment"
]

# Check whether directories exist
for directory in required_dirs:
    if os.path.isdir(directory):
        print(f"SUCCESS: Directory exists - {directory}")
    else:
        print(f"ERROR: Directory does not exist - {directory}")


        
