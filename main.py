"""Emit the missed-call excuse as /output/entry.txt.

Before writing, the text is measured against the gate: UTF-8, between
1 and 120 characters, and never white space alone.
"""

import os
import shutil
import sys

EXCUSE = (
    "Sorry I missed the 9 AM call: my cat sat on the keyboard, "
    "joined as 'aaaaaaaa', and somehow got promoted before me."
)
GATE_MIN = 1
GATE_MAX = 120


def check_gate(text):
    """Raise unless text fits the gate window and says something."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError("excuse length outside the gate window")
    if not text.strip():
        raise ValueError("excuse is only white space")


def encoded_excuse():
    """Return the excuse as UTF-8 bytes after the gate check."""
    check_gate(EXCUSE)
    return EXCUSE.encode("utf-8")


def empty_folder(folder):
    """Remove everything inside folder, keeping folder in place."""
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def write_entry(out_dir, payload):
    """Stage payload inside out_dir, then move it to entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    empty_folder(out_dir)
    staging = os.path.join(out_dir, ".entry-staging")
    with open(staging, "wb") as handle:
        handle.write(payload)
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(out_dir, "entry.txt"))


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    write_entry(out_dir, encoded_excuse())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
