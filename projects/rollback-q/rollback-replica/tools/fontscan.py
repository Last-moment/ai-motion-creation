"""Build a local Windows font index for scripts/lib.py. No font files are copied."""
import argparse
import json
from pathlib import Path
import sys

from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from font_locations import FONT_DIRS, INDEX


def scan():
    for key, directory in FONT_DIRS.items():
        if not directory.is_dir():
            continue
        for file in sorted(directory.iterdir()):
            if file.suffix.lower() not in (".ttf", ".otf", ".ttc") or not file.is_file():
                continue
            try:
                family, style = ImageFont.truetype(str(file), 20).getname()
            except (OSError, ValueError):
                continue
            yield file.name, family, style, key


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=INDEX)
    args = parser.parse_args()
    if args.out.suffix.lower() != ".json":
        parser.error("--out should name a JSON file")
    records = list(scan())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    print(len(records), "local font entries")
