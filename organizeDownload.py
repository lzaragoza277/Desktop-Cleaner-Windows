from pathlib import Path
import shutil

DOWNLOADS = Path.home() / "Downloads"

FOLDERS = {
    "images": DOWNLOADS / "Downloaded Images",
    "videos": DOWNLOADS / "Downloaded Videos",
    "audio": DOWNLOADS / "Downloaded Audio",
    "pdfs": DOWNLOADS / "Downloaded Pdfs",
    "microsoft": DOWNLOADS / "Downloaded Microsoft Files",
}

EXTENSIONS = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".heic"],
    "videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".webm"],
    "audio": [".mp3", ".wav", ".aac", ".flac", ".m4a"],
    "pdfs": [".pdf"],
    "microsoft": [".doc", ".docx", ".xls", ".xlsx", ".xlsm", ".ppt", ".pptx"],
}


def get_category(file_path: Path):
    ext = file_path.suffix.lower()
    for category, ext_list in EXTENSIONS.items():
        if ext in ext_list:
            return category
    return None


def get_unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_destination = destination.parent / f"{destination.stem}_{counter}{destination.suffix}"
        if not new_destination.exists():
            return new_destination
        counter += 1


def move_existing_files():
    for folder in FOLDERS.values():
        folder.mkdir(parents=True, exist_ok=True)

    for item in DOWNLOADS.iterdir():
        if item.is_dir():
            continue

        category = get_category(item)
        if not category:
            print(f"Skipped: {item.name}")
            continue

        destination = FOLDERS[category] / item.name
        destination = get_unique_destination(destination)

        try:
            shutil.move(str(item), str(destination))
            print(f"Moved: {item.name} -> {FOLDERS[category].name}")
        except Exception as e:
            print(f"Error moving {item.name}: {e}")


if __name__ == "__main__":
    move_existing_files()
    print("Done sorting existing files in Downloads.")
