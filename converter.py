#!/usr/bin/env python3

import sys
from pathlib import Path

import pypandoc


def md_to_docx(
    input_file: str | Path,
    output_file: str | Path | None = None,
) -> None:
    input_path = Path(input_file)

    if output_file is None:
        output_file = input_path.with_suffix(".docx")

    pypandoc.convert_file(
        str(input_path),
        "docx",
        outputfile=str(output_file),
    )


def docx_to_md(
    input_file: str | Path,
    output_file: str | Path | None = None,
) -> None:
    input_path = Path(input_file)

    if output_file is None:
        output_file = input_path.with_suffix(".md")

    pypandoc.convert_file(
        str(input_path),
        "md",
        outputfile=str(output_file),
    )


def main():
    if len(sys.argv) < 3:
        print(
            """
Usage:
  python converter.py md2docx file.md
  python converter.py docx2md file.docx

Examples:
  python converter.py md2docx README.md
  python converter.py docx2md report.docx
"""
        )
        sys.exit(1)

    command = sys.argv[1]
    input_file = sys.argv[2]

    if command == "md2docx":
        md_to_docx(input_file)

    elif command == "docx2md":
        docx_to_md(input_file)

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
