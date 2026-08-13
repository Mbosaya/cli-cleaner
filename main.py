import os
import shutil
import argparse

# Define default extension mapping rules
EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".json"],
    "Audio_Video": [".mp3", ".mp4", ".wav", ".mkv", ".mov"]
}

def clean_directory(target_path, dry_run=False):
    if not os.path.exists(target_path):
        print(f"Error: The path '{target_path}' does not exist.")
        return

    print(f"\nScanning directory: {target_path}")
    if dry_run:
        print("[DRY RUN MODE - No files will actually be moved]\n")

    files_moved = 0

    # Iterate through files in the target directory
    for filename in os.listdir(target_path):
        file_path = os.path.join(target_path, filename)

        # Skip directories, only process files
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Find which category it belongs to
        target_category = "Others"
        for category, extensions in EXTENSION_MAP.items():
            if ext in extensions:
                target_category = category
                break

        # Create category folder path
        category_folder = os.path.join(target_path, target_category)
        destination_path = os.path.join(category_folder, filename)

        if dry_run:
            print(f"[Would move] {filename} -> {target_category}/")
        else:
            # Create folder if it doesn't exist
            os.makedirs(category_folder, exist_ok=True)
            # Move the file
            shutil.move(file_path, destination_path)
            print(f"[Moved] {filename} -> {target_category}/")
        
        files_moved += 1

    print(f"\nCleanup complete! Total files processed: {files_moved}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A simple CLI tool to organize messy folders.")
    parser.add_argument("path", type=str, help="Path to the directory you want to clean")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")

    args = parser.parse_args()
    clean_directory(args.path, dry_run=args.dry_run)