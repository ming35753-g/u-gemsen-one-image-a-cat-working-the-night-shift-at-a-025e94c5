#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

This entry is a single generated illustration: a cat working the
night shift at a convenience store. The artwork ships in this
repository as entry.png (1024x1024 PNG).

The program's only job is to deliver that picture to the judge:
it validates the shipped PNG (signature and a sane size limit)
and writes it to /output/entry.png. When /output is not writable
(local runs), it falls back to ./output/entry.png. Validation
fails loudly with a clear error instead of copying a corrupt or
oversized file to the output directory.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_ENTRY_BYTES = 20 * 1024 * 1024  # generous ceiling for a 1024x1024 PNG


def validate_entry_png(path: str) -> None:
    """Raise ValueError unless path is a plausible, in-limit PNG."""
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError(f"entry image is empty: {path}")
    if size > MAX_ENTRY_BYTES:
        raise ValueError(
            f"entry image is {size} bytes, over the "
            f"{MAX_ENTRY_BYTES}-byte limit: {path}"
        )
    with open(path, "rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError(f"entry image is not a PNG (bad signature): {path}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    try:
        validate_entry_png(source)
    except (OSError, ValueError) as exc:
        print(f"invalid entry image: {exc}", file=sys.stderr)
        return 1

    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dest = os.path.join(out_dir, "entry.png")
            shutil.copyfile(source, dest)
            print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
            return 0
        except OSError:
            continue

    print("could not write entry.png to any output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
