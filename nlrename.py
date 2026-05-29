#!/usr/bin/env python3
"""
Natural Language File Renamer (nlrename)
Rename files using natural language commands (e.g., "all PDFs to lowercase", "replace spaces with underscores").
"""

import os
import re
import fnmatch
import argparse
from datetime import datetime
from typing import List, Optional


def parse_command(command: str) -> dict:
    """Parse natural language command into structured rules."""
    command = command.lower().strip()
    rules = {
        "target": "*",  # Default: all files
        "action": None,
        "pattern": None,
        "replacement": None,
        "case": None,
        "date_format": None,
    }

    # Target extraction (e.g., "all PDFs", "files matching *.txt")
    target_match = re.search(r"(all|only|files matching|matching) (.+?)(?= to|$)", command)
    if target_match:
        target = target_match.group(2).strip()
        # Convert "PDFs" to "*.pdf", "TXTs" to "*.txt", etc.
        if target.endswith("s"):
            target = f"*.{target[:-1].lower()}"
        rules["target"] = target

    # Action extraction (e.g., "to lowercase", "replace spaces with underscores")
    if "to lowercase" in command:
        rules["action"] = "lowercase"
    elif "to uppercase" in command:
        rules["action"] = "uppercase"
    elif "replace" in command:
        replace_match = re.search(r"replace (.+?) with (.+?)(?= |$)", command)
        if replace_match:
            rules["action"] = "replace"
            rules["pattern"] = replace_match.group(1).strip()
            rules["replacement"] = replace_match.group(2).strip()
    elif "add prefix" in command:
        prefix_match = re.search(r"add prefix (.+?)(?= |$)", command)
        if prefix_match:
            rules["action"] = "prefix"
            rules["replacement"] = prefix_match.group(1).strip()
    elif "add suffix" in command:
        suffix_match = re.search(r"add suffix (.+?)(?= |$)", command)
        if suffix_match:
            rules["action"] = "suffix"
            rules["replacement"] = suffix_match.group(1).strip()
    elif "date" in command:
        date_match = re.search(r"add date (\d{4}-\d{2}-\d{2}|today)", command)
        if date_match:
            rules["action"] = "date"
            rules["date_format"] = date_match.group(1).strip()

    return rules


def apply_rules(filename: str, rules: dict) -> str:
    """Apply parsed rules to a filename."""
    new_name = filename

    if rules["action"] == "lowercase":
        new_name = new_name.lower()
    elif rules["action"] == "uppercase":
        new_name = new_name.upper()
    elif rules["action"] == "replace" and rules["pattern"] and rules["replacement"]:
        new_name = new_name.replace(rules["pattern"], rules["replacement"])
    elif rules["action"] == "prefix" and rules["replacement"]:
        new_name = f"{rules['replacement']}{new_name}"
    elif rules["action"] == "suffix" and rules["replacement"]:
        name, ext = os.path.splitext(new_name)
        new_name = f"{name}{rules['replacement']}{ext}"
    elif rules["action"] == "date" and rules["date_format"]:
        if rules["date_format"] == "today":
            date_str = datetime.now().strftime("%Y-%m-%d")
        else:
            date_str = rules["date_format"]
        new_name = f"{date_str}_{new_name}"

    return new_name


def rename_files(directory: str, rules: dict, dry_run: bool = False) -> List[str]:
    """Rename files in directory based on rules."""
    renamed = []
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if not os.path.isfile(filepath):
            continue
        if not fnmatch.fnmatch(filename.lower(), rules["target"].lower()):
            continue
        new_name = apply_rules(filename, rules)
        if new_name != filename:
            old_path = filepath
            new_path = os.path.join(directory, new_name)
            if dry_run:
                renamed.append(f"{old_path} -> {new_path}")
            else:
                os.rename(old_path, new_path)
                renamed.append(f"Renamed: {old_path} -> {new_path}")
    return renamed


def main():
    parser = argparse.ArgumentParser(description="Rename files using natural language commands.")
    parser.add_argument("command", type=str, help="Natural language command (e.g., 'all PDFs to lowercase')")
    parser.add_argument("directory", type=str, nargs="?", default=".", help="Directory to rename files in (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be renamed without making changes")
    args = parser.parse_args()

    rules = parse_command(args.command)
    renamed = rename_files(args.directory, rules, args.dry_run)

    for line in renamed:
        print(line)


if __name__ == "__main__":
    main()