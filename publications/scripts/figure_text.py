"""Pair figure descriptions with the numbers in a compiled LaTeX proof."""

from io import BytesIO
from pathlib import Path
import re


LABEL = re.compile(r"^\\newlabel\{(fig:[^}]+)\}\{\{(\d+)\}", re.MULTILINE)


def ordered_figures(aux: Path) -> list[str]:
    pairs = LABEL.findall(aux.read_text())
    ids = sorted((int(number), label) for label, number in pairs)
    if not ids or [number for number, _ in ids] != list(range(1, len(ids) + 1)):
        raise ValueError(f"Missing or duplicate figure numbers in {aux}")
    return [label for _, label in ids]


def workbook(title: str, descriptions: list[str]) -> bytes:
    """Write an editable two-column sheet and verify the exported values."""
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill

    rows = [("Figure", "Alternative text")]
    for number, text in enumerate(descriptions, start=1):
        if not text.strip() or text[0] in "=+-@" or text != text.strip():
            raise ValueError(f"Invalid description for figure {number}")
        rows.append((f"Fig. {number}", text))

    book = Workbook()
    book.properties.title = title
    book.properties.creator = "Publication tools"
    sheet = book.active
    sheet.title = "Figures"
    sheet.freeze_panes = "B2"
    sheet.sheet_view.showGridLines = False
    sheet.column_dimensions["A"].width = 14
    sheet.column_dimensions["B"].width = 90
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.print_title_rows = "1:1"
    for index, row in enumerate(rows, start=1):
        sheet.append(row)
        header = index == 1
        sheet.row_dimensions[index].height = 25 if header else 72
        shade = "164763" if header else ("EAF3F6" if index % 2 == 0 else "FFFFFF")
        for cell in sheet[index]:
            cell.font = Font(name="Calibri", size=11, bold=header or cell.column == 1,
                             color="FFFFFF" if header else "142D3B")
            cell.alignment = Alignment(wrap_text=True, vertical="center", indent=1)
            cell.fill = PatternFill(fill_type="solid", fgColor=shade)
    stream = BytesIO()
    book.save(stream)
    stream.seek(0)
    check = load_workbook(stream, read_only=True, data_only=True)
    try:
        if list(check.active.values) != rows:
            raise ValueError("Figure numbers or descriptions changed during export")
    finally:
        check.close()
    return stream.getvalue()
