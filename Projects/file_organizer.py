import os
import shutil

# Path to the folder you want to organize
folder_path = input("Enter the path to the folder you want to organize: ").strip()


# File type categories
file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Videos": [".mp4", ".mov"]
}

# Loop through files
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get file extension
    _, extension = os.path.splitext(file)

    # Move file to correct folder
    for folder_name, extensions in file_types.items():
        if extension.lower() in extensions:
            target_folder = os.path.join(folder_path, folder_name)

            # Create folder if it doesn't exist
            if not os.path.exists(target_folder):
                os.makedirs(target_folder)

            # Move file
            shutil.move(file_path, os.path.join(target_folder, file))
            break