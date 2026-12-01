# open-research-kit

Lightweight, zero-dependency open-source toolkit and standardized workflow templates for reproducible scientific and clinical research.

## Why this project exists

Many student and independent research groups—especially across Latin America—rely on expensive proprietary software or fragmented, undocumented scripts for data cleaning and literature workflows. `open-research-kit` lowers the barrier to reproducible open science by providing transparent, auditable, and easy-to-adapt scripts that run anywhere Python 3 is installed.

## Current Features

- **Deterministic CSV Cleaning (`scripts/clean_dataset.py`):** Standardizes headers, trims whitespace, removes exact duplicate records, and flags missing values without external dependencies.
- **Reproducibility Audit Log:** Automatically exports a JSON summary report documenting row counts, removed duplicates, and column-level missingness for transparent methodology reporting.

## Quick Start

Requires Python 3.9 or higher (standard library only).

```bash
python3 scripts/clean_dataset.py input.csv --output cleaned.csv --report audit_report.json
