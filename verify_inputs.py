"""Verify the original 13 input CSVs without loading or changing their contents."""
import argparse
import csv
import hashlib
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("directory", nargs="?", type=Path, default=Path(__file__).resolve().parent / "data")
args = parser.parse_args()
manifest = Path(__file__).resolve().parent / "data" / "input_manifest.csv"
failed = 0
with manifest.open(newline="", encoding="utf-8") as fh:
    expected = list(csv.DictReader(fh))
for row in expected:
    path = args.directory / row["file"]
    if not path.is_file():
        print(f"MISSING   {path.name}")
        failed += 1
        continue
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(block)
    matches = digest.hexdigest() == row["sha256"].lower()
    print(f"{'OK       ' if matches else 'MISMATCH '} {path.name}")
    failed += not matches
print(f"Verified {len(expected)-failed}/{len(expected)} required CSV files.")
raise SystemExit(1 if failed else 0)
