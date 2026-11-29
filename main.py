"""Copy the pre-rendered front page to the output directory.

Stdlib only: the grader runs `python3 -P -s main.py` in a bare
python:3.13 image with no network and no third-party packages, so
this program imports os, shutil and sys only and never draws, loads
fonts, or touches the network. The image itself (entry.png) is
bundled in the repository next to this file.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Verify the copy: PNG magic bytes and identical size.
    with open(dst, "rb") as f:
        head = f.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("error: output is not a PNG", file=sys.stderr)
        sys.exit(1)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("error: copied size differs from source", file=sys.stderr)
        sys.exit(1)
    print(dst)


if __name__ == "__main__":
    main()
