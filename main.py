#!/usr/bin/env python3
"""The World Today: 27 November 2026.

Copies the newspaper image this repository holds to the grader's
output folder. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f_in, open(dst, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)
    os.chmod(dst, 0o644)
    # The gate caps the image at 1 MiB; refuse to hand over an oversize file.
    if os.path.getsize(dst) > 1048576:
        raise SystemExit("entry.png exceeds the 1 MiB gate limit")


if __name__ == "__main__":
    main()
