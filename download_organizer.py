#!/usr/bin/env python3
"""Download Organizer - sort a messy folder into subfolders by file type.

Usage:
    python3 download_organizer.py ~/Downloads
    python3 download_organizer.py ./messy --dry-run
"""
import argparse
import os
import shutil
import sys

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".xls", ".xlsx", ".ppt", ".pptx"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Code": {".py", ".js", ".html", ".css", ".json", ".csv"},
}


def category_for(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, exts in CATEGORIES.items():
        if ext in exts:
            return category
    return "Other" if ext else "Other"


def organize(folder, dry_run=False):
    if not os.path.isdir(folder):
        print(f"Error: folder not found: {folder}")
        return 1
    moved, skipped = {}, 0
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue
        category = category_for(name)
        target_dir = os.path.join(folder, category)
        target = os.path.join(target_dir, name)
        if os.path.exists(target):
            print(f"Skipped (already exists): {name}")
            skipped += 1
            continue
        if not dry_run:
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(path, target)
        moved[category] = moved.get(category, 0) + 1
        print(f"{'[dry run] ' if dry_run else ''}Moved {name} -> {category}/")
    print(f"\nDone. Moved: {sum(moved.values())} files | Skipped: {skipped}")
    for category, count in sorted(moved.items()):
        print(f"  {category}: {count}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Sort a folder into subfolders by file type.")
    parser.add_argument("folder", help="Folder to organise")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving files")
    args = parser.parse_args()
    return organize(args.folder, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
