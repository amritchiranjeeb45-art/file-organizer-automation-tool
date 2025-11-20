import os
import shutil
from colorama import Fore, Style, init

init(autoreset=True)

FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".xlsx", ".txt", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac"]
}

def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize(folder):
    log_path = os.path.join(folder, "log.txt")
    with open(log_path, "w") as log:

        for filename in os.listdir(folder):
            filepath = os.path.join(folder, filename)

            if os.path.isfile(filepath):
                extension = os.path.splitext(filename)[1]
                category = get_category(extension)

                category_folder = os.path.join(folder, category)
                os.makedirs(category_folder, exist_ok=True)

                new_path = os.path.join(category_folder, filename)
                shutil.move(filepath, new_path)

                print(Fore.GREEN + f"Moved: {filename} → {category}")
                log.write(f"Moved: {filename} → {category}\n")

    print(Style.BRIGHT + Fore.CYAN + "\nOrganizing completed successfully!")

if __name__ == "__main__":
    folder = input("Enter the folder path to organize: ").strip()
    if os.path.isdir(folder):
        organize(folder)
    else:
        print(Fore.RED + "Invalid folder path!")
