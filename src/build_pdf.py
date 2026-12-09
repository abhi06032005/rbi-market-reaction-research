"""Compile paper/manuscript.md and embedded high-DPI figures into paper/manuscript.pdf."""

from __future__ import annotations

import html
import re
from pathlib import Path

import matplotlib
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPER_DIR = REPO_ROOT / "paper"
MANUSCRIPT_MD = PAPER_DIR / "manuscript.md"
MANUSCRIPT_PDF = PAPER_DIR / "manuscript.pdf"

USABLE_WIDTH = A4[0] - 1.3 * inch


def _register_fonts() -> None:
    """Register Unicode-complete DejaVu Serif/Sans/Mono fonts shipped with matplotlib."""
    ttf_dir = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
    pdfmetrics.registerFont(TTFont("DJSerif", str(ttf_dir / "DejaVuSerif.ttf")))
    pdfmetrics.registerFont(TTFont("DJSerif-Bold", str(ttf_dir / "DejaVuSerif-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("DJSerif-Italic", str(ttf_dir / "DejaVuSerif-Italic.ttf")))
    pdfmetrics.registerFont(TTFont("DJSerif-BoldItalic", str(ttf_dir / "DejaVuSerif-BoldItalic.ttf")))
    registerFontFamily(
        "DJSerif",
        normal="DJSerif",
        bold="DJSerif-Bold",
        italic="DJSerif-Italic",
        boldItalic="DJSerif-BoldItalic",
    )

    pdfmetrics.registerFont(TTFont("DJSans", str(ttf_dir / "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("DJSans-Bold", str(ttf_dir / "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("DJSans-Oblique", str(ttf_dir / "DejaVuSans-Oblique.ttf")))
    pdfmetrics.registerFont(TTFont("DJSans-BoldOblique", str(ttf_dir / "DejaVuSans-BoldOblique.ttf")))
    registerFontFamily(
        "DJSans",
        normal="DJSans",
        bold="DJSans-Bold",
        italic="DJSans-Oblique",
        boldItalic="DJSans-BoldOblique",
    )

    pdfmetrics.registerFont(TTFont("DJMono", str(ttf_dir / "DejaVuSansMono.ttf")))


def _draw_header_footer(canvas, doc) -> None:
    canvas.saveState()
    page_num = canvas.getPageNumber()
    width, height = A4
    if page_num > 1:
        canvas.setFont("DJSans", 7.6)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(0.65 * inch, height - 0.45 * inch, "Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016–2026")
        canvas.drawRightString(width - 0.65 * inch, height - 0.45 * inch, "Research Audit Draft")
        canvas.setStrokeColor(colors.HexColor("#dddddd"))
        canvas.setLineWidth(0.5)
        canvas.line(0.65 * inch, height - 0.50 * inch, width - 0.65 * inch, height - 0.50 * inch)
    canvas.setFont("DJSans", 8.0)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawCentredString(width / 2.0, 0.42 * inch, f"Page {page_num}")
    canvas.restoreState()


def _clean_math(expr: str) -> str:
    """Convert LaTeX math tokens into Unicode + ReportLab sub/sup tags."""
    s = html.escape(expr.strip())
    exact_repls = [
        (r"\frac{\text{Surprise}_t}{25}", "Surprise<sub>t</sub> / 25"),
        (r"\text{Surprise}_t", "Surprise<sub>t</sub>"),
        (r"\text{Surprise}", "Surprise"),
        (r"r_t^{\text{actual}}", "r<sub>t</sub><sup>actual</sup>"),
        (r"r_t^{\text{expected}}", "r<sub>t</sub><sup>expected</sup>"),
        (r"R_{\text{Nifty50}, [0, +k]}", "R<sub>Nifty50,[0,+k]</sub>"),
        (r"R_{\text{Nifty50}, [0,+k]}", "R<sub>Nifty50,[0,+k]</sub>"),
        (r"R_{\text{Nifty50}, 0}", "R<sub>Nifty50,0</sub>"),
        (r"\text{AR}_{i, 0}", "AR<sub>i,0</sub>"),
        (r"p_{\text{Holm}, (j)}", "p<sub>Holm,(j)</sub>"),
        (r"p_{\text{Holm}}", "p<sub>Holm</sub>"),
        (r"p_{(1)}", "p<sub>(1)</sub>"),
        (r"p_{(7)}", "p<sub>(7)</sub>"),
        (r"p_{(r)}", "p<sub>(r)</sub>"),
        (r"\hat{\gamma}_1^{\text{rel}}", "γ̂<sub>1</sub><sup>rel</sup>"),
        (r"\hat{\gamma}_1^{\text{mm}}", "γ̂<sub>1</sub><sup>mm</sup>"),
        (r"\hat{\gamma}_1", "γ̂<sub>1</sub>"),
        (r"\hat{\alpha}_{i,t}", "α̂<sub>i,t</sub>"),
        (r"\hat{\beta}_{i,t}", "β̂<sub>i,t</sub>"),
        (r"\gamma_0", "γ<sub>0</sub>"),
        (r"\gamma_1", "γ<sub>1</sub>"),
        (r"\varepsilon_{i, t}", "ε<sub>i,t</sub>"),
        (r"\varepsilon_{i,t}", "ε<sub>i,t</sub>"),
        (r"\frac{P_{i, t_0-1}}{P_{i, t_0-2}}", "P<sub>i,t0−1</sub> / P<sub>i,t0−2</sub>"),
        (r"\frac{P_{i, t_0+k}}{P_{i, t_0-1}}", "P<sub>i,t0+k</sub> / P<sub>i,t0−1</sub>"),
        (r"\frac{P_{i, t_0+5}}{P_{i, t_0}}", "P<sub>i,t0+5</sub> / P<sub>i,t0</sub>"),
        (r"R_{i, [0,+k]}^{\text{rel}}", "R<sub>i,[0,+k]</sub><sup>rel</sup>"),
        (r"R_{i, [0, +k]}^{\text{rel}}", "R<sub>i,[0,+k]</sub><sup>rel</sup>"),
        (r"R_{i, 0}^{\text{rel}}", "R<sub>i,0</sub><sup>rel</sup>"),
        (r"R_{i, [+1,+5]}", "R<sub>i,[+1,+5]</sub>"),
        (r"R_{i, [+1, +5]}", "R<sub>i,[+1,+5]</sub>"),
        (r"R_{i, [0, +k]}", "R<sub>i,[0,+k]</sub>"),
        (r"R_{i, [0,+k]}", "R<sub>i,[0,+k]</sub>"),
        (r"R_{i, w}", "R<sub>i,w</sub>"),
        (r"R_{i, 0}", "R<sub>i,0</sub>"),
        (r"R_{i, -1}", "R<sub>i,−1</sub>"),
        (r"|R_{[0,+1]}|", "|R<sub>[0,+1]</sub>|"),
        (r"|R_{[0,+5]}|", "|R<sub>[0,+5]</sub>|"),
        (r"R_{[0,+5]}", "R<sub>[0,+5]</sub>"),
        (r"|R_0|", "|R<sub>0</sub>|"),
        (r"R_0", "R<sub>0</sub>"),
        (r"R^2", "R<sup>2</sup>"),
        (r"\text{ bps}", " bps"),
        (r"\text{ SE}", " SE"),
        (r"\text{for }", "for "),
        (r"\left(", "("),
        (r"\right)", ")"),
        (r"\{", "@@LBRACE@@"),
        (r"\}", "@@RBRACE@@"),
        (r"\max_{r \le j}", "max<sub>r≤j</sub>"),
        (r"\min", "min"),
        (r"\dots", "…"),
        (r"\le", "≤"),
        (r"\%", "%"),
        (r"\times", "×"),
        (r"\rightarrow", "→"),
        (r"\ge", "≥"),
        (r"\pm", "±"),
        (r"\in", "∈"),
        (r"\quad", "  "),
        (r"\qquad", "   "),
    ]
    for k, v in exact_repls:
        s = s.replace(k, v)
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace("@@LBRACE@@", "{").replace("@@RBRACE@@", "}")
    return s


def _split_md_row(line: str) -> list[str]:
    """Split a Markdown table row on unescaped pipes and unescape \\|."""
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith(r"\|"):
        inner = inner[:-1]
    return [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", inner)]


def _inline_markup(text: str, header: bool = False) -> str:
    """Convert markdown spans (**bold**, *italic*, `code`, $math$) to ReportLab XML cleanly."""
    # Step 1: stash $...$ math with safe alphanumeric placeholders so **bold** / *italic* spans
    # containing inline math (e.g. "*Figure 2 ($n=40$)*") stay intact across the whole span.
    math_blocks: list[str] = []

    def _stash_math(m: re.Match[str]) -> str:
        idx = len(math_blocks)
        math_blocks.append(_clean_math(m.group(1)))
        return f"@@MATH{idx}@@"

    stashed = re.sub(r"\$([^\$]+)\$", _stash_math, text)
    c = html.escape(stashed)
    code_color = "#ffffff" if header else "#1f4e78"
    c = re.sub(r"`([^`]+)`", rf'<font face="DJMono" size="7.8" color="{code_color}">\1</font>', c)
    c = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", c)
    c = re.sub(r"\*([^\*]+)\*", r"<i>\1</i>", c)

    c = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" color="#1f4e78">\1</a>', c)
    for idx, rendered in enumerate(math_blocks):
        c = c.replace(f"@@MATH{idx}@@", rendered)
    return c


def build_pdf() -> Path:
    """Parse paper/manuscript.md into paper/manuscript.pdf."""
    _register_fonts()
    raw = MANUSCRIPT_MD.read_text(encoding="utf-8")
    lines = raw.splitlines()

    styles = getSampleStyleSheet()
    st_title = ParagraphStyle(
        "PreprintTitle",
        parent=styles["Heading1"],
        fontName="DJSans-Bold",
        fontSize=14.5,
        leading=18.5,
        textColor=colors.HexColor("#102a43"),
        spaceAfter=6,
    )
    st_meta = ParagraphStyle(
        "PreprintMeta",
        parent=styles["Normal"],
        fontName="DJSans",
        fontSize=8.5,
        leading=12.0,
        textColor=colors.HexColor("#486581"),
        spaceAfter=4,
    )
    st_h2 = ParagraphStyle(
        "PreprintH2",
        parent=styles["Heading2"],
        fontName="DJSans-Bold",
        fontSize=11.3,
        leading=14.5,
        textColor=colors.HexColor("#1f4e78"),
        spaceBefore=11,
        spaceAfter=5,
        keepWithNext=True,
    )
    st_h3 = ParagraphStyle(
        "PreprintH3",
        parent=styles["Heading3"],
        fontName="DJSans-Bold",
        fontSize=9.8,
        leading=13.0,
        textColor=colors.HexColor("#243b53"),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True,
    )
    st_body = ParagraphStyle(
        "PreprintBody",
        parent=styles["Normal"],
        fontName="DJSerif",
        fontSize=9.4,
        leading=13.6,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor("#1f2933"),
        spaceAfter=5.5,
    )
    st_bullet = ParagraphStyle(
        "PreprintBullet",
        parent=st_body,
        leftIndent=16,
        firstLineIndent=-10,
        spaceAfter=4,
    )
    st_ref = ParagraphStyle(
        "PreprintRef",
        parent=st_bullet,
        alignment=TA_LEFT,
    )
    st_eq = ParagraphStyle(
        "PreprintEq",
        parent=styles["Normal"],
        fontName="DJSerif",
        fontSize=9.8,
        leading=13.5,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#102a43"),
        spaceBefore=4,
        spaceAfter=6,
    )
    st_cap = ParagraphStyle(
        "PreprintCaption",
        parent=styles["Normal"],
        fontName="DJSans",
        fontSize=8.0,
        leading=10.8,
        textColor=colors.HexColor("#334e68"),
        spaceBefore=3,
        spaceAfter=9,
    )
    st_tbl_hdr = ParagraphStyle(
        "TblHdr",
        fontName="DJSans-Bold",
        fontSize=6.3,
        leading=8.0,
        textColor=colors.white,
        alignment=TA_CENTER,
    )
    st_tbl_cell_l = ParagraphStyle(
        "TblCellL",
        fontName="DJSans",
        fontSize=6.3,
        leading=8.0,
        textColor=colors.HexColor("#1f2933"),
        alignment=TA_LEFT,
    )
    st_tbl_cell_r = ParagraphStyle(
        "TblCellR",
        fontName="DJSans",
        fontSize=6.3,
        leading=8.0,
        textColor=colors.HexColor("#1f2933"),
        alignment=TA_RIGHT,
    )

    story: list = []
    in_references = False
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue

        if ln.strip() == "---":
            in_references = False
            story.append(Spacer(1, 3))
            story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#cbd2d9")))
            story.append(Spacer(1, 5))
            i += 1
            continue

        if ln.startswith("# "):
            in_references = False
            story.append(Paragraph(_inline_markup(ln[2:].strip()), st_title))
            i += 1
            continue

        if ln.startswith("## "):
            heading_txt = ln[3:].strip()
            in_references = heading_txt.lower() == "references"
            if heading_txt.startswith("Appendix B:"):
                story.append(PageBreak())
            story.append(Paragraph(_inline_markup(heading_txt), st_h2))
            i += 1
            continue

        if ln.startswith("### "):
            story.append(Paragraph(_inline_markup(ln[4:].strip()), st_h3))
            i += 1
            continue

        if ln.strip().startswith("$$") and ln.strip().endswith("$$"):
            eq_txt = ln.strip()[2:-2]
            story.append(Paragraph(_clean_math(eq_txt), st_eq))
            i += 1
            continue

        img_m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)", ln.strip())
        if img_m:
            rel_img = img_m.group(2)
            img_path = (PAPER_DIR / rel_img).resolve()
            cap_text = ""
            if i + 1 < len(lines) and lines[i + 1].strip().startswith("*"):
                cap_text = lines[i + 1].strip()
                i += 1
            if img_path.exists():
                with PILImage.open(img_path) as pim:
                    pw, ph = pim.size
                target_w = USABLE_WIDTH * 0.96
                target_h = target_w * (ph / pw)
                max_h = 4.2 * inch
                if target_h > max_h:
                    target_h = max_h
                    target_w = target_h * (pw / ph)
                elems = [Spacer(1, 4), Image(str(img_path), width=target_w, height=target_h)]
                if cap_text:
                    elems.append(Paragraph(_inline_markup(cap_text), st_cap))
                story.append(KeepTogether(elems))
            i += 1
            continue

        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-:|]+\|", lines[i + 1].strip()):
            hdr_cells = _split_md_row(ln)
            align_cells = _split_md_row(lines[i + 1])
            is_right = [a.endswith(":") and not a.startswith(":") for a in align_cells]
            t_rows = [[Paragraph(_inline_markup(c, header=True), st_tbl_hdr) for c in hdr_cells]]
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                row_cells = _split_md_row(lines[j])
                t_rows.append(
                    [
                        Paragraph(
                            _inline_markup(c),
                            st_tbl_cell_r if (idx < len(is_right) and is_right[idx]) else st_tbl_cell_l,
                        )
                        for idx, c in enumerate(row_cells)
                    ]
                )
                j += 1

            ncols = len(hdr_cells)
            raw_strs = [hdr_cells] + [
                _split_md_row(lines[r]) for r in range(i + 2, j)
            ]
            # Measure actual widest single word / unbreakable token per column + balanced target widths
            min_token_w = []
            pref_w = []
            for c_idx in range(ncols):
                tokens_c = []
                cell_lens = []
                for r in raw_strs:
                    if c_idx < len(r):
                        plain = re.sub(r"[*`\\]", "", re.sub(r"\$([^$]+)\$", r"\1", r[c_idx]))
                        plain = plain.replace("rightarrow", "→").replace("text", "")
                        cell_lens.append(len(plain))
                        tokens_c.extend(plain.split())
                max_tok_pt = max((pdfmetrics.stringWidth(tok, "DJSans-Bold", 6.5) for tok in tokens_c), default=24.0)
                min_token_w.append(max(28.0, max_tok_pt + 6.5))
                pref_w.append(max(min_token_w[-1], min(115.0, (max(cell_lens) if cell_lens else 8) * 4.1 + 8.0)))

            # Allocate residual width proportionally while strictly guaranteeing min_token_w[c] >= widest word
            avail = USABLE_WIDTH - sum(min_token_w)
            if avail > 0:
                extra_weights = [max(1.0, pw - mw) for pw, mw in zip(pref_w, min_token_w)]
                sum_ew = sum(extra_weights)
                col_widths = [mw + avail * (ew / sum_ew) for mw, ew in zip(min_token_w, extra_weights)]
            else:
                tot_mw = sum(min_token_w)
                col_widths = [USABLE_WIDTH * (mw / tot_mw) for mw in min_token_w]

            tbl = Table(t_rows, colWidths=col_widths, repeatRows=1)
            tbl.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e78")),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f7fa")]),
                        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cbd2d9")),
                        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                        ("LEFTPADDING", (0, 0), (-1, -1), 2.2),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 2.2),
                    ]
                )
            )
            elems = [Spacer(1, 3), tbl]
            if j < len(lines) and not lines[j].strip() and j + 1 < len(lines) and lines[j + 1].strip().startswith("*Table"):
                elems.append(Paragraph(_inline_markup(lines[j + 1].strip()), st_cap))
                j += 2
            else:
                elems.append(Spacer(1, 5))
            story.append(KeepTogether(elems))
            i = j
            continue

        if ln.startswith("**Author:**") or ln.startswith("**Date:**") or ln.startswith(("**Data cutoff:**", "**Status:**")) or ln.startswith("**Repository") or ln.startswith("**Code & Data:**") or ln.startswith("**Keywords:**"):
            story.append(Paragraph(_inline_markup(ln), st_meta))
            i += 1
            continue

        if re.match(r"^\*(?:Table|Figure)\s+[A-Z]?\d+", ln.strip()):
            story.append(Paragraph(_inline_markup(ln.strip()), st_cap))
            i += 1
            continue

        if re.match(r"^(\-|\u2014|\d+\.)\s+", ln.strip()):
            cleaned = re.sub(r"^\-\s+", "• ", ln.strip())
            entry = Paragraph(_inline_markup(cleaned), st_ref if in_references else st_bullet)
            story.append(KeepTogether([entry]) if in_references else entry)
            i += 1
            continue

        para_lines = [ln.strip()]
        k = i + 1
        while (
            k < len(lines)
            and lines[k].strip()
            and not lines[k].startswith("#")
            and not lines[k].startswith("|")
            and not lines[k].startswith("!")
            and not lines[k].startswith("$$")
            and not re.match(r"^(\-|\d+\.)\s+", lines[k].strip())
            and lines[k].strip() != "---"
        ):
            para_lines.append(lines[k].strip())
            k += 1
        story.append(Paragraph(_inline_markup(" ".join(para_lines)), st_body))
        i = k

    doc = SimpleDocTemplate(
        str(MANUSCRIPT_PDF),
        pagesize=A4,
        leftMargin=0.65 * inch,
        rightMargin=0.65 * inch,
        topMargin=0.68 * inch,
        bottomMargin=0.65 * inch,
        title="Unexpected RBI Repo Rate Decisions and Indian Equity Returns: Evidence from 2016-2026",
        author="Abhijeet Nayak",
    )
    doc.build(story, onFirstPage=_draw_header_footer, onLaterPages=_draw_header_footer)
    return MANUSCRIPT_PDF


def main() -> None:
    out = build_pdf()
    print(f"Generated: {out.relative_to(REPO_ROOT)} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
