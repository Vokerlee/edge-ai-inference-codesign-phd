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
        "In demos/layout-stream.html change a precision flag and follow each packet.\n"
        "The initial-message table assumes a producer that knows the plan.\n"
        "Check 21 verifies coverage of its valid transitions on complete plans.\n"
        "Checks 28 to 31 verify the 37-bit codes with a three-request sender.\n"
        "Recorded execution tests compare routes and output tensors.",
    ),
    "pavt-pbqp": Paper(
        "ccis", "evidence", "pbqp", "graphs",
        "Use demos/pbqp-witness.html to inspect a local minimum and\n"
        "demos/pbqp-stopping.html to compare search schedules. Checks 17 and\n"
        "18 price scheduling in expansion rounds. The export timings compare\n"
        "two exact methods. Check 15 covers approximate search on a fresh fit.",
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
Confirm authorship details, declarations and venue instructions before submission.
Separate Excel files in accessibility/ give alternative text for each PDF.
Use these if the proceedings editors request figure descriptions.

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
