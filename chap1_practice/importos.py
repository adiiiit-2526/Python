from pathlib import Path

# Specify the directory path
path = Path("D:/C++")

# Go through each item present inside the directory
for item in path.iterdir():

    # Check if the item is a file
    if item.is_file():
        print("File:", item)

    # Check if the item is a folder
    elif item.is_dir():
        print("Folder:", item)