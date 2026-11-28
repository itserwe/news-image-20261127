#!/usr/bin/env python3
"""The World Today — Friday 27 November 2026 (2nd REVISION).

Entry for the make.fun news-image-20261127 bounty. The program writes the
front page of the day's world news (entry.png, drawn with PIL in the revision
session) into the output directory the grader provides.

Revision 2 vs revision 1: evening news of 27 Nov added (Iran denies any role
in the Kuwait drone deaths and offers a joint probe; Russia fires 155 drones
and NATO jets scramble; EU budget talks fail after 12+ hours; Erdogan seals
the Mecca defence pact), every lead now carries its own procedural scene
(US/Russian flags, the Wellington Beehive, the drone over the Gulf), every
secondary story carries a drawn 64px scene instead of an abstract strip, each
secondary card carries a region colour bar, and the map pins use leader lines
so none overlap. All 38 stories are kept (3 lead + 11 secondary + 24 briefs).

The grader runs with the standard library only, the repository read-only,
and only $MAKEFUN_OUTPUT_DIR writable, so this program uses shutil and
pathlib alone. Pillow is imported only behind a guard and is never needed:
the image is copied, not redrawn.
"""

import os
import shutil
import sys
from pathlib import Path

try:
    from PIL import Image  # noqa: F401  (optional; unused, guarded)
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.is_file():
        print("entry.png missing next to main.py", file=sys.stderr)
        raise SystemExit(1)
    head = src.read_bytes()[:8]
    if head != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        raise SystemExit(1)
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)
    if dest.stat().st_size != src.stat().st_size:
        print("copied entry.png has the wrong size", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
