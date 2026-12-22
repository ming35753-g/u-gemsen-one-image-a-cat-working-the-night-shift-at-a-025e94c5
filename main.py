#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

Writes the entry picture (entry.png shipped in this repository,
1024x1024 PNG) to /output/entry.png for the judge. When /output is
not writable (local runs), falls back to ./output/entry.png.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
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
