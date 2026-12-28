"""Check the two English conference proofs and their plain-text abstracts."""

import json
from pathlib import Path
import re
import subprocess
import sys


def normalized(text):
    return " ".join(text.split())


def abstract():
    text = Path("parts/abstract.tex").read_text()
    content = text.split(r"\begin{abstract}", 1)[1]
    body = re.split(r"\\(?:keywords|ifdefined|end\{abstract\})", content)[0]
    keywords = re.search(r"\\keywords\{([^}]+)\}", text)
    return normalized(body.replace(r"\%", "%")), normalized(keywords[1].replace(r"\and", ","))


def float_references(path):
    """Match typeset float labels to actual clickable references in this proof."""
    aux = path.with_suffix(".aux").read_text()
    expected = re.findall(r"^\\@writefile\{lo[ft]\}\{\\contentsline\s*\{(figure|table)\}",
                          aux, flags=re.MULTILINE)
    anchors = re.findall(r"^\\newlabel\{((?:fig|tab):[^}]+)\}.*?"
                         r"\{((?:figure|table)\.[^}]+)\}", aux, flags=re.MULTILINE)
    for kind in ("figure", "table"):
        names = {target for _, target in anchors if target.startswith(kind + ".")}
        assert len(names) == expected.count(kind), (path, kind, expected, anchors)
    assert anchors, f"Missing float labels in {path}"
    objects = json.loads(subprocess.check_output(
        ["qpdf", "--json", "--json-key=qpdf", path], text=True))["qpdf"][1]
    destinations = set()
    for entry in objects.values():
        item = entry.get("value")
        if not isinstance(item, dict):
            continue
        action = item.get("/A", item)
        if isinstance(action, dict) and action.get("/S") == "/GoTo":
            target = action.get("/D")
            if isinstance(target, str):
                destinations.add(target.removeprefix("u:"))
    missing = [key for key, target in anchors if target not in destinations]
    assert not missing, f"No PDF reference to {missing} in {path}"
    print(path, "linked figures", expected.count("figure"), "tables", expected.count("table"))


def inspect(path):
    def output(*cmd):
        return subprocess.check_output([*cmd, path], text=True)

    info = output("pdfinfo")
    fields = dict(line.split(":", 1) for line in info.splitlines() if ":" in line)
    pages = int(fields["Pages"])
    title, authors, tags, summary = Path("submission-en.txt").read_text().strip().split("\n\n")
    keywords = tags.removeprefix("Keywords\n")
    claim = summary.removeprefix("Abstract\n")
    tex_body, tex_keywords = abstract()
    assert tags.startswith("Keywords\n") and summary.startswith("Abstract\n")
    assert normalized(claim) == tex_body, "Update the English submission abstract"
    assert tex_keywords.replace(" ,", ",").casefold() == keywords.casefold()
    assert fields["Author"].strip() == authors
    supplements = {
        "evidence": "Supporting Experiments for Parallel PBQP Search",
        "sensitivity": "Kernel Selection with Hidden Prices or Short Messages",
    }
    expected = supplements.get(path.stem, title)
    assert fields["Title"].strip() == expected
    if path.stem == "ccis" or (Path.cwd().name == "layout-lookahead" and path.stem == "article"):
        assert 12 <= pages <= 15, f"PaVT full paper length: {pages}"
    details = output("pdfinfo", "-f", "1", "-l", str(pages))
    sizes = re.findall(r"^Page\s+\d+ size:\s+(.+)$", details, re.MULTILINE)
    assert len(sizes) == pages and all(s.endswith("(A4)") for s in sizes), sizes
    fonts = output("pdffonts").splitlines()[2:]
    assert fonts and all(row.split()[-5] == "yes" and "Type 3" not in row for row in fonts)
    float_references(path)
    print(path, authors, pages, "A4 pages,", len(tex_body.split()), "words in synchronized abstract")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to check manuscript proofs")
    inspect(Path(sys.argv[1]))
