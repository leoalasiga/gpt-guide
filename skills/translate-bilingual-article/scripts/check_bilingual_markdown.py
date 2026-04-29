#!/usr/bin/env python3
"""Lightweight checks for format-preserving bilingual Markdown output."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def nonblank(lines: list[str]) -> list[str]:
    return [line.rstrip() for line in lines if line.strip()]


def is_heading(line: str) -> bool:
    stripped = line.lstrip()
    return stripped.startswith("#") and stripped.split(maxsplit=1)[0].strip("#") == ""


def source_matches(source_line: str, output_line: str) -> bool:
    if output_line == source_line:
        return True
    if is_heading(source_line) and output_line.startswith(source_line):
        return True
    return False


def check_source_subsequence(source: list[str], output: list[str]) -> list[str]:
    errors: list[str] = []
    out_index = 0
    output_trimmed = [line.rstrip() for line in output]

    for source_line in nonblank(source):
        while out_index < len(output_trimmed) and not source_matches(source_line, output_trimmed[out_index]):
            out_index += 1
        if out_index == len(output_trimmed):
            errors.append(f"Missing or edited source line: {source_line[:120]}")
            if len(errors) >= 20:
                errors.append("Too many missing lines; stopping after 20 examples.")
                break
        else:
            out_index += 1

    return errors


def check_code_fences(lines: list[str], label: str) -> list[str]:
    fence_lines = [index + 1 for index, line in enumerate(lines) if line.lstrip().startswith("```")]
    if len(fence_lines) % 2:
        return [f"{label} has an unbalanced fenced code block near line {fence_lines[-1]}."]
    return []


def check_tables(lines: list[str]) -> list[str]:
    errors: list[str] = []
    for index, line in enumerate(lines):
        if "|" not in line or index + 1 >= len(lines):
            continue
        separator = lines[index + 1]
        if "|" not in separator or "---" not in separator:
            continue
        columns = line.count("|")
        separator_columns = separator.count("|")
        if columns != separator_columns:
            errors.append(f"Possible malformed table near line {index + 1}: header and separator column counts differ.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check that bilingual Markdown preserves the English source.")
    parser.add_argument("source", type=Path, help="Original English Markdown file")
    parser.add_argument("output", type=Path, help="Bilingual Markdown file")
    args = parser.parse_args()

    source = read_lines(args.source)
    output = read_lines(args.output)

    errors: list[str] = []
    errors.extend(check_source_subsequence(source, output))
    errors.extend(check_code_fences(source, "Source"))
    errors.extend(check_code_fences(output, "Output"))
    errors.extend(check_tables(output))

    if errors:
        print("Bilingual Markdown check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Bilingual Markdown check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
