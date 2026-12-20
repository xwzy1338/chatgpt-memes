"""Update the meme index from images in the category folders."""
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "memes.json"
BASE_URL = "https://raw.githubusercontent.com/xwzy1338/chatgpt-memes/main/"
CATEGORIES = ("roast", "laugh", "shocked", "speechless", "approve", "sad", "cursed")
EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp"}


def main():
    previous = json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else []
    tags_by_path = {entry["path"]: entry["tags"] for entry in previous}
    entries = []
    for category in CATEGORIES:
        for image in sorted((ROOT / category).rglob("*")):
            if not image.is_file() or image.suffix.lower() not in EXTENSIONS:
                continue
            path = image.relative_to(ROOT).as_posix()
            entries.append({
                "path": path,
                "filename": image.name,
                "category": category,
                "tags": tags_by_path.get(path, []),
                "raw_url": BASE_URL + quote(path),
            })
    INDEX.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8")
    print(f"Indexed {len(entries)} images.")


if __name__ == "__main__":
    main()
