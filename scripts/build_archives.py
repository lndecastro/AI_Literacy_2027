"""Regenerate the downloadable ZIP archives from their source folders.

Run from the repository root whenever a file in book/data/cases/ or
book/data/context_exercise/ changes:

    python scripts/build_archives.py

Then commit the regenerated ZIP files together with the source changes.
"""
from pathlib import Path
import zipfile

DATA = Path(__file__).resolve().parent.parent / "book" / "data"

# (source folder, archive path, top-level folder name inside the archive)
ARCHIVES = [
    (DATA / "cases", DATA / "ai_literacy_2027_cases.zip", "ai_literacy_2027_cases"),
    (DATA / "context_exercise", DATA / "context_exercise.zip", "context_exercise"),
]

for src, archive, top in ARCHIVES:
    files = sorted(p for p in src.rglob("*") if p.is_file() and not p.name.startswith("."))
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, f"{top}/{f.relative_to(src).as_posix()}")
    print(f"{archive.name}: {len(files)} files")
