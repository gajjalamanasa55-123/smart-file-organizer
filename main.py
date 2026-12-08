
import os
import shutil

def organize_files(folder_path):

    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".doc"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Audio": [".mp3", ".wav"],
        "Python": [".py"],
        "Excel": [".xlsx", ".csv"]
    }

    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()

            category = "Others"

            for folder, extensions in categories.items():
                if extension in extensions:
                    category = folder
                    break

            destination = os.path.join(folder_path, category)
            os.makedirs(destination, exist_ok=True)

            new_path = os.path.join(destination, filename)

            if not os.path.exists(new_path):
                shutil.move(file_path, new_path)

    print("Files organized successfully!")

folder = input("Enter folder path: ")

if os.path.isdir(folder):
    organize_files(folder)
else:
    print("Invalid folder path!")
