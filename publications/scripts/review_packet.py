"""Build a reviewer copy from two validated proofs and a pinned verification kit."""

from argparse import ArgumentParser
import csv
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
    table_source: str
    table_label: str
    scope: str


PAPERS = {
    "layout-lookahead": Paper(
        "article", "sensitivity", "layout", "artifact", "transfer.tex", "tab:localprice",
        "Start with the three cases below. Open demos/ in the outer directory.\n"
        "Run the scripts/ commands inside the extracted verification kit.\n"
        "They need only Python 3.12.\n\n"
        "1. A fixed sequence of requests. In demos/layout-stream.html change\n"
        "   one precision bit. Compare when the dispatcher can select a kernel.\n"
        "2. The application may veto INT8. Open demos/layout-recovery.html,\n"
        "   then run python -B -S scripts/layout_deploy.py --votes 100001111000\n"
        "   to compare two policies with identical votes.\n"
        "3. Earlier kernels can change later votes. Run\n"
        "   python -B -S scripts/layout_feedback_table.py --output guarded.bin\n"
        "   and repeat without --output but with --mode mixed. The whole-block policy\n"
        "   can change, while the mixed policy retains the original schedule.\n"
        "   For your own cost tables, start with docs/layout-apply.md.\n"
        "   It includes a two-block input and the runtime byte format.\n\n"
        "Checks 50 and 51 establish the price comparisons and fixed controls.\n"
        "Check 52 distinguishes changes in predictions from changes in price.\n"
        "Check 53 permits different votes after a change. Check 54 tests the\n"
        "effect of protecting the last block on separate images.\n"
        "Checks 55 and 56 test whether greedy suffices and charge preparation.\n"
        "Checks 57 and 58 compare one extra activation test with continuing.\n"
        "Check 59 allows tests before and between fixed commitments.\n"
        "Check 60 compares local and compiled choices on separate images.\n"
        "Checks 61 and 62 price a change after earlier layouts are fixed.\n"
        "Check 63 tests price margins on frozen paths and replays paired times.\n"
        "Check 64 covers four networks, partial INT8, BF16 and activation test costs.\n"
        "To try the switch rule, run python -B -S scripts/layout_switch_table.py\n"
        "docs/layout-switch.json --profile demo --mask 1 --allowance 3 --votes 01\n"
        "as one command. With an allowance of 2 the program stays in FP32.\n"
        "In check 58, one change on 5,000 inputs preserved the total number\n"
        "correct but changed 16 top predictions. Check both quantities.\n"
        "The prices certify an additive model. Measure latency and quality\n"
        "on your deployment before adopting the compiled table.",
    ),
    "pavt-pbqp": Paper(
        "ccis", "evidence", "pbqp", "graphs", "export.tex", "tab:sources",
        "Start with demos/pbqp-witness.html. Try omitting one position from\n"
        "the nine-position edit. Then use demos/pbqp-stopping.html to compare\n"
        "proof deadlines with the number of workers.\n\n"
        "To verify the reported optima before building any native code, run\n"
        "python -B scripts/pbqp_integer_check.py with NumPy 2.5.4 from the\n"
        "extracted verification directory. To try your own filter, read\n"
        "docs/pbqp-fitting.md and run python -B scripts/pbqp_fit.py on Linux\n"
        "with GCC 13 and OpenMP. The example checks 19,683 assignments.\n\n"
        "Check 24 compares image errors with different targets. Checks 25 and\n"
        "26 separate scheduling bounds from CPU timings. Check 30 compares\n"
        "complete exports on each method's own inputs. Check 31 bounds the\n"
        "benefit of starting additional orders when the queue drains.\n"
        "For an existing layer, open Keep admissible filters in\n"
        "docs/pbqp-fitting.md. Check 32 identifies necessary edits. On the\n"
        "enclosed 64-channel layer, six assignments require replacement.\n"
        "Check 33 shows why an old list can miss violations after refitting.\n"
        "The reported export speedups compare exact methods. A certified\n"
        "fit alone cannot establish image quality on new inputs.",
    ),
}
ROOT = Path(__file__).resolve().parents[2]


