#!/usr/bin/env python3
"""Extract likely task/exercise headings from a lab manual (PDF, TXT, MD).

Usage:
  python tools/extract_tasks.py path/to/L06.pdf
  python tools/extract_tasks.py path/to/L06.md --outfile tasks.md

Outputs found tasks to stdout and optionally to a file.
"""
import argparse
import re
import sys
from pathlib import Path

try:
    import pdfplumber
except Exception:
    pdfplumber = None

PATTERNS = [
    r"^(?:Task|TASK|Tasks|Exercise|Exercises|Problem|Problems|Assignment)\b[:\.|\s].*",
    r"^\d+\.\s*(?:Task|Exercise|Problem)\b.*",
    r"^(?:To be done|Objectives|Goals|Steps)\b.*",
]

COMPILED = [re.compile(p, re.IGNORECASE) for p in PATTERNS]


def extract_text_from_pdf(path: Path) -> str:
    if pdfplumber is None:
        raise RuntimeError("pdfplumber is required to read PDF files. Install via pip: pip install pdfplumber")
    text_parts = []
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts)


def extract_text_from_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return extract_text_from_pdf(path)
    else:
        return path.read_text(encoding="utf-8", errors="ignore")


def find_tasks(text: str):
    lines = text.splitlines()
    results = []
    for i, line in enumerate(lines):
        for cre in COMPILED:
            if cre.search(line):
                # capture a small context window
                start = max(0, i - 1)
                end = min(len(lines), i + 3)
                context = "\n".join(lines[start:end]).strip()
                results.append({"line_no": i + 1, "match": line.strip(), "context": context})
                break
    return results


def format_markdown(tasks):
    if not tasks:
        return "# Tasks found\n\n_No tasks matched common patterns._\n"
    out = ["# Tasks found\n"]
    for t in tasks:
        out.append(f"""- **Line {t['line_no']}**: {t['match']}\n\n```\n{t['context']}\n```\n""")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="Extract likely tasks from a lab manual PDF or text file.")
    p.add_argument("file", type=Path, help="Path to the manual (PDF, TXT, MD)")
    p.add_argument("--outfile", "-o", type=Path, help="Write results to a markdown file")
    args = p.parse_args()

    if not args.file.exists():
        print(f"File not found: {args.file}", file=sys.stderr)
        sys.exit(2)

    try:
        text = extract_text_from_file(args.file)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(3)

    tasks = find_tasks(text)
    md = format_markdown(tasks)

    print(md)
    if args.outfile:
        args.outfile.write_text(md, encoding="utf-8")
        print(f"Wrote results to {args.outfile}")


if __name__ == "__main__":
    main()
