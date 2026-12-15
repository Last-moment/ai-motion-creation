"""Resolve Windows font locations at runtime. Keep machine paths out of the font table."""
import json
import os
from pathlib import Path

FONT_DIRS = {
    "system": Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
    "user": Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "Microsoft" / "Windows" / "Fonts",
}
INDEX = Path(__file__).with_name("fonts_index.json")


def read_index(path=INDEX):
    file = Path(path)
    if not file.is_file():
        return []
    rows = json.loads(file.read_text(encoding="utf-8-sig"))
    output = []
    for filename, family, style, location in rows:
        if location not in FONT_DIRS or Path(filename).name != filename:
            continue
        folder = FONT_DIRS[location]
        if (folder / filename).is_file():
            output.append((filename, family, style, str(folder)))
    return output
