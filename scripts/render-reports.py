"""Render HW06 Markdown reports to printable PDFs with embedded Unicode fonts."""
import html
import os
from pathlib import Path
from xml.etree import ElementTree as ET

import markdown
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    ListFlowable, ListItem, Paragraph, SimpleDocTemplate,
    Spacer, Table, TableStyle,
)

INK = colors.HexColor("#18324A")
MUTED = colors.HexColor("#4D6476")
LINE = colors.HexColor("#D5E0E8")
PALE = colors.HexColor("#EDF3F7")
ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"

for name, file in [("Report", "arial.ttf"), ("ReportBold", "arialbd.ttf"),
                   ("ReportItalic", "ariali.ttf"), ("ReportBoldItalic", "arialbi.ttf"),
                   ("Code", "cour.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))
pdfmetrics.registerFontFamily("Report", normal="Report", bold="ReportBold",
                             italic="ReportItalic", boldItalic="ReportBoldItalic")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle("Copy", fontName="Report", fontSize=10, leading=14,
                          textColor=INK, spaceAfter=8, splitLongWords=True))
for level, size in enumerate([27, 17, 13, 11], 1):
    styles.add(ParagraphStyle(f"Title{level}", fontName="ReportBold", fontSize=size,
                              leading=size + 4, textColor=INK, spaceBefore=8, spaceAfter=8,
                              keepWithNext=True))
styles.add(ParagraphStyle("TableCell", fontName="Report", fontSize=8, leading=10.5,
                          textColor=INK, splitLongWords=True, alignment=TA_LEFT))
styles.add(ParagraphStyle("TableHeader", parent=styles["TableCell"], fontName="ReportBold",
                          textColor=colors.white))
styles.add(ParagraphStyle("CodeText", fontName="Code", fontSize=7.3, leading=10,
                          textColor=INK, spaceAfter=0.5, splitLongWords=True))


def inline(node):
    tag = node.tag
    content = html.escape(node.text or "") + "".join(
        inline(child) + html.escape(child.tail or "") for child in node)
    if tag in {"strong", "b"}:
        return "<b>" + content + "</b>"
    if tag in {"em", "i"}:
        return "<i>" + content + "</i>"
    if tag == "code":
        return '<font name="Code">' + content + '</font>'
    if tag == "br":
        return "<br/>"
    if tag == "a":
        href = node.attrib.get("href", "")
        if href.startswith("https://"):
            return '<link color="#075886" href="' + html.escape(href, quote=True) + '">' + content + '</link>'
        return '<font color="#075886">' + content + '</font>'
    return content


def table(node):
    rows = list(node.findall("./thead/tr")) + list(node.findall("./tbody/tr"))
    grid = [[Paragraph(inline(cell), styles["TableHeader" if i == 0 else "TableCell"])
             for cell in row] for i, row in enumerate(rows)]
    if not grid:
        return Spacer(1, 1)
    columns = len(grid[0])
    if columns == 2:
        widths = [132, 362]
    elif columns == 3:
        widths = [114, 128, 252]
    else:
        widths = [494 / columns] * columns
    result = Table(grid, colWidths=widths, repeatRows=1, hAlign="LEFT")
    result.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
        ("LINEBELOW", (0, -1), (-1, -1), .5, LINE),
    ]))
    return result


def flow(node):
    tag = node.tag
    if tag in {"h1", "h2", "h3", "h4"}:
        return [Paragraph(inline(node), styles["Title" + tag[1]])]
    if tag == "p":
        return [Paragraph(inline(node), styles["Copy"])]
    if tag == "table":
        return [table(node), Spacer(1, 9)]
    if tag in {"ol", "ul"}:
        entries = []
        for child in node.findall("li"):
            if child.find("p") is not None:
                children = [item for sub in child for item in flow(sub)]
            else:
                children = [Paragraph(inline(child), styles["Copy"])]
            entries.append(ListItem(children))
        return [ListFlowable(entries, bulletType="1" if tag == "ol" else "bullet",
                             leftIndent=16, bulletFontName="Report", bulletFontSize=8)]
    if tag == "pre":
        code = "".join(node.itertext()).rstrip("\n").splitlines()
        rows = []
        for line in code:
            escaped = html.escape(line).replace("  ", "&#160;&#160;")
            rows.append(Paragraph(escaped or "&#160;", styles["CodeText"]))
        return rows + [Spacer(1, 8)]
    return [Paragraph(inline(node), styles["Copy"])] if inline(node).strip() else []


def read(file):
    return (ROOT / file).read_text(encoding="utf-8-sig")


def elements(file):
    converted = markdown.markdown(read(file), extensions=["extra"], output_format="xhtml")
    markup = "<root>" + converted.replace("&nbsp;", "&#160;").replace("&mdash;", "—") + "</root>"
    tree = ET.fromstring(markup)
    return [item for node in tree for item in flow(node)]


def build(name, parts):
    destination = ROOT / name
    doc = SimpleDocTemplate(str(destination), pagesize=A4, rightMargin=50, leftMargin=50,
                            topMargin=53, bottomMargin=49, title=destination.stem.replace("_", " "),
                            author="Dương Trọng Hòa 23120127 / Codex Student Proxy AI")
    story = []
    for source in parts:
        if story:
            story.append(Spacer(1, 15))
        story.extend(elements(source))

    def band(canvas, doc):
        width, height = A4
        canvas.setStrokeColor(LINE)
        canvas.line(50, height - 39, width - 50, height - 39)
        canvas.line(50, 39, width - 50, 39)
        canvas.setFont("Report", 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(50, height - 32, "HW06  /  API TESTING")
        canvas.drawRightString(width - 50, height - 32, "23120127")
        canvas.drawString(50, 26, "EShop  /  Dương Trọng Hòa")
        canvas.drawRightString(width - 50, 26, str(doc.page))

    doc.build(story, onFirstPage=band, onLaterPages=band)
    print(destination.relative_to(ROOT))


if __name__ == "__main__":
    audit = "ai-audit/AI_Audit_Report.md"
    critique = "ai-audit/AI_Critique.md"
    build("ai-audit/AI_Audit_Report.pdf", [audit])
    build("ai-audit/AI_Critique.pdf", [critique])
    build("reports/Main_Report.pdf", ["reports/Main_Report.md", audit])
