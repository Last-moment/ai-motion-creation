"""Offline repository check. Run using only Python 3.11+ and the standard library."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_EXT = {
    ".flac", ".wav", ".mp3", ".ogg", ".aac", ".m4a", ".mp4", ".mov", ".mkv",
    ".webm", ".avi", ".mpg", ".opus", ".otf", ".ttf", ".ttc", ".woff",
    ".woff2", ".pem", ".pfx", ".key", ".exe", ".dll", ".zip", ".skill",
}
SAMPLE = "docs/entry-silent.mp4"
SAMPLE_HASH = "a880cdd7ef07b5c29c5b4a35c0b8c24ff157b6735a15ee97dd64e0b1dfa3919c"
KNOWN_LOCAL = {".git", ".venv", "__pycache__", ".pytest_cache"}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def manifest(root, filename):
    entries = {}
    canon = set()
    for row in (root / filename).read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", row)
        if not match:
            raise ValueError(f"Bad checksum record in {filename}")
        expected, name = match.groups()
        item = PurePosixPath(name)
        if (not name or name.casefold() in canon or name != item.as_posix()
                or item.is_absolute() or ".." in item.parts or ":" in name
                or "\\" in name or name == filename):
            raise ValueError(f"Invalid path in {filename}: {name!r}")
        entries[name] = expected
        canon.add(name.casefold())
    if not entries:
        raise ValueError(f"Empty manifest: {filename}")
    return entries


def scan(folder):
    for p in folder.iterdir():
        if p.name in KNOWN_LOCAL:
            continue
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
            raise ValueError(f"Unexpected linked entry: {p.relative_to(ROOT)}")
        if p.is_dir():
            yield from scan(p)
        elif p.is_file():
            yield p


def check(strict):
    root = manifest(ROOT, "SHA256SUMS")
    project = manifest(ROOT / "project", "MANIFEST.sha256")
    if {"project/" + n: h for n, h in project.items()} != {
        n: h for n, h in root.items() if n.startswith("project/") and n != "project/MANIFEST.sha256"
    }:
        raise ValueError("Project manifest differs from the repository manifest")
    seen = set()
    errors = []
    for f in scan(ROOT):
        rel = f.relative_to(ROOT).as_posix()
        seen.add(rel)
        if rel == SAMPLE:
            if digest(f) != SAMPLE_HASH:
                errors.append("Expected original 72-frame silent sample")
        elif f.suffix.lower() in FORBIDDEN_EXT or f.name.lower().startswith(".env"):
            errors.append("Private or binary attachment: " + rel)
        if rel in root:
            if digest(f) != root[rel]:
                errors.append("Changed: " + rel)
        elif rel != "SHA256SUMS" and strict:
            errors.append("Unlisted: " + rel)
    errors.extend("Missing: " + rel for rel in sorted(root.keys() - seen))
    if errors:
        raise ValueError("\n".join(errors[:30]) + f"\n{len(errors)} issue(s)")
    source = json.loads((ROOT / "project/art/sources.json").read_bytes())
    for plate in source["plates"]:
        if root.get("project/art/" + plate["file"]) != plate["sha256"]:
            raise ValueError(f"Inconsistent art record: {plate['file']}")
    print(f"OK: {len(root)} repository files, {len(project)} engine files, "
          f"{len(source['plates'])} artwork records. No bundled music or fonts. One approved silent clip.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--strict", action="store_true", help="Reject unlisted files in a clean checkout")
    try:
        check(ap.parse_args().strict)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(str(exc))
