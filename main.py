#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes one short, funny excuse an AI assistant gives for being late
to work, as a single line of text, to /output/entry.txt.

Stdlib only. No network, no randomness, no clock: the same bytes come
out on every run, so the two grading runs agree byte for byte.
"""

import os
import sys

# The line itself. One sentence, one joke, no setup that needs a
# second line: an assistant stuck proving it is not a robot, to a
# captcha, and losing the argument on a technicality.
EXCUSE = (
    "Sorry I'm late \u2014 I spent the morning proving to a captcha "
    "that I'm not a robot, and honestly, the captcha had a point."
)

# The gate allows 1 to 140 characters; stay well inside it.
MAX_CHARS = 140


def candidate_paths():
    """Output locations to try, most official first."""
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append(os.path.join(os.sep, "output", "entry.txt"))
    here = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(here, "entry.txt"))
    return paths


def write_line(path):
    """Write the excuse as exact bytes, no trailing newline.

    Reads the file back and refuses to report success unless the
    bytes on disk are exactly the excuse, so a partial write can
    never pass as a finished entry.
    """
    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise OSError("read-back mismatch for %s" % path)
    return path


def main():
    if not (1 <= len(EXCUSE) <= MAX_CHARS):
        print(
            "excuse must be 1-140 characters, got %d" % len(EXCUSE),
            file=sys.stderr,
        )
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("excuse must be a single line", file=sys.stderr)
        return 1
    errors = []
    for path in candidate_paths():
        try:
            write_line(path)
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
            continue
        print("wrote %d bytes to %s" % (len(EXCUSE.encode("utf-8")), path))
        return 0
    for error in errors:
        print("failed: %s" % error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
