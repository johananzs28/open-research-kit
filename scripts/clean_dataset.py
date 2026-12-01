#!/usr/bin/env python3
"""Lightweight, zero-dependency CSV cleaner with reproducibility audit logging."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def normalize_header(name: str) -> str:
    return "_".join(name.strip().lower().split())


def clean_csv(input_path: Path, output_path: Path, report_path: Path | None) -> dict:
    with input_path.open("r", encoding="utf-8-sig", newline="") as infile:
        reader = csv.DictReader(infile)
        if not reader.fieldnames:
            raise ValueError("Input CSV does not contain a header row.")

        original_headers = list(reader.fieldnames)
        normalized_headers = [normalize_header(h) for h in original_headers]

        seen_rows = set()
        cleaned_rows = []
        missing_counts = {h: 0 for h in normalized_headers}
        total_rows = 0
        duplicate_rows = 0

        for raw_row in reader:
            total_rows += 1
            cleaned_row = {}
            for orig_h, norm_h in zip(original_headers, normalized_headers):
                val = (raw_row.get(orig_h) or "").strip()
                if val == "":
                    missing_counts[norm_h] += 1
                cleaned_row[norm_h] = val

            row_signature = tuple(cleaned_row[h] for h in normalized_headers)
            if row_signature in seen_rows:
                duplicate_rows += 1
                continue

            seen_rows.add(row_signature)
            cleaned_rows.append(cleaned_row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=normalized_headers)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    report = {
        "input_file": str(input_path),
        "output_file": str(output_path),
        "total_input_rows": total_rows,
        "duplicates_removed": duplicate_rows,
        "total_output_rows": len(cleaned_rows),
        "missing_values_by_column": missing_counts,
    }

    if report_path:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Clean a CSV dataset and emit a reproducibility summary report."
    )
    parser.add_argument("input", type=Path, help="Path to the raw input CSV file")
    parser.add_argument(
        "--output", type=Path, default=Path("cleaned.csv"), help="Output CSV path"
    )
    parser.add_argument(
        "--report", type=Path, default=None, help="Optional JSON audit report path"
    )
    args = parser.parse_args()

    summary = clean_csv(args.input, args.output, args.report)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
