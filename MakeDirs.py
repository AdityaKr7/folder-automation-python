# This script creates a series of numbered folders within a parent directory.(Windows) 
# It demonstrates basic file system operations using Python's 'os' module.

import os

# Define and create the parent directory.
os.mkdir("Dirs")

# Generates 100 sequentially numbered directories based on user input.
folder_prifix = input("Enter the prefix for your folders: ")


# Loop to create 100 folders. (You can change range as your need.)
for i in range(100):
    
    if i<9:
        os.mkdir(f"Dirs\\{folder_prifix} 0{i+1}")

    else:
        os.mkdir(f"Dirs\\{folder_prifix} {i+1}")
