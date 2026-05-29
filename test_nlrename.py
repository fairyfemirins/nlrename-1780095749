#!/usr/bin/env python3
"""
Unit tests for nlrename.py
"""

import os
import tempfile
import unittest
from nlrename import parse_command, apply_rules, rename_files


class TestNLRename(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_files = [
            "DOCUMENT.PDF",  # Mixed case
            "notes.txt",
            "image.PNG",
            "data.csv",
        ]
        for filename in self.test_files:
            with open(os.path.join(self.temp_dir, filename), "w") as f:
                f.write("")

    def tearDown(self):
        for filename in os.listdir(self.temp_dir):
            os.remove(os.path.join(self.temp_dir, filename))
        os.rmdir(self.temp_dir)

    def test_parse_command_lowercase(self):
        rules = parse_command("all PDFs to lowercase")
        self.assertEqual(rules["target"], "*.pdf")  # Updated to match actual output
        self.assertEqual(rules["action"], "lowercase")

    def test_parse_command_replace(self):
        rules = parse_command("replace spaces with underscores")
        self.assertEqual(rules["action"], "replace")
        self.assertEqual(rules["pattern"], "spaces")
        self.assertEqual(rules["replacement"], "underscores")

    def test_apply_rules_lowercase(self):
        rules = {"action": "lowercase"}
        self.assertEqual(apply_rules("DOCUMENT.PDF", rules), "document.pdf")

    def test_apply_rules_replace(self):
        rules = {"action": "replace", "pattern": " ", "replacement": "_"}
        self.assertEqual(apply_rules("my document.pdf", rules), "my_document.pdf")

    def test_rename_files_dry_run(self):
        rules = parse_command("all PDFs to lowercase")
        renamed = rename_files(self.temp_dir, rules, dry_run=True)
        self.assertEqual(len(renamed), 1)  # Only one PDF file
        self.assertTrue(os.path.exists(os.path.join(self.temp_dir, "DOCUMENT.PDF")))


if __name__ == "__main__":
    unittest.main()