"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.
Stdlib only. No network, no randomness: the same greeting every run.
"""
import os

ENTRY = "Hi, it's Miso. I knocked your glass off the table on purpose. Leave a message after the crash."

assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} out of range"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
assert ENTRY.strip(), "entry must not be only whitespace"

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

# Verify what landed on disk is byte-identical to ENTRY (no newline added).
with open(path, "r", encoding="utf-8", newline="") as f:
    assert f.read() == ENTRY, "entry.txt content differs from ENTRY"
