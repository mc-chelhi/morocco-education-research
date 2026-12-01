"""Inspect a local SPSS file without changing it or exporting microdata."""
import argparse
import hashlib
from pathlib import Path

import pyreadstat


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    with args.file.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    _, metadata = pyreadstat.read_sav(str(args.file), metadataonly=True)
    print(f"SHA256: {digest}")
    print(f"Rows (metadata): {metadata.number_rows}")
    print(f"Columns: {metadata.number_columns}")
    candidates = ["CNT", "ESCS", "CNTSCHID", "W_FSTUWT", "ST022Q01TA"]
    for name in candidates:
        print(f"{name}: {'present' if name in metadata.column_names else 'not found'}")
    for prefix in ("SCIE", "MATH", "READ"):
        names = [name for name in metadata.column_names if name.startswith("PV") and name.endswith(prefix)]
        print(f"{prefix} candidate plausible values: {', '.join(names) or 'none'}")
    print("Verify all names, labels and meanings against the relevant codebook.")


if __name__ == "__main__":
    main()
