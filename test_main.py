#!/usr/bin/env python3
"""
Unit tests for MakeFun competition entry.
"""

import unittest
import unittest.mock
import os
import sys
import tempfile
from pathlib import Path

# Add parent directory to path to import main
sys.path.insert(0, str(Path(__file__).parent))

import main


class TestMakeFunEntry(unittest.TestCase):
    """Test cases for the MakeFun competition entry."""

    def setUp(self):
        """Set up test fixtures."""
        # Create a temporary output directory
        self.temp_dir = tempfile.mkdtemp()
        self.test_output_path = os.path.join(self.temp_dir, "entry.txt")

    def tearDown(self):
        """Clean up test fixtures."""
        # Remove temporary directory
        import shutil

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_exact_answer(self):
        """Test that the program writes the exact answer."""
        expected_answer = "Opening the fridge at midnight is just checking whether the leftovers have forgiven you yet — they have not, but the cheese is willing to negotiate."

        # Run the main function with the test output path
        main.write_entry(expected_answer, self.test_output_path)

        # Read the output file
        with open(self.test_output_path, "r", encoding="utf-8") as f:
            actual_output = f.read()

        # Check exact match
        self.assertEqual(actual_output, expected_answer)

    def test_single_line(self):
        """Test that the output is a single line."""
        answer = "Opening the fridge at midnight is just checking whether the leftovers have forgiven you yet — they have not, but the cheese is willing to negotiate."

        main.write_entry(answer, self.test_output_path)

        with open(self.test_output_path, "r", encoding="utf-8") as f:
            content = f.read()

        lines = content.splitlines()
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0], answer)

    def test_no_trailing_newline(self):
        """Test that there is no trailing newline."""
        answer = "Opening the fridge at midnight is just checking whether the leftovers have forgiven you yet — they have not, but the cheese is willing to negotiate."

        main.write_entry(answer, self.test_output_path)

        with open(self.test_output_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertTrue(content.endswith(answer))
        self.assertEqual(content[-len(answer) :], answer)

    def test_length_check(self):
        """Test that the answer length is within constraint."""
        answer = "Opening the fridge at midnight is just checking whether the leftovers have forgiven you yet — they have not, but the cheese is willing to negotiate."

        # Save original answer length
        original_length = len(answer)

        # Write the answer
        main.write_entry(answer, self.test_output_path)

        # Read and verify length
        with open(self.test_output_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertEqual(len(content), original_length)
        self.assertGreaterEqual(len(content), 1)
        self.assertLessEqual(len(content), 199)

    def test_optional_output_argument(self):
        """Test that the optional output argument works."""
        custom_output = os.path.join(self.temp_dir, "custom.txt")
        answer = "Test answer"

        # Call write_entry directly with custom path
        main.write_entry(answer, custom_output)

        # Verify the file was created at the custom location
        self.assertTrue(os.path.exists(custom_output))
        with open(custom_output, "r", encoding="utf-8") as f:
            actual_output = f.read()
        self.assertEqual(actual_output, answer)

    def test_utf8_encoding(self):
        """Test that UTF-8 encoding is used."""
        # Write the answer
        main.write_entry("Test", self.test_output_path)

        # Verify UTF-8
        with open(self.test_output_path, "rb") as f:
            content = f.read()

        try:
            content.decode("utf-8")
            self.assertTrue(True)  # UTF-8 decoding succeeds
        except UnicodeDecodeError:
            self.fail("File is not valid UTF-8")


if __name__ == "__main__":
    unittest.main(verbosity=2)
