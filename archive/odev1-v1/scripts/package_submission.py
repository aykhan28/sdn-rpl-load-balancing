#!/usr/bin/env python3
"""Build the Assignment 1 submission archive: aykhan_shirinzade_odev1.zip

Usage:
    python3 scripts/package_submission.py --pdf path/to/report.pdf [--out DIR]

Archive layout (everything at the top level, mirroring v2/ so README paths work):
    aykhan_shirinzade_odev1.pdf     final report
    README.md                       build/run instructions (v2/README.md)
    contiki-classic-sdn.patch       Contiki-NG kernel patch
    src/, src_x<K>/                 firmware sources + Makefile (no build/)
    sims/*.csc                      Cooja scenarios (controller JS embedded)
    scripts/                        controller generator, runner, analysis scripts
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / "v2"
ZIP_NAME = "aykhan_shirinzade_odev1.zip"
PDF_NAME = "aykhan_shirinzade_odev1.pdf"
MAX_PAGES = 10

SRC_EXT = {".c", ".h"}
# One-off code mutators used during development; not part of the deliverable.
SCRIPT_SKIP = re.compile(r"^patch_.*\.py$")
# Debug scenario, not presented in the report.
CSC_SKIP = re.compile(r"_quick_")

FORBIDDEN_PARTS = {"CLAUDE.md", ".claude", "logs", ".venv", "third_party", ".git",
                   "__pycache__", "build"}
FORBIDDEN_SUFFIX = {".log", ".aux", ".toc", ".pyc", ".out", ".zip", ".pcap"}


def pdf_pages(path: Path) -> int | None:
    """Page count without third-party deps; tries pypdf first."""
    try:
        from pypdf import PdfReader  # type: ignore
        return len(PdfReader(str(path)).pages)
    except Exception:
        pass
    data = path.read_bytes()
    n = len(re.findall(rb"/Type\s*/Page(?![s\w])", data))
    if n:
        return n
    counts = [int(c) for c in re.findall(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)", data, re.S)]
    return max(counts) if counts else None


def collect() -> list[tuple[Path, str]]:
    files: list[tuple[Path, str]] = [
        (V2 / "README.md", "README.md"),
        (V2 / "contiki-classic-sdn.patch", "contiki-classic-sdn.patch"),
    ]
    for d in sorted([V2 / "src", *V2.glob("src_x*")]):
        for f in sorted(d.iterdir()):
            if f.is_file() and (f.suffix in SRC_EXT or f.name == "Makefile"):
                files.append((f, f"{d.name}/{f.name}"))
    for f in sorted((V2 / "sims").glob("*.csc")):
        if not CSC_SKIP.search(f.name):
            files.append((f, f"sims/{f.name}"))
    for f in sorted((V2 / "scripts").iterdir()):
        if f.is_file() and f.suffix in {".py", ".sh"} and not SCRIPT_SKIP.match(f.name):
            files.append((f, f"scripts/{f.name}"))
    return files


def check(arcname: str) -> None:
    parts = arcname.split("/")
    if FORBIDDEN_PARTS.intersection(parts) or Path(arcname).suffix in FORBIDDEN_SUFFIX:
        raise SystemExit(f"forbidden entry would be archived: {arcname}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", type=Path, required=True, help="final report PDF")
    ap.add_argument("--out", type=Path, default=ROOT, help="output directory (default: repo root)")
    a = ap.parse_args()

    if not a.pdf.is_file():
        print(f"error: report PDF not found: {a.pdf}", file=sys.stderr)
        return 1
    pages = pdf_pages(a.pdf)
    print(f"report: {a.pdf} -> {PDF_NAME}, pages: {pages if pages is not None else 'unknown'}")
    if pages is not None and pages > MAX_PAGES:
        print(f"WARNING: report has {pages} pages (limit {MAX_PAGES})", file=sys.stderr)

    entries = [(a.pdf, PDF_NAME), *collect()]
    for src, arc in entries:
        if not src.is_file():
            print(f"error: missing {src}", file=sys.stderr)
            return 1
        check(arc)

    out = a.out / ZIP_NAME
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for src, arc in entries:
            z.write(src, arc)
    print(f"wrote {out} ({out.stat().st_size / 1024:.1f} KiB, {len(entries)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
