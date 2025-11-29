from pathlib import Path
import sys
import shutil

def backup(source_dir, destination_dir):
    source = Path(source_dir)
    destination = Path(destination_dir)

    if not source.exists():
        print(f"Error: Source directory '{source}' does not exist.")
        sys.exit(1)
    destination.mkdir(parents=True, exist_ok=True)
    for item in source.iterdir():
        dest_item = destination / item.name
        try:
            if item.is_dir():
                shutil.copytree(item, dest_item, dirs_exist_ok=True)
            else:
                shutil.copy2(item, dest_item)

            print(f"Backed up: {item.name}")

        except Exception as e:
            print(f"Failed to back up {item.name}: {e}")

    print("\nBackup completed successfully.")


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python backup.py <source_directory> <destination_directory>")
        sys.exit(1)

    source_directory = sys.argv[1]
    destination_directory = sys.argv[2]

    backup(source_directory, destination_directory)
