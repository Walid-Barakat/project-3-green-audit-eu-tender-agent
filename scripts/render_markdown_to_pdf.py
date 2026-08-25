#!/usr/bin/env python3
"""Render the two Project 3 Green Audit Markdown reports as polished PDFs."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    LongTable,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


BLUE_DARK = colors.HexColor("#0B2E59")
BLUE = colors.HexColor("#0B63B6")
BLUE_MID = colors.HexColor("#2D7EC7")
BLUE_LIGHT = colors.HexColor("#EAF4FF")
BLUE_PALE = colors.HexColor("#F5F9FE")
INK = colors.HexColor("#172033")
MUTED = colors.HexColor("#58677C")
LINE = colors.HexColor("#C7D9EA")
WHITE = colors.white
GREEN = colors.HexColor("#1C7C54")
AMBER = colors.HexColor("#B66A00")


def register_fonts() -> tuple[str, str, str]:
    candidates = [
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "DejaVuSans"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", "DejaVuSansMono"),
    ]
    if all(Path(path).exists() for path, _ in candidates):
        for path, name in candidates:
            pdfmetrics.registerFont(TTFont(name, path))
        return "DejaVuSans", "DejaVuSans-Bold", "DejaVuSansMono"
    return "Helvetica", "Helvetica-Bold", "Courier"


BODY_FONT, BOLD_FONT, MONO_FONT = register_fonts()


def inline_markup(text: str) -> str:
    escaped = html.escape(text.strip())
    escaped = re.sub(
        r"\[([^\]]+)\]\((https?://[^\)]+)\)",
        r'<link href="\2" color="#0B63B6"><u>\1</u></link>',
        escaped,
    )
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(r"`([^`]+)`", rf'<font name="{MONO_FONT}" color="#0B2E59">\1</font>', escaped)
    return escaped


def styles():
    base = getSampleStyleSheet()
    return {
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName=BODY_FONT,
            fontSize=8.8,
            leading=12.4,
            textColor=INK,
            spaceAfter=5,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName=BODY_FONT,
            fontSize=7.4,
            leading=9.8,
            textColor=MUTED,
        ),
        "table_header": ParagraphStyle(
            "TableHeader",
            parent=base["BodyText"],
            fontName=BOLD_FONT,
            fontSize=7.2,
            leading=9.3,
            textColor=WHITE,
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontName=BOLD_FONT,
            fontSize=21,
            leading=25,
            textColor=BLUE_DARK,
            spaceBefore=4,
            spaceAfter=9,
            keepWithNext=True,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName=BOLD_FONT,
            fontSize=14,
            leading=17,
            textColor=BLUE,
            spaceBefore=10,
            spaceAfter=6,
            keepWithNext=True,
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base["Heading3"],
            fontName=BOLD_FONT,
            fontSize=10.5,
            leading=13,
            textColor=BLUE_DARK,
            spaceBefore=7,
            spaceAfter=4,
            keepWithNext=True,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["BodyText"],
            fontName=BODY_FONT,
            fontSize=8.5,
            leading=11.8,
            leftIndent=12,
            firstLineIndent=-7,
            textColor=INK,
            spaceAfter=2.5,
        ),
        "quote": ParagraphStyle(
            "Quote",
            parent=base["BodyText"],
            fontName=BOLD_FONT,
            fontSize=9.2,
            leading=13,
            textColor=BLUE_DARK,
            leftIndent=5,
            rightIndent=5,
        ),
        "code": ParagraphStyle(
            "Code",
            parent=base["Code"],
            fontName=MONO_FONT,
            fontSize=6.7,
            leading=8.7,
            textColor=INK,
            backColor=BLUE_PALE,
            borderColor=LINE,
            borderWidth=0.5,
            borderPadding=7,
            spaceBefore=4,
            spaceAfter=7,
        ),
        "cover_title": ParagraphStyle(
            "CoverTitle",
            fontName=BOLD_FONT,
            fontSize=28,
            leading=34,
            textColor=WHITE,
            alignment=TA_LEFT,
        ),
        "cover_subtitle": ParagraphStyle(
            "CoverSubtitle",
            fontName=BODY_FONT,
            fontSize=12,
            leading=17,
            textColor=colors.HexColor("#DCEEFF"),
        ),
        "cover_label": ParagraphStyle(
            "CoverLabel",
            fontName=BOLD_FONT,
            fontSize=8,
            leading=10,
            textColor=BLUE,
        ),
        "cover_value": ParagraphStyle(
            "CoverValue",
            fontName=BODY_FONT,
            fontSize=10,
            leading=13,
            textColor=INK,
        ),
    }


STYLES = styles()


def header_footer(canvas, doc):
    canvas.saveState()
    width, height = landscape(A4)
    if doc.page == 1:
        canvas.restoreState()
        return
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, height - 14 * mm, width - 18 * mm, height - 14 * mm)
    canvas.setFont(BOLD_FONT, 7.5)
    canvas.setFillColor(BLUE_DARK)
    canvas.drawString(18 * mm, height - 10.5 * mm, "i@work | Project 3 Green Audit")
    canvas.setFont(BODY_FONT, 7)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(width - 18 * mm, height - 10.5 * mm, doc.title)
    canvas.setStrokeColor(LINE)
    canvas.line(18 * mm, 12 * mm, width - 18 * mm, 12 * mm)
    canvas.setFont(BODY_FONT, 7)
    canvas.drawString(18 * mm, 8 * mm, "Engineering assessment | Estimates are labelled")
    canvas.drawRightString(width - 18 * mm, 8 * mm, f"Page {doc.page}")
    canvas.restoreState()


def cover(title: str, subtitle: str):
    width, _ = landscape(A4)
    band = Table(
        [[Paragraph(title, STYLES["cover_title"])], [Paragraph(subtitle, STYLES["cover_subtitle"])]],
        colWidths=[width - 36 * mm],
        rowHeights=[49 * mm, 28 * mm],
    )
    band.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), BLUE_DARK),
                ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
                ("LEFTPADDING", (0, 0), (-1, -1), 14 * mm),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14 * mm),
                ("TOPPADDING", (0, 0), (-1, -1), 8 * mm),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8 * mm),
            ]
        )
    )
    meta = [
        [Paragraph("PROJECT", STYLES["cover_label"]), Paragraph("EU Tender Autonomous Agent", STYLES["cover_value"])],
        [Paragraph("ORGANISATION", STYLES["cover_label"]), Paragraph("i@work", STYLES["cover_value"])],
        [Paragraph("PREPARED BY", STYLES["cover_label"]), Paragraph("Dr.-Ing. Walid Barakat", STYLES["cover_value"])],
        [Paragraph("DATE", STYLES["cover_label"]), Paragraph("25 August 2026", STYLES["cover_value"])],
        [Paragraph("EVIDENCE STATUS", STYLES["cover_label"]), Paragraph("Confirmed architecture plus explicitly labelled estimates and gaps", STYLES["cover_value"])],
    ]
    meta_table = Table(meta, colWidths=[38 * mm, 154 * mm], hAlign="LEFT")
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), BLUE_PALE),
                ("BOX", (0, 0), (-1, -1), 0.7, LINE),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    note = Table(
        [[Paragraph("This report supports directional engineering decisions. It is not certified carbon accounting and does not claim a precise gCO2eq value without provider energy, region, and hardware-lifecycle data.", STYLES["quote"])]],
        colWidths=[210 * mm],
    )
    note.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), BLUE_LIGHT),
                ("BOX", (0, 0), (-1, -1), 1, BLUE_MID),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    return [band, Spacer(1, 15 * mm), meta_table, Spacer(1, 13 * mm), note, PageBreak()]


def markdown_table(lines: list[str], available_width: float):
    rows = []
    for idx, line in enumerate(lines):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if idx == 1 and all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells):
            continue
        cell_style = STYLES["table_header"] if idx == 0 else STYLES["small"]
        rows.append([Paragraph(inline_markup(cell), cell_style) for cell in cells])
    columns = max(len(row) for row in rows)
    for row in rows:
        row.extend([Paragraph("", STYLES["small"])] * (columns - len(row)))
    weights = []
    for col in range(columns):
        longest = max(len(linestr.strip().strip("|").split("|")[col].strip()) if col < len(linestr.strip().strip("|").split("|")) else 0 for linestr in lines)
        weights.append(max(8, min(34, longest)))
    total = sum(weights)
    widths = [available_width * weight / total for weight in weights]
    table = LongTable(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), BLUE_DARK),
                ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
                ("FONTNAME", (0, 0), (-1, 0), BOLD_FONT),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, BLUE_PALE]),
                ("GRID", (0, 0), (-1, -1), 0.35, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return table


def mermaid_sequence(code: str, available_width: float):
    labels = []
    for label in re.findall(r"\b[A-Za-z0-9_]+\[([^\]]+)\]", code):
        if label not in labels:
            labels.append(label)
    if not labels:
        return Preformatted("[mermaid]\n" + code, STYLES["code"])
    blocks = []
    groups = [labels[index:index + 4] for index in range(0, len(labels), 4)]
    for group_index, group in enumerate(groups):
        row = []
        widths = []
        box_count = len(group)
        arrow_width = 10 * mm
        box_width = (available_width - arrow_width * max(0, box_count - 1)) / box_count
        for index, label in enumerate(group):
            row.append(Paragraph(f"<b>{index + 1 + group_index * 4}</b><br/>{inline_markup(label)}", STYLES["quote"]))
            widths.append(box_width)
            if index < box_count - 1:
                row.append(Paragraph("-&gt;", ParagraphStyle("Arrow", parent=STYLES["body"], alignment=TA_CENTER, textColor=BLUE)))
                widths.append(arrow_width)
        table = Table([row], colWidths=widths, hAlign="LEFT")
        commands = [
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]
        for column in range(0, len(row), 2):
            commands.extend(
                [
                    ("BACKGROUND", (column, 0), (column, 0), BLUE_LIGHT),
                    ("BOX", (column, 0), (column, 0), 0.8, BLUE_MID),
                ]
            )
        table.setStyle(TableStyle(commands))
        blocks.append(table)
        if group_index < len(groups) - 1:
            blocks.append(Paragraph("continues below", ParagraphStyle("Continue", parent=STYLES["small"], alignment=TA_CENTER, textColor=BLUE)))
            blocks.append(Spacer(1, 3))
    return KeepTogether(blocks)


def parse_markdown(text: str, available_width: float):
    story = []
    lines = text.splitlines()
    i = 0
    in_code = False
    code_language = ""
    code_lines: list[str] = []
    title_skipped = False
    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()
        if stripped.startswith("```"):
            if not in_code:
                in_code = True
                code_language = stripped[3:].strip()
                code_lines = []
            else:
                code_text = "\n".join(code_lines)
                if code_language.lower() == "mermaid":
                    story.append(mermaid_sequence(code_text, available_width))
                else:
                    prefix = f"[{code_language}]\n" if code_language else ""
                    story.append(Preformatted(prefix + code_text, STYLES["code"]))
                in_code = False
                code_language = ""
            i += 1
            continue
        if in_code:
            code_lines.append(raw)
            i += 1
            continue
        if not stripped:
            story.append(Spacer(1, 2.5))
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            table_lines = [raw]
            i += 1
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            story.append(Spacer(1, 3))
            story.append(markdown_table(table_lines, available_width))
            story.append(Spacer(1, 6))
            continue
        if stripped.startswith("# "):
            if not title_skipped:
                title_skipped = True
            else:
                story.append(Paragraph(inline_markup(stripped[2:]), STYLES["h1"]))
            i += 1
            continue
        if stripped.startswith("## "):
            story.append(HRFlowable(width="100%", thickness=0.55, color=LINE, spaceBefore=8, spaceAfter=4))
            story.append(Paragraph(inline_markup(stripped[3:]), STYLES["h2"]))
            i += 1
            continue
        if stripped.startswith("### "):
            story.append(Paragraph(inline_markup(stripped[4:]), STYLES["h3"]))
            i += 1
            continue
        if stripped.startswith("> "):
            quote = Table([[Paragraph(inline_markup(stripped[2:]), STYLES["quote"])]], colWidths=[available_width - 8])
            quote.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, -1), BLUE_LIGHT),
                        ("LINEBEFORE", (0, 0), (0, -1), 3, BLUE),
                        ("LEFTPADDING", (0, 0), (-1, -1), 10),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                        ("TOPPADDING", (0, 0), (-1, -1), 8),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                    ]
                )
            )
            story.append(quote)
            story.append(Spacer(1, 4))
            i += 1
            continue
        bullet = re.match(r"^[-*]\s+(.+)$", stripped)
        numbered = re.match(r"^(\d+)\.\s+(.+)$", stripped)
        if bullet:
            story.append(Paragraph(f"<font color='#0B63B6'>•</font> {inline_markup(bullet.group(1))}", STYLES["bullet"]))
            i += 1
            continue
        if numbered:
            story.append(Paragraph(f"<font color='#0B63B6'><b>{numbered.group(1)}.</b></font> {inline_markup(numbered.group(2))}", STYLES["bullet"]))
            i += 1
            continue
        paragraph_lines = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt.startswith(("#", ">", "```", "|", "- ", "* ")) or re.match(r"^\d+\.\s+", nxt):
                break
            paragraph_lines.append(nxt)
            i += 1
        story.append(Paragraph(inline_markup(" ".join(paragraph_lines)), STYLES["body"]))
    if in_code:
        story.append(Preformatted("\n".join(code_lines), STYLES["code"]))
    return story


def render(source: Path, destination: Path, title: str, subtitle: str):
    page_size = landscape(A4)
    doc = SimpleDocTemplate(
        str(destination),
        pagesize=page_size,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=19 * mm,
        bottomMargin=17 * mm,
        title=title,
        author="Dr.-Ing. Walid Barakat",
        subject="Project 3 Green Software and Sustainable AI Lab",
        creator="i@work Green Audit Package",
    )
    story = cover(title, subtitle)
    story.extend(parse_markdown(source.read_text(encoding="utf-8"), doc.width))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--subtitle", default="Project 3 Green Software and Sustainable AI Lab")
    args = parser.parse_args()
    args.destination.parent.mkdir(parents=True, exist_ok=True)
    render(args.source, args.destination, args.title, args.subtitle)


if __name__ == "__main__":
    main()
