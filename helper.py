import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_ROOT = os.path.join(PROJECT_ROOT, "src")

OUTPUT_FILE = os.path.join(PROJECT_ROOT, "collections.txt")

# Files inside src/ (optional but kept from original)
TARGET_FILES = ["App.tsx", "main.tsx"]

# Files in project root
EXTRA_FILES = ["vite.config.ts"]

VALID_EXTENSIONS = (".ts", ".tsx")


def write_header(f):
    f.write("Project Root Path\n")
    f.write(f"{PROJECT_ROOT}\n\n")


def write_file_section(f, path):
    f.write("File Path\n")
    f.write(f"{path}\n\n")

    f.write("File Contents\n")
    try:
        with open(path, "r", encoding="utf-8") as fp:
            f.write(fp.read())
    except Exception as e:
        f.write(f"[ERROR READING FILE: {e}]")

    f.write("\n\n")


def collect_files():
    collected = []

    # Add EXTRA top-level project files
    for filename in EXTRA_FILES:
        full_path = os.path.join(PROJECT_ROOT, filename)
        if os.path.isfile(full_path):
            collected.append(full_path)

    # Add target files inside src/
    for filename in TARGET_FILES:
        full_path = os.path.join(SRC_ROOT, filename)
        if os.path.isfile(full_path):
            collected.append(full_path)

    # Walk entire src directory, collect .ts and .tsx files
    for root, _, files in os.walk(SRC_ROOT):
        for file in files:
            if file.endswith(VALID_EXTENSIONS):
                full_path = os.path.join(root, file)
                collected.append(full_path)

    return collected


def main():
    files = collect_files()

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        write_header(f)

        for path in files:
            write_file_section(f, path)

    print("✔ collections.txt generated successfully.")


if __name__ == "__main__":
    main()
