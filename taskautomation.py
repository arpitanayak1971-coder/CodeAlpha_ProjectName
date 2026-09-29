# Task Automation with Python
# Move all JPG files from one folder to another folder
# CodeAlpha Python Internship
import numpy as np
import os
import shutil
print("======================================")
print("      TASK AUTOMATION PROGRAM")
print("======================================")

# Ask the user for the source folder
source_folder = input("Enter the Source Folder Path: ")

# Ask the user for the destination folder
destination_folder = input("Enter the Destination Folder Path: ")

# Check whether source folder exists
if not os.path.exists(source_folder):
    print("Source folder does not exist.")

# Check whether destination folder exists
elif not os.path.exists(destination_folder):
    print("Destination folder does not exist.")

else:

    # Counter to count moved files
    moved_files = 0

    # Read all files from source folder
    file_list = os.listdir(source_folder)

    # Go through every file
    for file_name in file_list:

        # Check if file is JPG
        if file_name.lower().endswith(".jpg"):

            # Full path of source file
            source_file = os.path.join(source_folder, file_name)

            # Full path of destination file
            destination_file = os.path.join(destination_folder, file_name)

            # Move the file
            shutil.move(source_file, destination_file)

            print(file_name, "moved successfully.")

            moved_files = moved_files + 1

    print()
    print("======================================")
    print("Automation Completed")
    print("======================================")
    print("Total JPG files moved :", moved_files)

    if moved_files == 0:
        print("No JPG files were found in the source folder.")

print("\nThank you for using this program!")
