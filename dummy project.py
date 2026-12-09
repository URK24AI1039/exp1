import os
import shutil
from pathlib import Path

# Define categories and their matching file extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg", ".deb"]
}

def organize_folder(target_dir):
    folder_path = Path(target_dir)

    if not folder_path.exists():
        print(f"Error: The folder '{target_dir}' does not exist.")
        return

    moved_count = 0

    for item in folder_path.iterdir():
        # Skip existing folders
        if item.is_dir():
            continue

        file_ext = item.suffix.lower()
        destination_folder = "Others"

        # Match file extension to a category
        for category, extensions in FILE_CATEGORIES.items():
            if file_ext in extensions:
                destination_folder = category
                break

        # Create the category subfolder if it doesn't exist yet
        target_subfolder = folder_path / destination_folder
        target_subfolder.mkdir(exist_ok=True)

        # Handle duplicate filenames safely
        destination_path = target_subfolder / item.name
        counter = 1
        while destination_path.exists():
            new_name = f"{item.stem}_{counter}{item.suffix}"
            destination_path = target_subfolder / new_name
            counter += 1

        # Move the file
        shutil.move(str(item), str(destination_path))
        print(f"Moved: {item.name} -> {destination_folder}/")
        moved_count += 1

    print(f"\nDone! Organized {moved_count} files.")

if __name__ == "__main__":
    # Automatically points to your system's default Downloads folder
    downloads_folder = Path.home() / "Downloads"
   
    print(f"Target folder: {downloads_folder}")
    confirm = input("Do you want to organize this folder? (yes/no): ").strip().lower()
   
    if confirm == "yes":
        organize_folder(downloads_folder)
    else:
        print("Operation cancelled.")