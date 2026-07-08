#!/usr/bin/env python3
"""
Export the LiaScript feature-adoption dataset used in the DELFI 2026 paper
"Designed but Not Used? A Feature Adoption Analysis of LiaScript Courses"
from the internal pipeline pickles into publication-ready CSV files.

Input  (from the ConnectedLecturer pipeline, raw/ directory):
    LiaScript_consolidated.p   3317 courses x 166 columns (features, metadata, provenance)
    LiaScript_ai_meta.p        3138 courses x 10  columns (AI education-level classification)

Output (this directory):
    liascript_courses.csv      consolidated table, one row per validated course
    liascript_ai_meta.csv      AI education-level classification, joinable on pipe:ID
    liascript_courses.parquet  same as CSV but typed (optional, for pandas users)
"""
import sys
from pathlib import Path
import pandas as pd

RAW = Path("/media/sz/Data/Connected_Lecturers/liascript_march_2026/raw")
OUT = Path(__file__).parent


def main():
    consolidated = RAW / "LiaScript_consolidated.p"
    ai_meta = RAW / "LiaScript_ai_meta.p"
    for p in (consolidated, ai_meta):
        if not p.exists():
            sys.exit(f"ERROR: input not found: {p}")

    df = pd.read_pickle(consolidated)
    ai = pd.read_pickle(ai_meta)
    print(f"consolidated: {df.shape[0]} courses x {df.shape[1]} columns")
    print(f"ai_meta:      {ai.shape[0]} courses x {ai.shape[1]} columns")

    # CSV export (utf-8, keep the pipe:ID join key)
    df.to_csv(OUT / "liascript_courses.csv", index=False)
    ai.to_csv(OUT / "liascript_ai_meta.csv", index=False)
    print(f"wrote liascript_courses.csv  ({(OUT / 'liascript_courses.csv').stat().st_size/1e6:.1f} MB)")
    print(f"wrote liascript_ai_meta.csv  ({(OUT / 'liascript_ai_meta.csv').stat().st_size/1e6:.1f} MB)")

    # Optional typed/compressed export for pandas users (requires pyarrow).
    try:
        df.to_parquet(OUT / "liascript_courses.parquet", index=False)
        print(f"wrote liascript_courses.parquet ({(OUT / 'liascript_courses.parquet').stat().st_size/1e6:.1f} MB)")
    except Exception:
        print("(parquet export skipped: install pyarrow to enable it)")


if __name__ == "__main__":
    main()
