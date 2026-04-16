from pathlib import Path
import shutil
import time

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# Your Downloads folder
DOWNLOADS = Path.home() / "Downloads"

# Target folders INSIDE Downloads
FOLDERS = {
    "images": DOWNLOADS / "Downloaded Images",
    "videos": DOWNLOADS / "Downloaded Videos",
    "audio": DOWNLOADS / "Downloaded Audio",
}

# File type rules
EXTENSIONS = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".heic"],
    "videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".webm"],
    "audio": [".mp3", ".wav", ".aac", ".flac", ".m4a"],
}


def get_category(file: Path):
    ext = file.suffix.lower()
    for category, ext_list in EXTENSIONS.items():
        if ext in ext_list:
            return category
    return None


def move_file(file: Path):
    if not file.exists() or not file.is_file():
        return

    category = get_category(file)
    if not category:
        return  # ignore other file types

    destination_folder = FOLDERS[category]
    destination_folder.mkdir(exist_ok=True)

    destination = destination_folder / file.name
    # Avoid overwriting
    counter = 1
    while destination.exists():
        destination = destination_folder / f"{file.stem}_{counter}{file.suffix}"
        counter += 1

    try:
        shutil.move(str(file), str(destination))
        print(f"Moved {file.name} → {destination_folder.name}")
    except Exception as e:
        print(f"Error: {e}")


class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        # Wait for download to finish
        time.sleep(2)

        move_file(file_path)


if __name__ == "__main__":
    observer = Observer()
    observer.schedule(Handler(), str(DOWNLOADS), recursive=False)
    observer.start()

    print("Watching Downloads folder...")
    print("Sorting into Images / Videos / Audio")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
