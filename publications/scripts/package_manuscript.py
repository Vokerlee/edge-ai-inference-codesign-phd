"""Package the actual LaTeX inputs and verify a clean offline rebuild."""

from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def manuscript_files(pdf):
    """Use the TeX recorder, never a recursive copy of the working directory."""
    root = Path.cwd()
    files = {}
    for line in pdf.with_suffix(".fls").read_text().splitlines():
        if not line.startswith("INPUT "):
            continue
        path = Path(line[6:]).resolve()
        if not path.is_relative_to(root):
            continue
        name = path.relative_to(root)
        if path.suffix == ".tex":
            assert name.parts[0] != "build", name
            files[name.as_posix()] = path.read_bytes()
        if name == Path("build/llncs.cls"):
            files["llncs.cls"] = path.read_bytes()
    if pdf.stem == "ccis" or root.name == "layout-lookahead":
        assert "llncs.cls" in files
    assert pdf.with_suffix(".tex").name in files
    return files


def package(pdf, output):
    files = manuscript_files(pdf)
    entry = pdf.with_suffix(".tex").name
    note = f"""Compile {entry} with pdfLaTeX and TikZ. Run the following in this folder.

latexmk -pdf -no-shell-escape -halt-on-error {entry}

The package contains the files read by TeX for this edition. Install
standard TeX Live LaTeX, fonts and graphics packages before building.
"""
    if "llncs.cls" in files:
        note += """
The unmodified llncs.cls is copyright 1996–2025 Springer.
LLNCS 2.26 is distributed under CC BY 4.0 or later.
https://ctan.org/pkg/llncs
https://creativecommons.org/licenses/by/4.0/
"""
    files["BUILD.txt"] = note.encode()
    with ZipFile(output, "w") as archive:
        for name, blob in sorted(files.items()):
            archive.writestr(ZipInfo(name), blob, compress_type=ZIP_DEFLATED)
    return entry


def page_digests(path, folder):
    prefix = folder / "page"
    subprocess.run(["pdftoppm", "-scale-to", "940", path, prefix], check=True)
    pages = sorted(folder.glob("page-*.ppm"))
    assert pages
    return [sha256(p.read_bytes()).digest() for p in pages]


def verify(pdf, output, entry):
    with TemporaryDirectory() as name:
        tmp = Path(name)
        work = tmp / "source"
        with ZipFile(output) as archive:
            archive.extractall(work)
        build = subprocess.run(
            ["latexmk", "-pdf", "-no-shell-escape", "-interaction=nonstopmode",
             "-halt-on-error", entry], cwd=work, text=True, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, errors="replace", timeout=150)
        if build.returncode:
            raise RuntimeError(build.stdout[-2200:])
        copy = work / pdf.name

        def content(path):
            return subprocess.check_output(["pdftotext", "-layout", path, "-"])

        assert content(pdf) == content(copy), "Text changed on clean rebuild"
        reference = page_digests(pdf, tmp)
        assert reference == page_digests(copy, work), "Rendered pages changed on clean rebuild"
        print(output, len(reference), "pages match in text and rendering")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to compare editions")
    proof, target = map(Path, sys.argv[1:])
    verify(proof, target, package(proof, target))
