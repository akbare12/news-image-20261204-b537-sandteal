#!/usr/bin/env python3
"""Copy the rendered front page to the output directory (stdlib only)."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dst) != os.path.abspath(SRC):
        shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
