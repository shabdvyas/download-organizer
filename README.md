# Download Organizer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Automation](https://img.shields.io/badge/Type-Automation-orange)

Sort a messy folder (like Downloads) into tidy subfolders by file type — Images, Documents, Audio, Videos, Archives, Code, and Other.

## Features

- Sorts by file extension into named category folders
- Skips files that already exist in the target folder (never overwrites)
- `--dry-run` mode to preview the moves first
- Prints a per-category summary at the end

## How to Run

```bash
python3 download_organizer.py ~/Downloads
python3 download_organizer.py ./messy --dry-run
```

## Example output

```
Moved photo.png -> Images/
Moved report.pdf -> Documents/
Moved song.mp3 -> Audio/

Done. Moved: 3 files | Skipped: 0
  Audio: 1
  Documents: 1
  Images: 1
```

## Author

Shabd Vyas
