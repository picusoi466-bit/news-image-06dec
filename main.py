"""6 December 2026 in One Image — entry program.

Copies the front-page image (entry.png, drawn for Sunday 6 December 2026)
into the output directory. Standard library only.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# sha256 of entry.png as shipped in this repository.
EXPECTED_SHA256 = "740db593af198876cfc7492f463e3ed9f258c5037099783b37bf53dc330afa58"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if sha256_of(src) != EXPECTED_SHA256:
        print("error: entry.png sha256 mismatch", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    if sha256_of(dst) != EXPECTED_SHA256:
        print("error: copied entry.png sha256 mismatch", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
