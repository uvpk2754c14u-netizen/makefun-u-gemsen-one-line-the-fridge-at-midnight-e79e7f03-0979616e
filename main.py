#!/usr/bin/env python3
"""
MakeFun Competition Entry: u-gemsen-one-line-the-fridge-at-midnight-e79e7f03

Provides a stdlib-only Python script that writes a single-line answer to /output/entry.txt
in UTF-8 format without trailing newline or extra text, supporting optional output path
argument for testing.

Usage:
    python main.py              # Writes to /output/entry.txt
    python main.py -o path.txt  # Writes to custom path
"""

import argparse
import os


def write_output(answer: str, output_path: str) -> None:
    """
    Write the answer to the specified output path.

    Creates parent directories as needed and writes the answer
    in UTF-8 encoding without a trailing newline.

    Args:
        answer: The text to write (exact competition answer).
        output_path: Full path to the output file.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(answer)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the MakeFun competition answer to entry.txt"
    )
    parser.add_argument(
        "-o",
        "--output",
        default="/output/entry.txt",
        help="Output file path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    ANSWER = "Opening the fridge at midnight is just checking whether the leftovers have forgiven you yet — they have not, but the cheese is willing to negotiate."
    write_output(ANSWER, args.output)


if __name__ == "__main__":
    main()

