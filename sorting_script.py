import os, shutil

# Path where your unsorted files are
path = r"D:/SOHAN/Automatic_file_sorting"

# Folder where sorted files will go
sorted_path = os.path.join(path, "sorted_files")

# Make sure destination folders exist
folder_names = ["csv files", "text documents", "png images"]
for folder in folder_names:
    folder_path = os.path.join(sorted_path, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Get all files from main folder (not sorted_files itself)
file_names = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

# Move files
for file in file_names:
    if file.endswith(".csv"):
        shutil.move(
            os.path.join(path, file), os.path.join(sorted_path, "csv files", file)
        )

    elif file.endswith(".png") or file.endswith(".jpeg") or file.endswith(".jpg"):
        shutil.move(
            os.path.join(path, file), os.path.join(sorted_path, "png images", file)
        )

    elif file.endswith(".txt"):
        shutil.move(
            os.path.join(path, file), os.path.join(sorted_path, "text documents", file)
        )

    else:
        print("This file type is not included:", file)
