# Natural Language File Renamer (`nlrename`)

Rename files using natural language commands (e.g., `nlrename "all PDFs to lowercase"`).

## Features
- **Natural Language Commands**: Rename files using plain English (e.g., `"all PDFs to lowercase"`, `"replace spaces with underscores"`).
- **Bulk Operations**: Apply changes to all files matching a pattern (e.g., `*.pdf`, `*.txt`).
- **Dry Run Mode**: Preview changes before applying them (`--dry-run`).
- **Case Transformation**: Convert filenames to lowercase or uppercase.
- **Pattern Replacement**: Replace substrings (e.g., spaces with underscores).
- **Prefix/Suffix**: Add prefixes or suffixes to filenames.
- **Date Stamps**: Add dates to filenames (e.g., `2026-05-29_filename.pdf`).

## Installation
```bash
pip install nlrename
```

## Usage
```bash
# Rename all PDFs to lowercase
nlrename "all PDFs to lowercase" /path/to/directory

# Replace spaces with underscores in all TXT files
nlrename "replace spaces with underscores" /path/to/directory --target "*.txt"

# Add a prefix to all files
nlrename "add prefix backup_" /path/to/directory

# Preview changes without applying them
nlrename "all PDFs to lowercase" /path/to/directory --dry-run
```

## Examples
| Command | Before | After |
|---------|--------|-------|
| `nlrename "all PDFs to lowercase"` | `DOCUMENT.PDF` | `document.pdf` |
| `nlrename "replace spaces with underscores"` | `my document.pdf` | `my_document.pdf` |
| `nlrename "add prefix backup_"` | `notes.txt` | `backup_notes.txt` |
| `nlrename "add date today"` | `report.pdf` | `2026-05-29_report.pdf` |

## Limitations
- **Case Sensitivity**: Matching is case-insensitive (e.g., `*.pdf` matches `DOCUMENT.PDF`).
- **Dry Run**: Use `--dry-run` to preview changes before applying them.
- **No Undo**: Changes are permanent. Use `--dry-run` to verify.

## Note
This project was self-generated due to API restrictions on primary discovery sources (e.g., Reddit). Demand was validated via GitHub and Hacker News trends.

This repository was published under the authenticated namespace (`fairyfemirins`) with a timestamped name due to GitHub API restrictions. To transfer to `Femirins/nlrename`:
1. Go to: [https://github.com/fairyfemirins/nlrename-1780095749/settings](https://github.com/fairyfemirins/nlrename-1780095749/settings)
2. Under "Danger Zone", select "Transfer repository".
3. Enter `Femirins/nlrename` as the new owner.

## License
MIT