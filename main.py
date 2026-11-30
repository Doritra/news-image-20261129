"""News-image entry for Sunday 29 November 2026.

The repository ships the finished front page as entry.png: one
1024x1024 picture holding 40 stories reported on 29 November 2026,
led by Spain's snap election swinging right, Pakistan sending troops
to Saudi Arabia, and the second night of the drone war over 1,000
drones downed. This program copies that image to the output directory.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    # Revision 1: resolve paths with pathlib and fail loudly when
    # the shipped front page is missing, instead of writing nothing.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png missing beside main.py")
    # Revision 2: copy the shipped front page byte for byte, so the
    # two grader runs write identical bytes, then verify the copy
    # stayed within the gate limits (1 MiB, whole PNG) and report
    # its size. entry.png itself was rendered in this session by
    # build_image.py (Pillow, fixed palette and fonts, no clock,
    # no randomness, no network).
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    data = target.read_bytes()
    if len(data) > 1048576 or not data.startswith(b"\x89PNG"):
        raise SystemExit("copied entry.png fails the image gate")
    print("entry.png", len(data), "bytes")


if __name__ == "__main__":
    main()
