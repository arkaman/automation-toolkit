import os
import sys

def rename_files(folder, base_name):
    if not os.path.exists(folder):
        print(f"Error: Folder '{folder}' does not exist.")
        return

    files = sorted(os.listdir(folder))

    if not files:
        print("No files found in the folder.")
        return

    for i, file in enumerate(files, start=1):
        old_path = os.path.join(folder, file)

        # Skip directories
        if not os.path.isfile(old_path):
            continue

        ext = os.path.splitext(file)[1]
        new_name = f"{base_name}_{i}{ext}"
        new_path = os.path.join(folder, new_name)

        # Avoid overwriting
        if os.path.exists(new_path):
            print(f"Skipping '{file}' → '{new_name}' (already exists)")
            continue

        os.rename(old_path, new_path)
        print(f"Renamed: {file} → {new_name}")

    print("Done.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python rename.py <folder> <base_name>")
        sys.exit(1)

    folder = sys.argv[1]
    base_name = sys.argv[2]

    rename_files(folder, base_name)