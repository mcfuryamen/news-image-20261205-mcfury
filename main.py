"""News Image 5 Dec 2026 - entrypoint (standard library only).

The finished newspaper image ships in this directory as entry.png.
This program copies it, unchanged, into the harness output directory.
It does no rendering, no font work, no network access, and uses no
timestamps or randomness, so the result is fully deterministic.
"""

import hashlib
import os
import shutil
from pathlib import Path


def _sha256(path):
    """Return the hex sha256 digest of the file at *path*."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _copy_entry(source, destination):
    """Copy *source* to *destination*; return the copied byte count."""
    shutil.copyfile(source, destination)
    return destination.stat().st_size


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png missing next to main.py")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"

    copied = _copy_entry(source, target)

    # Built-in self-check: the copy must be byte-identical to the source.
    if copied != source.stat().st_size:
        raise SystemExit("self-check failed: copied size differs from source")
    if _sha256(source) != _sha256(target):
        raise SystemExit("self-check failed: copied bytes differ from source")

    print(f"OK entry.png {copied} bytes sha256={_sha256(target)}")


if __name__ == "__main__":
    main()
