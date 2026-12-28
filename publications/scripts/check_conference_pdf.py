"""Check the two English conference proofs and their plain-text abstracts."""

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
    expected = title if path.stem != "evidence" else "Supporting Experiments for Parallel PBQP Search"
    assert fields["Title"].strip() == expected
    if path.stem == "ccis" or Path.cwd().name == "layout-lookahead":
        assert 12 <= pages <= 15, f"PaVT full paper length: {pages}"
    details = output("pdfinfo", "-f", "1", "-l", str(pages))
    sizes = re.findall(r"^Page\s+\d+ size:\s+(.+)$", details, re.MULTILINE)
    assert len(sizes) == pages and all(s.endswith("(A4)") for s in sizes), sizes
    fonts = output("pdffonts").splitlines()[2:]
    assert fonts and all(row.split()[-5] == "yes" and "Type 3" not in row for row in fonts)
    print(path, authors, pages, "A4 pages,", len(tex_body.split()), "words in synchronized abstract")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to check manuscript proofs")
    inspect(Path(sys.argv[1]))
