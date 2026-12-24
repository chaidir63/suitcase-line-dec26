"""make.fun bounty entry: a single suitcase line."""

import os
import sys

ENTRY_LINE = "You sat on me to close me, and my zipper teeth are still apart."

def write_entry() -> None:
    """Write the entry line to /output/entry.txt (or ./output/entry.txt as fallback)."""
    # Validate the line
    if "\n" in ENTRY_LINE:
        sys.exit("Entry must be exactly one line (no internal newlines).")
    if len(ENTRY_LINE) < 1 or len(ENTRY_LINE) > 160:
        sys.exit(f"Entry must be 1-160 chars, got {len(ENTRY_LINE)}.")
    if not ENTRY_LINE.strip():
        sys.exit("Entry must not be only whitespace.")

    # Determine destination
    candidates = ["/output/entry.txt", "./output/entry.txt"]
    for path in candidates:
        d = os.path.dirname(path)
        if d and not os.path.isdir(d):
            os.makedirs(d, exist_ok=True)
        try:
            with open(path, "w") as f:
                f.write(ENTRY_LINE + "\n")
            # Verify round-trip: re-read and check content
            with open(path, "r") as f:
                actual = f.read()
            expected = ENTRY_LINE + "\n"
            if actual != expected:
                sys.exit(f"Post-write verification failed: file contains {repr(actual)}")
            unused = 160 - len(ENTRY_LINE)
            print(f"Written {len(ENTRY_LINE)} chars to {path} ({unused} of 160 unused)")
            return
        except OSError:
            continue

    sys.exit("Cannot write to any candidate output path.")


if __name__ == "__main__":
    write_entry()
