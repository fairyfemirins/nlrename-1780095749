#!/usr/bin/env python3
"""
Debug script for rename_files
"""

import os
import tempfile
from nlrename import parse_command, rename_files


def debug_rename_files():
    temp_dir = tempfile.mkdtemp()
    test_files = ["document.pdf", "notes.txt"]
    for filename in test_files:
        with open(os.path.join(temp_dir, filename), "w") as f:
            f.write("")

    print(f"Temp dir: {temp_dir}")
    print(f"Files in temp dir: {os.listdir(temp_dir)}")

    rules = parse_command("all PDFs to lowercase")
    print(f"Parsed rules: {rules}")

    renamed = rename_files(temp_dir, rules, dry_run=True)
    print(f"Renamed: {renamed}")

    for filename in os.listdir(temp_dir):
        os.remove(os.path.join(temp_dir, filename))
    os.rmdir(temp_dir)


if __name__ == "__main__":
    debug_rename_files()