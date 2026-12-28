"""Build a reviewer copy from two validated proofs and a pinned verification kit."""

from argparse import ArgumentParser
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from figure_text import ordered_figures, workbook


@dataclass(frozen=True)
class Paper:
    main: str
    companion: str
    kit: str
    evidence_key: str
    scope: str


PAPERS = {
    "layout-lookahead": Paper(
        "article", "sensitivity", "layout", "artifact",
        "Start with Immediate Execution with Activation Feedback.\n"
        "Checks 36 to 38 certify the maximum number of legal precision plans.\n"
        "Checks 39 and 40 verify the recorded feedback traces and price changes.\n"
        "A larger set of plans does not imply a faster or more accurate model.\n\n"
        "For upstream control, change a precision flag in demos/layout-stream.html.\n"
        "Check 21 verifies coverage of dispatch entries. Checks 28 to 31 verify\n"
        "the 37-bit codes when the sender sees three future requests.",
    ),
    "pavt-pbqp": Paper(
        "ccis", "evidence", "pbqp", "graphs",
        "Start with the vertex orders in demos/pbqp-witness.html and the\n"
        "schedules in demos/pbqp-stopping.html. Check 22 compares fixed orders\n"
        "with optimal child choices. Checks 25 and 26 replay worker assignments\n"
        "and the measured costs of resuming searches. The proof also uses a\n"
        "separate C++ enumeration documented in the verification README.\n\n"
        "The export speedups compare two exact methods at equal worker counts.\n"
        "Check 24 distinguishes image error from deviation from FP32 output.\n"
        "Check 15 audits a faster approximate method on a new fit.",
    ),
}
ROOT = Path(__file__).resolve().parents[2]


def evidence_revision(folder, key):
    references = (folder/"parts/references.tex").read_text()
    entry, = re.findall(r"\\bibitem\{" + key + r"\}(.+?)(?=\n\\(?:bibitem|end\{|fi)|\Z)",
                        references, flags=re.DOTALL)
    commit, = re.findall(r"github\.com/Vokerlee/tensor-inference-experiments/"
                         r"(?:tree|blob)/([0-9a-f]{40})/", entry)
    return commit


def extract_evidence(kit, revision):
    with ZipFile(kit) as source:
        manifest = json.loads(source.read("manifest.json"))
        if revision != manifest["revision"]:
            raise ValueError("The verification archive does not match the cited revision")
        for name, digest in manifest["sha256"].items():
            if sha256(source.read(name)).hexdigest() != digest:
                raise ValueError(f"Evidence checksum failed for {name}")
        return {"demos/"+Path(name).name: source.read(name)
                for name in manifest["sha256"] if name.startswith("docs/") and name.endswith(".html")}


def collect_proof(folder, stem, files, scratch):
    name = folder.name + ("" if stem == "article" else "-"+stem)
    pdf = Path("build")/(stem+".pdf")
    source = scratch/(name+"-source.zip")
    for args in (["check_conference_pdf.py", pdf], ["package_manuscript.py", pdf, source]):
        script, *inputs = args
        subprocess.run(["python3", "-B", folder.parent/"scripts"/script, *inputs],
                       cwd=folder, check=True)
    files[name+".pdf"] = (folder/pdf).read_bytes()
    files["sources/"+source.name] = source.read_bytes()
    return name+".pdf"


def check_author_space(source, stem):
    """Estimate page count with missing author material using an isolated copy."""
    with TemporaryDirectory() as work:
        with ZipFile(source) as archive:
            archive.extractall(work)
        article = Path(work)/"article.tex"
        text = article.read_text()
        contents = "\n".join(p.read_text() for p in Path(work).rglob("*.tex"))
        markers = []
        if r"\email{" not in contents:
            markers.append(r"\maketitle")
        if "Disclosure of Interests" not in contents:
            markers.append(r"\begin{credits}")
        if not markers:
            return
        for marker in markers:
            if text.count(marker) != 1:
                raise ValueError(f"Unknown manuscript structure at {marker}")
            text = text.replace(marker, marker + "\n" + r"\vspace*{3\baselineskip}")
        article.write_text(text)
        build = subprocess.run(
            ["latexmk", "-pdf", "-no-shell-escape", "-interaction=nonstopmode",
             "-halt-on-error", stem+".tex"], cwd=work, text=True, timeout=150,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, errors="replace")
        if build.returncode:
            raise RuntimeError(build.stdout[-1200:])
        info = subprocess.check_output(["pdfinfo", stem+".pdf"], cwd=work, text=True)
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE)[1])
        print(f"Author space estimate with {3*len(markers)} extra lines: {pages} pages")
        if pages > 15:
            print("::warning::Check the page count when author information is complete")


