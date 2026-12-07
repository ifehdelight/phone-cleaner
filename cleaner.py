from pathlib import Path

STORAGE = Path.home() / "storage/shared"

IMAGE_TYPES = {
    ".jpg", ".jpeg", ".png",
    ".webp", ".gif", ".bmp",
    ".heic"
}

def scan_images():
    images = []

    for file in STORAGE.rglob("*"):
        if file.is_file() and file.suffix.lower() in IMAGE_TYPES:
            images.append(file)

    return images


images = scan_images()

print(f"\nFound {len(images)} images.")

for image in images:
    print(image)