def evidence_revision(folder, key):
    references = (folder/"parts/references.tex").read_text()
    entry, = re.findall(r"\\bibitem\{" + key + r"\}(.+?)(?=\n\\(?:bibitem|end\{|fi)|\Z)",
                        references, flags=re.DOTALL)
    commit, = re.findall(r"github\.com/Vokerlee/inference-tensor-graph-experiments/"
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


def published_rows(folder, source_name, table_label):
    """Read the plain-text cells in the measured comparison, including the header."""
    source = (folder/"parts"/source_name).read_text()
    label = r"\label{" + table_label + "}"
    if source.count(label) != 1:
        raise ValueError(f"Expected one comparison table with label {table_label}")
    table = source.split(label)[1].split(r"\end{table}")[0]
    return [[cell.strip() for cell in line.strip()[:-2].split("&")]
            for line in table.splitlines() if line.rstrip().endswith(r"\\")]


def check_schedules(folder, command, root):
    """Compare raw batch timings with the printed scheduling table."""
    result = subprocess.check_output([*command, "--schedules"], cwd=root, timeout=60)
    records = list(csv.reader(result.decode().splitlines()))[1:]
    table = published_rows(folder, "portfolios.tex", "tab:racecosts")
    if len(records) != 6 or records != table[2:]:
        raise ValueError(f"Scheduling comparison disagrees with tab:racecosts: {records}")
    print(f"Matched {len(records)} schedules in tab:racecosts")
    return result


def check_vote_groups(folder, command, root):
    """Match the supplement's nine numerical columns, including unobserved votes."""
    result = subprocess.check_output([*command, "--by-vote"], cwd=root, timeout=60)
    records = list(csv.reader(result.decode().splitlines()))[1:]
    table = published_rows(folder, "vetoes.tex", "tab:voteaudit")
    # The two heading rows name the grouped columns, then individual fields.
    expected = [[cell.strip("$").replace("--", "-") for cell in row] for row in table[2:]]
    if not records or records != expected:
        raise ValueError(f"Dispatch comparison disagrees with tab:voteaudit: {records}")
    print(f"Matched {len(records)} decision groups in tab:voteaudit")
    return result


def check_table(folder, paper, kit, files):
    """Recreate the comparison from the same ZIP, without unpacking the full kit."""
    script = "reproduce_table.py"
    files[script] = (folder/script).read_bytes()
    with TemporaryDirectory() as work:
        root = Path(work)
        (root/script).write_bytes(files[script])
        (root/"verification").mkdir()
        (root/"verification"/kit.name).write_bytes(files["verification/"+kit.name])
        command = ["python3", "-I", "-S", script]
        result = subprocess.check_output(command, cwd=root, timeout=60)
        rows = list(csv.reader(result.decode().splitlines()))
        if rows != published_rows(folder, paper.table_source, paper.table_label):
            raise ValueError(f"Measured rows disagree with {paper.table_label}: {rows}")
        if paper.kit == "layout":
            files["vote-groups.csv"] = check_vote_groups(folder, command, root)
        elif paper.kit == "pbqp":
            for name in ("taesd3-native.json", "taef1-native.json"):
                raw = (kit.parent/name).read_bytes()
                files["verification/"+name] = raw
                (root/"verification"/name).write_bytes(raw)
            files["schedules.csv"] = check_schedules(folder, command, root)
        subprocess.run([*command, "--pairs"], cwd=root, check=True, timeout=60,
                       stdout=subprocess.DEVNULL)
    files["comparison.csv"] = result
    print(f"Matched {len(rows)-1} measured rows in {paper.table_label}")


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
    check_table(folder, paper, kit, files)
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
    extra_check = ""
    if paper.kit == "layout":
        extra_check = """Run python reproduce_table.py --by-vote to reproduce vote-groups.csv.
A dash indicates a skipped test. Price differences are in nanoseconds.
The last two columns count measured slowdowns relative to the fixed schedule.
"""
    elif paper.kit == "pbqp":
        extra_check = """Run python reproduce_table.py --schedules to reproduce schedules.csv.
The two verification/*-native.json files contain 15 timed trials per decoder.
Faster counts paired trials below the four-worker volume time, including setup.
"""
    files["README.txt"] = f"""{heading}
Author review copy

Read {main} first. The separate supplement is {extra}.
The file submission-en.txt contains the title, authors, keywords and abstract.
The archive is for author review. Upload only the files requested by the venue.
The main PDF uses the Springer computer science proceedings class.
The separate Excel files in accessibility/ provide alternative text.

Quick check from the outer directory with Python 3.12
Run python reproduce_table.py to regenerate comparison.csv from the enclosed ZIP.
Run python reproduce_table.py --pairs > pairs.csv to inspect the paired timings.
{extra_check}These commands read archived measurements and require no external packages.
To verify this package on Linux, run sha256sum -c SHA256SUMS here.

Full verification
Extract verification/{kit.name} into a fresh directory.
Inside it run python verify.py --list, then python verify.py for all checks.
See its README.md for dependencies of the optional examples.
Open demos/ in the outer directory to try the interactive examples.
Extract each source archive separately and follow its BUILD.txt.

Before submission
1. Confirm names, order, contributions and affiliations with all authors.
2. Mark one corresponding author and include the approved email address.
3. Confirm funding and competing interests. Supply the disclosure of
   interests and review the description of AI assistance with the authors.
4. Check the target venue's current template and page count after edits.
   Submit each work to only one venue at a time.

{paper.scope}

Manuscript
https://github.com/Vokerlee/edge-ai-inference-codesign-phd/tree/{commit}/publications/{folder.name}
Evidence
https://github.com/Vokerlee/inference-tensor-graph-experiments/tree/{revision}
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