def bundle(folder, paper, kit, destination):
    revision = evidence_revision(folder, paper.evidence_key)
    files = extract_evidence(kit, revision)
    files["verification/"+kit.name] = kit.read_bytes()
    files["submission-en.txt"] = (folder/"submission-en.txt").read_bytes()
    heading = files["submission-en.txt"].decode().splitlines()[0]
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=folder, text=True).strip()
    with TemporaryDirectory() as temp:
        main = collect_proof(folder, paper.main, files, Path(temp))
        extra = collect_proof(folder, paper.companion, files, Path(temp))
        check_author_space(Path(temp)/(Path(main).stem+"-source.zip"), paper.main)
    entries = json.loads((folder/"figure-descriptions.json").read_bytes())
    used = set()
    for stem, pdf in ((paper.main, main), (paper.companion, extra)):
        labels = ordered_figures(folder/"build"/(stem+".aux"))
        used.update(labels)
        descriptions = [entries[label] for label in labels]
        files["accessibility/"+Path(pdf).stem+"-figures.xlsx"] = workbook(pdf, descriptions)
    if unused := set(entries) - used:
        raise ValueError(f"Unmatched figure descriptions: {sorted(unused)}")
    files["README.txt"] = f"""{heading}
Author review copy

Read {main} first. The separate supplement is {extra}.
The file submission-en.txt contains the title, authors, keywords and abstract.
The archive is for author review. Upload only the files requested by the venue.
The main PDF uses the Springer computer science proceedings class.
The separate Excel files in accessibility/ provide alternative text.

Before submission
1. Confirm names, order, contributions and affiliations with all authors.
2. Mark one corresponding author and include the approved email address.
3. Confirm funding and competing interests. Supply the disclosure of
   interests and review the description of AI assistance with the authors.
4. Check the target venue's current template and page count after edits.
   Submit each work to only one venue at a time.

{paper.scope}

Extract verification/{kit.name} in a fresh directory.
With Python 3.12 run python verify.py --list or python verify.py.
These tests use archived measurements. See the enclosed README.md.
Extract each source archive separately and follow BUILD.txt.

Manuscript
https://github.com/Vokerlee/energy-efficient-inference-phd/tree/{commit}/publications/{folder.name}
Evidence
https://github.com/Vokerlee/tensor-inference-experiments/tree/{revision}

Verify the extracted files with sha256sum -c SHA256SUMS.
""".encode()
    files["SHA256SUMS"] = "".join(
        f"{sha256(content).hexdigest()}  {name}\n" for name, content in sorted(files.items())
    ).encode()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination/(folder.name+"-review.zip")
    with TemporaryDirectory(dir=destination) as temp:
        staged = Path(temp)/target.name
        with ZipFile(staged, "w") as archive:
            for name, content in sorted(files.items()):
                archive.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
        with ZipFile(staged) as archive:
            for name, content in files.items():
                if archive.read(name) != content:
                    raise ValueError(f"Unexpected archive content for {name}")
        staged.replace(target)
    print(target, sha256(target.read_bytes()).hexdigest())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("paper", choices=PAPERS)
    parser.add_argument("--archives", type=Path)
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    paper = PAPERS[args.paper]
    folder = ROOT/"publications"/args.paper
    if args.archives is None and args.destination is None:
        print(evidence_revision(folder, paper.evidence_key))
    elif args.archives is not None and args.destination is not None:
        bundle(folder, paper, args.archives/(paper.kit+"-verification.zip"), args.destination)
    else:
        parser.error("--archives and --destination must be supplied together")
