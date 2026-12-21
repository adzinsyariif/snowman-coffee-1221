#!/usr/bin/env python3
"""Entry point: copy the bundled picture to /output/entry.png.

The asset is resolved relative to this script's own location, so the
program works no matter which directory it is launched from.
Standard library only.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.png")
    if not os.path.isfile(src):
        print(f"asset not found: {src}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, dst)
    except OSError:
        # Fall back to writing beside the script if /output is unavailable.
        dst = os.path.join(here, "entry.png")
        shutil.copyfile(src, dst)
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
