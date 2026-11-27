#!/usr/bin/env python3
"""news-image-20261127: write the front-page image to the output directory.

The entry image is a newspaper-style front page summing up the world news
of Friday 27 November 2026. The program runs with no network: it copies the
entry.png shipped beside this file to MAKEFUN_OUTPUT_DIR/entry.png
(or /output/entry.png inside the grader container).
"""

import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

SRC = HERE / "entry.png"
DST = OUT / "entry.png"

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, DST)
digest = hashlib.sha256(DST.read_bytes()).hexdigest()
print(f"wrote {DST} ({DST.stat().st_size} bytes, sha256 {digest})")
