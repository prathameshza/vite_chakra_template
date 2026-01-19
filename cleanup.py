import os
import shutil
import subprocess

# Folders to delete
FOLDERS = ["node_modules", "android", "dist"]

def delete_folder(path):
    if os.path.exists(path):
        print(f"Deleting: {path}")
        shutil.rmtree(path, ignore_errors=True)
        print(f"✔ Deleted: {path}")
    else:
        print(f"✘ Skip (not found): {path}")

def main():
    root = os.path.dirname(os.path.abspath(__file__))  # script's directory

    print("\n=== Cleanup Script ===")
    # Clean npm cache before deleting node_modules
    print("Running: npm cache clean --force")
    try:
        subprocess.run(["npm", "cache", "clean", "--force"], check=True)
        print("✔ npm cache cleaned")
    except Exception as e:
        print(f"✘ Failed to clean npm cache: {e}")
    for folder in FOLDERS:
        folder_path = os.path.join(root, folder)
        delete_folder(folder_path)

    print("\nCleanup completed.\n")

if __name__ == "__main__":
    main()
