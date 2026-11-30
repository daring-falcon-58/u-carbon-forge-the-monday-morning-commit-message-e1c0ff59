"""Monday Morning Commit Message entry.

Writes one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).

Gate (from the competition kit): the file must be UTF-8 text of 1 to 200
characters, not only white space. The line is one sentence, no trailing
newline, deterministic across runs.
"""

import hashlib
import os
import sys

LINE = "fix: git history says I pushed Friday, the server says I pushed my luck."

EXPECTED_SHA256 = "df9f59566d30192a592f4bb1ec7d475da84316a5215d96e173f4ee5e386016f0"  # pinned: sha256 of LINE, verified 2026-12-01 (3 runs, byte-identical)


def main() -> int:
    text = LINE
    # Gate: 1-200 characters, one line, not only whitespace, no control chars.
    if not (1 <= len(text) <= 200):
        raise ValueError(f"line is {len(text)} chars, gate is 1-200")
    if text != text.strip():
        raise ValueError("line has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("line contains control characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    # Pinned write-back check: the bytes we write must hash to the line.
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"sha256 mismatch: {digest} != {EXPECTED_SHA256}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Write-back check: read the file back and confirm byte-identical.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("written bytes differ from the line")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("written sha256 mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
