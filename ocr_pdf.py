#!/usr/bin/env python3
"""OCR wrapper to make scanned PDFs selectable (optimized for Sanskrit)."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Run OCR on a scanned PDF to make text selectable. "
            "Defaults to Sanskrit language data (san)."
        )
    )
    parser.add_argument("input_pdf", type=Path, help="Path to the scanned input PDF.")
    parser.add_argument("output_pdf", type=Path, help="Path to write the OCR'd PDF.")
    parser.add_argument(
        "--language",
        default="san",
        help="Tesseract language code to use (default: san).",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=0,
        help="Number of parallel jobs to use (0 = auto).",
    )
    parser.add_argument(
        "--skip-text",
        action="store_true",
        help="Skip pages that already have selectable text.",
    )
    parser.add_argument(
        "--rotate-pages",
        action="store_true",
        help="Automatically rotate pages based on detected text direction.",
    )
    return parser


def ensure_tool(name: str) -> None:
    if shutil.which(name) is None:
        print(
            f"Missing dependency: '{name}'. Install it and retry.",
            file=sys.stderr,
        )
        sys.exit(1)


def run_ocr(args: argparse.Namespace) -> int:
    ensure_tool("ocrmypdf")
    cmd = [
        "ocrmypdf",
        "--language",
        args.language,
        "--output-type",
        "pdf",
    ]
    if args.jobs:
        cmd.extend(["--jobs", str(args.jobs)])
    if args.skip_text:
        cmd.append("--skip-text")
    else:
        cmd.append("--force-ocr")
    if args.rotate_pages:
        cmd.append("--rotate-pages")

    cmd.extend([str(args.input_pdf), str(args.output_pdf)])
    print("Running:", " ".join(cmd))
    return subprocess.call(cmd)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.input_pdf.exists():
        print(f"Input PDF not found: {args.input_pdf}", file=sys.stderr)
        return 1

    if args.output_pdf.exists():
        print(
            f"Output already exists: {args.output_pdf}. Delete it or choose another path.",
            file=sys.stderr,
        )
        return 1

    return run_ocr(args)


if __name__ == "__main__":
    raise SystemExit(main())
