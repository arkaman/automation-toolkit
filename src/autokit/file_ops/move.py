import os
import shutil
import sys

def move_files(source_folder, extensions, target_folder):
    if not os.path.exists(source_folder):
        print("Source folder does not exist.")
        return

    os.makedirs(target_folder, exist_ok=True)

    for file in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file)

        if not os.path.isfile(file_path):
            continue

        if any(file.lower().endswith(ext.lower()) for ext in extensions):
            dest_path = os.path.join(target_folder, file)

            if os.path.exists(dest_path):
                print(f"Skipping {file}, already exists in target.")
                continue

            shutil.move(file_path, dest_path)
            print(f"Moved: {file} → {target_folder}")

    print("Done.")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python move.py <source_folder> <extensions> <target_folder>")
        sys.exit(1)

    source_folder = sys.argv[1]
    extensions = sys.argv[2].split(",")
    target_folder = sys.argv[3]

    move_files(source_folder, extensions, target_folder)