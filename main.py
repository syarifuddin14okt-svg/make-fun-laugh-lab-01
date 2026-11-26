"""One-Liner Laugh Lab entry.

Writes one short funny line to /output/entry.txt: the excuse a robot
vacuum gives after eating a sock. The sealed scorer requires UTF-8 text
of 1 to 200 characters, not only white space.
"""

import hashlib
import os

LINE = (
    "I didn't eat your sock. I performed an emergency lint-ectomy "
    "\u2014 the patient, I'm afraid, didn't survive."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return True only when the line passes the sealed gate's rules."""
    if not isinstance(line, str):
        return False
    if not line.strip():
        return False
    if not 1 <= len(line) <= 200:
        return False
    line.encode("utf-8")
    return True


def verify_output(path, line):
    """Read the written file back and confirm it holds exactly the line."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise SystemExit("output mismatch: file does not hold the line")
    if not validate(written):
        raise SystemExit("output invalid: must be 1-200 non-blank characters")
    return written


def main():
    if not validate(LINE):
        raise SystemExit("invalid line: must be 1-200 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    written = verify_output(OUTPUT_PATH, LINE)
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (OUTPUT_PATH, len(written), digest))


if __name__ == "__main__":
    main()
