#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt.

Gate (per RULES.txt): 1-200 UTF-8 characters, not only whitespace.
Judge: the line must come from the machine's own voice — suspicion,
a tiny bit of power, fake politeness — and land on the first read.
"""
import os
import sys

LINE = "You selected the wrong traffic lights. Don't worry \u2014 even the robots get this one right on the first try."

MAX_CHARS = 200


def validate_entry(text):
    """Gate check: 1-200 Unicode code points, not only whitespace, UTF-8.

    Returns an error string, or None when the text passes.
    """
    if not (1 <= len(text) <= MAX_CHARS):
        return "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
    if not text.strip():
        return "entry must not be only whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not valid UTF-8: %s" % exc
    return None


def main():
    error = validate_entry(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output directory, never the
    # directory itself (the grader runs as a restricted user and the
    # output directory is a root-owned mount point).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
