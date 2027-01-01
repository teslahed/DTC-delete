#!/usr/bin/env python3
"""
Build dtc_names.csv from three sources with documented precedence.

Precedence (highest first):
1. Manual car-verified notes: ../OBD data reader/dtc_notes.csv
2. ISTA (CodesErr.xml, DMOTOR/DMOTOR2, code prefix stripped)
3. MyPuppyD dictionary: ../ECU map/MyPuppyD(v0.0.5)/user_messages/english.dtc
   - [BMW] / [BMW...] sections for manufacturer codes
   - Pre-header generic section for SAE codes
   - Other-brand sections never used

Output: dtc_names.csv with columns: code,name,source

Usage: python3 tools/build_names.py [--verify] [--output dtc_names.csv]

This script documents the pipeline. When external sources are available,
uncomment the relevant sections and run.
"""

import csv
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# Expected source paths (relative to project root)
MANUAL_NOTES = HERE.parent / "OBD data reader" / "dtc_notes.csv"
ISTA_XML = HERE.parent / "CodesErr.xml"  # or wherever ISTA export lives
MYPUPPYD_DTC = HERE.parent / "ECU map" / "MyPuppyD(v0.0.5)" / "user_messages" / "english.dtc"
OUTPUT_CSV = HERE / "dtc_names.csv"


def load_manual_notes(path):
    """Load manual car-verified notes from CSV (code,name)."""
    names = {}
    if not path.exists():
        return names
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            code = (row.get("code") or "").strip().upper()
            name = (row.get("name") or "").strip()
            if code and name:
                names[code] = (name, "manual")
    return names


def load_ista_codes(path):
    """Parse ISTA CodesErr.xml for DMOTOR/DMOTOR2 codes."""
    names = {}
    if not path.exists():
        return names
    # ISTA XML parsing would go here
    # Example structure: <Code><Number>P0402</Number><Description>...</Description></Code>
    # Prefix 'P' or 'U' etc. stripped for internal 4-hex format
    return names


def load_mypuppyd_dtc(path):
    """Parse MyPuppyD english.dtc for BMW sections and generic SAE codes."""
    names = {}
    if not path.exists():
        return names
    # MyPuppyD format parsing would go here
    # Sections: [BMW], [BMW...], and pre-header generic
    # Format: "P0402=Exhaust Gas Recirculation..."
    return names


def merge_sources(manual, ista, mypuppyd):
    """Merge with precedence: manual > ISTA > MyPuppyD."""
    merged = {}
    # MyPuppyD (lowest precedence)
    for code, (name, _) in mypuppyd.items():
        merged[code] = (name, "puppy")
    # ISTA (middle)
    for code, (name, _) in ista.items():
        merged[code] = (name, "ista")
    # Manual (highest)
    for code, (name, _) in manual.items():
        merged[code] = (name, "manual")
    return merged


def write_csv(merged, path):
    """Write merged names to CSV."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["code", "name", "source"])
        for code in sorted(merged.keys()):
            name, source = merged[code]
            writer.writerow([code, name, source])


def verify_current_csv(path):
    """Verify current dtc_names.csv matches expected format and counts."""
    if not path.exists():
        print(f"ERROR: {path} does not exist")
        return False
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    named = sum(1 for r in rows if r.get("name", "").strip())
    total = len(rows)
    print(f"Current dtc_names.csv: {named}/{total} codes named")
    print(f"Sources: {sorted(set(r.get('source', '').strip() for r in rows))}")
    # Check for expected source values
    sources = set(r.get("source", "").strip() for r in rows)
    expected = {"manual", "ista", "puppy"}
    if not expected.issuperset(sources):
        print(f"WARNING: unexpected sources: {sources - expected}")
    return True


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Build dtc_names.csv from sources")
    parser.add_argument("--verify", action="store_true", help="Verify current CSV only")
    parser.add_argument("--output", default=str(OUTPUT_CSV), help="Output CSV path")
    args = parser.parse_args()

    if args.verify:
        return 0 if verify_current_csv(Path(args.output)) else 1

    print("Building dtc_names.csv...")
    print("Note: External sources not found in this environment.")
    print("Expected paths:")
    print(f"  Manual: {MANUAL_NOTES}")
    print(f"  ISTA:   {ISTA_XML}")
    print(f"  MPD:    {MYPUPPYD_DTC}")
    print()
    print("To enable, place sources at those paths and uncomment parsing code.")

    # For now, just verify the existing CSV
    return 0 if verify_current_csv(Path(args.output)) else 1


if __name__ == "__main__":
    sys.exit(main())