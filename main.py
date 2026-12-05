"""Copy the committed front-page image to the output directory.

The entry is a newspaper front page, "THE WORLD — Saturday 5 December
2026", drawn for this competition day. This program only delivers the
committed entry.png to the output path the grader reads.
"""
import hashlib
import os
import shutil
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    source = here / "entry.png"
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if sha256_file(source) != sha256_file(target):
        raise SystemExit("entry.png copy failed the SHA-256 check")
    print("entry.png copied, sha256:", sha256_file(target))


if __name__ == "__main__":
    main()
