"""Export DRAFT_REPORT.md into formatted DOCX and PDF matching DRAFT_REPORT_ORIGINAL.docx."""

from __future__ import annotations

import argparse
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

from src.utils.config import REPO_ROOT

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
XML_NS = "http://www.w3.org/XML/1998/namespace"

NAMESPACES = {
    "w": W_NS,
    "r": R_NS,
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "o": "urn:schemas-microsoft-com:office:office",
    "v": "urn:schemas-microsoft-com:vml",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "w10": "urn:schemas-microsoft-com:office:word",
    "w14": "http://schemas.microsoft.com/office/word/2010/wordml",
    "w15": "http://schemas.microsoft.com/office/word/2012/wordml",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
    "wpg": "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup",
    "wne": "http://schemas.microsoft.com/office/word/2006/wordml",
    "sl": "http://schemas.openxmlformats.org/schemaLibrary/2006/main",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
    "dgm": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
    "lc": "http://schemas.openxmlformats.org/drawingml/2006/lockedCanvas",
}
for _prefix, _uri in NAMESPACES.items():
    ET.register_namespace(_prefix, _uri)

A4_WIDTH_TWIPS = "11906"
A4_HEIGHT_TWIPS = "16838"
MARGIN_4CM_TWIPS = "2268"
MARGIN_3CM_TWIPS = "1701"
PRINTABLE_WIDTH_TWIPS = 11906 - 2268 - 1701

LATEX_SYMBOLS: dict[str, str] = {
    r"\gamma": "γ",
    r"\Phi": "Φ",
    r"\phi": "φ",
    r"\epsilon": "ε",
    r"\varepsilon": "ε",
    r"\lambda": "λ",
    r"\theta": "θ",
    r"\pi": "π",
    r"\delta": "δ",
    r"\psi": "ψ",
    r"\sigma": "σ",
    r"\alpha": "α",
    r"\sum": "∑",
    r"\prod": "∏",
    r"\argmax": "arg max",
    r"\max": "max",
    r"\min": "min",
    r"\mid": "|",
    r"\sim": "~",
    r"\in": "∈",
    r"\notin": "∉",
    r"\rightarrow": "→",
    r"\to": "→",
    r"\le": "≤",
    r"\ge": "≥",
    r"\neq": "≠",
    r"\approx": "≈",
    r"\times": "×",
    r"\cdot": "·",
    r"\infty": "∞",
    r"\dots": "…",
    r"\ell": "l",
    r"\clip": "clip",
    r"\exp": "exp",
    r"\log": "log",
    r"\left": "",
    r"\right": "",
    r"\qquad": "   ",
    r"\quad": "  ",
    r"\;": " ",
    r"\,": " ",
    r"\!": "",
}


def _w(tag: str) -> str:
    return f"{{{W_NS}}}{tag}"


def _r(tag: str) -> str:
    return f"{{{R_NS}}}{tag}"


def _extract_braced(text: str, pos: int) -> tuple[str, int]:
    if pos >= len(text) or text[pos] != "{":
        return "", pos
    depth = 0
    start = pos + 1
    idx = pos
    while idx < len(text):
        if text[idx] == "{":
            depth += 1
        elif text[idx] == "}":
            depth -= 1
            if depth == 0:
                return text[start:idx], idx + 1
        idx += 1
    return text[start:], len(text)


def _replace_fracs(expr: str) -> str:
    while r"\frac" in expr:
        pos = expr.find(r"\frac")
        after_cmd = pos + len(r"\frac")
        while after_cmd < len(expr) and expr[after_cmd] == " ":
            after_cmd += 1
        num, pos_after_num = _extract_braced(expr, after_cmd)
        while pos_after_num < len(expr) and expr[pos_after_num] == " ":
            pos_after_num += 1
        den, pos_after_den = _extract_braced(expr, pos_after_num)
        if not num and not den:
            break
        num_clean = f"({num})" if any(op in num for op in ("+", "-", " ")) else num
        den_clean = f"({den})" if any(op in den for op in ("+", "-", " ")) else den
        expr = expr[:pos] + f"{num_clean} / {den_clean}" + expr[pos_after_den:]
    return expr


def _preprocess_latex(expr: str) -> str:
    expr = expr.replace(r"\arg\max", "arg max")
    expr = expr.replace(r"\theta^-", "θ⁻")
    expr = expr.replace(r"\{", "\u2774").replace(r"\}", "\u2775")
    expr = _replace_fracs(expr)
    expr = re.sub(r"\\mathbb\{([A-Za-z]+)\}", r"\1", expr)
    expr = re.sub(r"\\mathcal\{([A-Za-z]+)\}", r"\1", expr)
    expr = re.sub(r"\\hat\{([A-Za-z])\}", lambda m: m.group(1) + "\u0302", expr)
    expr = re.sub(r"\\widetilde\{([A-Za-z])\}", lambda m: m.group(1) + "\u0303", expr)
    expr = re.sub(r"\\(?:text|mathrm|operatorname)\{([^{}]*)\}", r"\1", expr)
    for cmd in sorted(LATEX_SYMBOLS, key=len, reverse=True):
        expr = expr.replace(cmd, LATEX_SYMBOLS[cmd])
    expr = expr.replace(" - ", " − ")
    return expr


def _append_run(
    p: ET.Element,
    text: str,
    *,
    bold: bool = False,
    italic: bool = False,
    size_half_pt: int = 20,
    vert_align: str | None = None,
    font_name: str = "Arial",
) -> None:
    if not text:
        return
    run = ET.SubElement(p, _w("r"))
    rpr = ET.SubElement(run, _w("rPr"))
    rfonts = ET.SubElement(rpr, _w("rFonts"))
    rfonts.set(_w("ascii"), font_name)
    rfonts.set(_w("hAnsi"), font_name)
    rfonts.set(_w("cs"), font_name)
    if bold:
        ET.SubElement(rpr, _w("b"))
        ET.SubElement(rpr, _w("bCs"))
    if italic:
        ET.SubElement(rpr, _w("i"))
        ET.SubElement(rpr, _w("iCs"))
    sz = ET.SubElement(rpr, _w("sz"))
    sz.set(_w("val"), str(size_half_pt))
    szcs = ET.SubElement(rpr, _w("szCs"))
    szcs.set(_w("val"), str(size_half_pt))
    if vert_align is not None:
        va = ET.SubElement(rpr, _w("vertAlign"))
        va.set(_w("val"), vert_align)
    t_el = ET.SubElement(run, _w("t"))
    t_el.set(f"{{{XML_NS}}}space", "preserve")
    t_el.text = text


def _append_math_runs(
    p: ET.Element,
    expr: str,
    *,
    bold: bool = False,
    size_half_pt: int = 20,
    base_align: str | None = None,
) -> None:
    clean = _preprocess_latex(expr)
    idx = 0
    buf: list[str] = []

    def _flush() -> None:
        if not buf:
            return
        chunk = "".join(buf)
        buf.clear()
        # Italicize single ASCII variable letters without breaking upright operators/digits.
        for token in re.split(r"([A-Za-z]+)", chunk):
            if not token:
                continue
            is_var = token.isalpha() and token not in {
                "max",
                "min",
                "arg",
                "clip",
                "exp",
                "log",
                "crashed",
                "terminal",
                "term",
                "trunc",
                "env",
                "train",
                "shaping",
                "algo",
                "fwd",
                "buf",
                "step",
                "init",
                "final",
                "old",
                "raw",
                "thresh",
                "DQN",
                "PPO",
                "CLIP",
                "Huber",
                "E",
            }
            _append_run(
                p,
                token,
                bold=bold or (token == "E"),
                italic=is_var,
                size_half_pt=size_half_pt,
                vert_align=base_align,
            )

    while idx < len(clean):
        ch = clean[idx]
        if ch in ("^", "_") and base_align is None:
            _flush()
            align = "superscript" if ch == "^" else "subscript"
            idx += 1
            if idx < len(clean) and clean[idx] == "{":
                sub, idx = _extract_braced(clean, idx)
                _append_math_runs(
                    p, sub, bold=bold, size_half_pt=size_half_pt, base_align=align
                )
            elif idx < len(clean):
                _append_math_runs(
                    p, clean[idx], bold=bold, size_half_pt=size_half_pt, base_align=align
                )
                idx += 1
        elif ch in ("{", "}"):
            idx += 1
        elif ch == "\u2774":
            buf.append("{")
            idx += 1
        elif ch == "\u2775":
            buf.append("}")
            idx += 1
        else:
            buf.append(ch)
            idx += 1
    _flush()


INLINE_TOKEN_RE = re.compile(r"(\$[^$]+\$|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")


def _append_formatted_runs(
    p: ET.Element,
    text: str,
    *,
    bold: bool = False,
    italic: bool = False,
    size_half_pt: int = 20,
) -> None:
    pos = 0
    for match in INLINE_TOKEN_RE.finditer(text):
        if match.start() > pos:
            _append_run(
                p,
                text[pos : match.start()],
                bold=bold,
                italic=italic,
                size_half_pt=size_half_pt,
            )
        tok = match.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            _append_formatted_runs(
                p, tok[2:-2], bold=True, italic=italic, size_half_pt=size_half_pt
            )
        elif tok.startswith("*") and tok.endswith("*"):
            _append_formatted_runs(
                p, tok[1:-1], bold=bold, italic=True, size_half_pt=size_half_pt
            )
        elif tok.startswith("`") and tok.endswith("`"):
            _append_run(p, tok[1:-1], bold=bold, italic=italic, size_half_pt=size_half_pt)
        elif tok.startswith("$") and tok.endswith("$"):
            _append_math_runs(p, tok[1:-1], bold=bold, size_half_pt=size_half_pt)
        pos = match.end()
    if pos < len(text):
        _append_run(p, text[pos:], bold=bold, italic=italic, size_half_pt=size_half_pt)


def _make_paragraph(
    *,
    style: str = "Normal",
    align: str | None = "both",
    line_spacing: int = 480,
    before: int = 0,
    after: int = 0,
    left_ind: int | None = None,
    first_line: int | None = None,
    hanging: int | None = None,
    keep_next: bool = False,
    page_break_before: bool = False,
) -> ET.Element:
    p = ET.Element(_w("p"))
    ppr = ET.SubElement(p, _w("pPr"))
    if style != "Normal":
        ps = ET.SubElement(ppr, _w("pStyle"))
        ps.set(_w("val"), style)
    if keep_next:
        ET.SubElement(ppr, _w("keepNext"))
    if page_break_before:
        ET.SubElement(ppr, _w("pageBreakBefore"))
    sp = ET.SubElement(ppr, _w("spacing"))
    sp.set(_w("before"), str(before))
    sp.set(_w("after"), str(after))
    sp.set(_w("line"), str(line_spacing))
    sp.set(_w("lineRule"), "auto")
    if left_ind is not None or first_line is not None or hanging is not None:
        ind = ET.SubElement(ppr, _w("ind"))
        if left_ind is not None:
            ind.set(_w("left"), str(left_ind))
        if first_line is not None:
            ind.set(_w("firstLine"), str(first_line))
        if hanging is not None:
            ind.set(_w("hanging"), str(hanging))
    if align is not None:
        jc = ET.SubElement(ppr, _w("jc"))
        jc.set(_w("val"), align)
    return p


def _append_tab(p: ET.Element, *, bold: bool = False, size_half_pt: int = 20) -> None:
    run = ET.SubElement(p, _w("r"))
    rpr = ET.SubElement(run, _w("rPr"))
    rfonts = ET.SubElement(rpr, _w("rFonts"))
    rfonts.set(_w("ascii"), "Arial")
    rfonts.set(_w("hAnsi"), "Arial")
    rfonts.set(_w("cs"), "Arial")
    if bold:
        ET.SubElement(rpr, _w("b"))
    sz = ET.SubElement(rpr, _w("sz"))
    sz.set(_w("val"), str(size_half_pt))
    ET.SubElement(run, _w("tab"))


def _build_table(rows: list[list[str]]) -> ET.Element:
    tbl = ET.Element(_w("tbl"))
    n_cols = len(rows[0])
    # Give wide text/description columns extra room.
    if n_cols == 3:
        weights = [1.4, 3.0, 2.2]
    elif n_cols == 6:
        weights = [1.6, 1.3, 1.4, 1.5, 1.3, 2.1]
    else:
        weights = [1.0] * n_cols
    total_w = sum(weights)
    col_widths = [int(PRINTABLE_WIDTH_TWIPS * (w / total_w)) for w in weights]
    col_widths[-1] += PRINTABLE_WIDTH_TWIPS - sum(col_widths)

    tbl_pr = ET.SubElement(tbl, _w("tblPr"))
    tbl_w = ET.SubElement(tbl_pr, _w("tblW"))
    tbl_w.set(_w("w"), str(PRINTABLE_WIDTH_TWIPS))
    tbl_w.set(_w("type"), "dxa")
    tbl_jc = ET.SubElement(tbl_pr, _w("jc"))
    tbl_jc.set(_w("val"), "left")

    borders = ET.SubElement(tbl_pr, _w("tblBorders"))
    for edge in ("top", "bottom", "insideH"):
        b_el = ET.SubElement(borders, _w(edge))
        b_el.set(_w("val"), "single")
        b_el.set(_w("sz"), "6" if edge in ("top", "bottom") else "4")
        b_el.set(_w("space"), "0")
        b_el.set(_w("color"), "444444" if edge in ("top", "bottom") else "BFBFBF")
    for edge in ("left", "right", "insideV"):
        b_el = ET.SubElement(borders, _w(edge))
        b_el.set(_w("val"), "single")
        b_el.set(_w("sz"), "4")
        b_el.set(_w("space"), "0")
        b_el.set(_w("color"), "BFBFBF")

    cell_mar = ET.SubElement(tbl_pr, _w("tblCellMar"))
    for side, val in (("top", "60"), ("bottom", "60"), ("left", "90"), ("right", "90")):
        s_el = ET.SubElement(cell_mar, _w(side))
        s_el.set(_w("w"), val)
        s_el.set(_w("type"), "dxa")

    tbl_grid = ET.SubElement(tbl, _w("tblGrid"))
    for cw in col_widths:
        gc = ET.SubElement(tbl_grid, _w("gridCol"))
        gc.set(_w("w"), str(cw))

    for r_idx, row_cells in enumerate(rows):
        tr = ET.SubElement(tbl, _w("tr"))
        tr_pr = ET.SubElement(tr, _w("trPr"))
        ET.SubElement(tr_pr, _w("cantSplit"))
        if r_idx == 0:
            ET.SubElement(tr_pr, _w("tblHeader"))
        for c_idx, cell_text in enumerate(row_cells):
            tc = ET.SubElement(tr, _w("tc"))
            tc_pr = ET.SubElement(tc, _w("tcPr"))
            tc_w = ET.SubElement(tc_pr, _w("tcW"))
            tc_w.set(_w("w"), str(col_widths[c_idx]))
            tc_w.set(_w("type"), "dxa")
            if r_idx == 0:
                shd = ET.SubElement(tc_pr, _w("shd"))
                shd.set(_w("val"), "clear")
                shd.set(_w("color"), "auto")
                shd.set(_w("fill"), "EFEFEF")
            p = _make_paragraph(
                align="left",
                line_spacing=240,
                before=0,
                after=0,
                left_ind=None,
                first_line=None,
            )
            _append_formatted_runs(
                p,
                cell_text.strip(),
                bold=(r_idx == 0),
                size_half_pt=18,
            )
            tc.append(p)
    return tbl


def _normalize_margins(sect_pr: ET.Element) -> None:
    pg_sz = sect_pr.find(_w("pgSz"))
    if pg_sz is not None:
        pg_sz.set(_w("w"), A4_WIDTH_TWIPS)
        pg_sz.set(_w("h"), A4_HEIGHT_TWIPS)
    pg_mar = sect_pr.find(_w("pgMar"))
    if pg_mar is not None:
        pg_mar.set(_w("left"), MARGIN_4CM_TWIPS)
        pg_mar.set(_w("right"), MARGIN_3CM_TWIPS)
        pg_mar.set(_w("top"), MARGIN_3CM_TWIPS)
        pg_mar.set(_w("bottom"), MARGIN_3CM_TWIPS)


def _create_footer_xml() -> bytes:
    ftr = ET.Element(_w("ftr"))
    p = ET.SubElement(ftr, _w("p"))
    ppr = ET.SubElement(p, _w("pPr"))
    jc = ET.SubElement(ppr, _w("jc"))
    jc.set(_w("val"), "center")

    def _add_field_run(child_tag: str, text: str | None = None) -> None:
        run = ET.SubElement(p, _w("r"))
        rpr = ET.SubElement(run, _w("rPr"))
        rf = ET.SubElement(rpr, _w("rFonts"))
        rf.set(_w("ascii"), "Arial")
        rf.set(_w("hAnsi"), "Arial")
        rf.set(_w("cs"), "Arial")
        sz = ET.SubElement(rpr, _w("sz"))
        sz.set(_w("val"), "20")
        szcs = ET.SubElement(rpr, _w("szCs"))
        szcs.set(_w("val"), "20")
        el = ET.SubElement(run, _w(child_tag))
        if child_tag == "fldChar":
            el.set(_w("fldCharType"), text or "begin")
        elif child_tag == "instrText":
            el.set(f"{{{XML_NS}}}space", "preserve")
            el.text = text
        elif text is not None:
            el.text = text

    _add_field_run("fldChar", "begin")
    _add_field_run("instrText", " PAGE ")
    _add_field_run("fldChar", "separate")
    _add_field_run("t", "1")
    _add_field_run("fldChar", "end")
    return ET.tostring(ftr, encoding="utf-8", xml_declaration=True)


def _parse_markdown_body(md_text: str) -> list[ET.Element]:
    marker = "## BAB I PENDAHULUAN"
    start_idx = md_text.find(marker)
    if start_idx == -1:
        raise ValueError(f"Expected '{marker}' in input Markdown")
    lines = md_text[start_idx:].splitlines()

    elements: list[ET.Element] = []
    in_references = False
    first_chapter = True
    current_level = 1  # 1 under ##/### (left=720), 2 under #### (left=1440)
    idx = 0

    while idx < len(lines):
        raw_line = lines[idx]
        line = raw_line.strip()
        if not line:
            idx += 1
            continue

        # Display math block $$...$$
        if line.startswith("$$") and line.endswith("$$") and len(line) > 4:
            expr = line[2:-2].strip()
            p = _make_paragraph(align="center", line_spacing=360, before=120, after=120)
            _append_math_runs(p, expr, size_half_pt=20)
            elements.append(p)
            idx += 1
            continue

        # Markdown table block
        if line.startswith("|") and idx + 1 < len(lines) and re.match(
            r"^\|\s*[-:]+", lines[idx + 1].strip()
        ):
            table_rows: list[list[str]] = []
            while idx < len(lines) and lines[idx].strip().startswith("|"):
                row_str = lines[idx].strip().strip("|")
                cells = [c.strip() for c in row_str.split("|")]
                if not all(re.fullmatch(r"[-:\s]+", c) for c in cells):
                    table_rows.append(cells)
                idx += 1
            if table_rows:
                elements.append(_build_table(table_rows))
            continue

        # Chapter heading: ## BAB ... / ## LAMPIRAN / ## DAFTAR PUSTAKA
        if line.startswith("## "):
            title_text = line[3:].strip()
            in_references = title_text == "DAFTAR PUSTAKA"
            current_level = 1
            p = _make_paragraph(
                style="Title",
                align="center",
                line_spacing=480,
                before=0,
                after=120,
                keep_next=True,
                page_break_before=not first_chapter,
            )
            _append_run(p, title_text, bold=True, size_half_pt=28)
            elements.append(p)
            first_chapter = False
            idx += 1
            continue

        # Subbab level 1: ### X.Y Title
        if line.startswith("### "):
            heading = line[4:].strip()
            current_level = 1
            m_sub = re.match(r"^(\d+\.\d+)\s+(.+)$", heading)
            p = _make_paragraph(
                align="both",
                line_spacing=480,
                before=120,
                after=0,
                left_ind=720,
                hanging=360,
                keep_next=True,
            )
            if m_sub:
                _append_run(p, m_sub.group(1), bold=True, size_half_pt=20)
                _append_tab(p, bold=True, size_half_pt=20)
                _append_formatted_runs(p, m_sub.group(2), bold=True, size_half_pt=20)
            else:
                _append_formatted_runs(p, heading, bold=True, size_half_pt=20)
            elements.append(p)
            idx += 1
            continue

        # Subbab level 2: #### X.Y.Z Title
        if line.startswith("#### "):
            heading = line[5:].strip()
            current_level = 2
            m_sub = re.match(r"^(\d+\.\d+\.\d+)\s+(.+)$", heading)
            p = _make_paragraph(
                align="both",
                line_spacing=480,
                before=120,
                after=0,
                left_ind=1440,
                hanging=440,
                keep_next=True,
            )
            if m_sub:
                _append_run(p, m_sub.group(1), bold=True, size_half_pt=20)
                _append_tab(p, bold=True, size_half_pt=20)
                _append_formatted_runs(p, m_sub.group(2), bold=True, size_half_pt=20)
            else:
                _append_formatted_runs(p, heading, bold=True, size_half_pt=20)
            elements.append(p)
            idx += 1
            continue

        # Table caption above table
        if line.startswith("**Tabel "):
            p = _make_paragraph(
                align="left",
                line_spacing=240,
                before=180,
                after=80,
                left_ind=0,
                keep_next=True,
            )
            _append_formatted_runs(p, line, size_half_pt=20)
            elements.append(p)
            idx += 1
            continue

        # Table source caption below table
        if line.startswith("*Sumber:"):
            p = _make_paragraph(
                align="left",
                line_spacing=240,
                before=60,
                after=180,
                left_ind=0,
            )
            _append_formatted_runs(p, line, size_half_pt=18)
            elements.append(p)
            idx += 1
            continue

        # Bibliography entry
        if in_references:
            p = _make_paragraph(
                align="both",
                line_spacing=240,
                before=0,
                after=120,
                left_ind=880,
                hanging=440,
            )
            _append_formatted_runs(p, line, size_half_pt=20)
            elements.append(p)
            idx += 1
            continue

        # Numbered list item
        m_list = re.match(r"^(\d+\.)\s+(.+)$", line)
        if m_list:
            base_ind = 1440 if current_level == 1 else 2160
            p = _make_paragraph(
                align="both",
                line_spacing=480,
                before=0,
                after=0,
                left_ind=base_ind,
                hanging=360,
            )
            _append_run(p, m_list.group(1), size_half_pt=20)
            _append_tab(p, size_half_pt=20)
            _append_formatted_runs(p, m_list.group(2), size_half_pt=20)
            elements.append(p)
            idx += 1
            continue

        # Standard body paragraph (first-line indented, 2.0 spacing, Arial 10 pt)
        base_ind = 720 if current_level == 1 else 1440
        p = _make_paragraph(
            align="both",
            line_spacing=480,
            before=0,
            after=0,
            left_ind=base_ind,
            first_line=720,
        )
        _append_formatted_runs(p, line, size_half_pt=20)
        elements.append(p)
        idx += 1

    return elements


def build_docx(
    md_path: Path,
    template_docx: Path,
    out_docx: Path,
) -> Path:
    """Build a formatted DOCX cloning front-matter and styles from template_docx."""
    md_text = md_path.read_text(encoding="utf-8")
    new_body_elements = _parse_markdown_body(md_text)

    with zipfile.ZipFile(template_docx, "r") as zin:
        entries = {name: zin.read(name) for name in zin.namelist()}

    doc_root = ET.fromstring(entries["word/document.xml"])
    body = doc_root.find(_w("body"))
    if body is None:
        raise ValueError("Template DOCX has no <w:body>")

    # Preserve front matter (indices 0..169 up to the section break before BAB I).
    children = list(body)
    front_end = None
    for idx, child in enumerate(children):
        txt = "".join(child.itertext()).strip()
        if txt == "BAB I PENDAHULUAN":
            front_end = idx
            break
    if front_end is None:
        raise ValueError("Could not locate 'BAB I PENDAHULUAN' in template DOCX")

    front_elements = children[:front_end]
    final_sect_pr = body.find(_w("sectPr"))
    if final_sect_pr is None:
        raise ValueError("Template DOCX missing final <w:sectPr>")

    for sect in body.findall(f".//{_w('sectPr')}"):
        _normalize_margins(sect)
    _normalize_margins(final_sect_pr)

    # Attach bottom-center Arabic page numbering starting at 1 on the main body section.
    if final_sect_pr.find(_w("footerReference")) is None:
        fref = ET.Element(_w("footerReference"))
        fref.set(_w("type"), "default")
        fref.set(_r("id"), "rIdFooter1")
        final_sect_pr.insert(0, fref)
    pg_num = final_sect_pr.find(_w("pgNumType"))
    if pg_num is None:
        pg_num = ET.SubElement(final_sect_pr, _w("pgNumType"))
    pg_num.set(_w("start"), "1")

    for child in list(body):
        body.remove(child)
    for el in front_elements:
        body.append(el)
    for el in new_body_elements:
        body.append(el)
    body.append(final_sect_pr)

    entries["word/document.xml"] = ET.tostring(doc_root, encoding="utf-8", xml_declaration=True)
    entries["word/footer1.xml"] = _create_footer_xml()

    rels_text = entries["word/_rels/document.xml.rels"].decode("utf-8")
    if 'Id="rIdFooter1"' not in rels_text:
        footer_rel = (
            '<Relationship Id="rIdFooter1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" '
            'Target="footer1.xml"/>'
        )
        rels_text = rels_text.replace("</Relationships>", f"{footer_rel}</Relationships>")
    entries["word/_rels/document.xml.rels"] = rels_text.encode("utf-8")

    ct_text = entries["[Content_Types].xml"].decode("utf-8")
    if 'PartName="/word/footer1.xml"' not in ct_text:
        footer_ov = (
            '<Override PartName="/word/footer1.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
        )
        ct_text = ct_text.replace("</Types>", f"{footer_ov}</Types>")
    entries["[Content_Types].xml"] = ct_text.encode("utf-8")

    out_docx.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_docx, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for name, data in entries.items():
            zout.writestr(name, data)
    return out_docx


def convert_docx_to_pdf(docx_path: Path, out_pdf: Path) -> Path:
    """Convert DOCX to PDF using headless LibreOffice."""
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp_profile:
        proc = subprocess.run(
            [
                "soffice",
                "--headless",
                f"-env:UserInstallation=file://{tmp_profile}",
                "--convert-to",
                "pdf",
                "--outdir",
                str(out_pdf.parent),
                str(docx_path),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"LibreOffice PDF export failed: {proc.stderr}\n{proc.stdout}")
    expected_pdf = out_pdf.parent / f"{docx_path.stem}.pdf"
    if expected_pdf != out_pdf and expected_pdf.exists():
        expected_pdf.replace(out_pdf)
    if not out_pdf.exists():
        raise FileNotFoundError(f"Expected PDF not generated at {out_pdf}")
    return out_pdf


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export thesis Markdown draft to DOCX and PDF.")
    parser.add_argument(
        "--input",
        type=Path,
        default=REPO_ROOT / "docs" / "DRAFT_REPORT.md",
        help="Input Markdown manuscript path.",
    )
    parser.add_argument(
        "--template",
        type=Path,
        default=REPO_ROOT / "docs" / "DRAFT_REPORT_ORIGINAL.docx",
        help="Template DOCX path preserving cover and styles.",
    )
    parser.add_argument(
        "--docx",
        type=Path,
        default=REPO_ROOT / "docs" / "DRAFT_REPORT.docx",
        help="Output DOCX path.",
    )
    parser.add_argument(
        "--pdf",
        action="store_true",
        help="Also convert output DOCX to PDF via LibreOffice.",
    )
    parser.add_argument(
        "--pdf-out",
        type=Path,
        default=None,
        help="Optional explicit PDF output path (defaults to --docx stem .pdf).",
    )
    args = parser.parse_args(argv)

    built_docx = build_docx(args.input, args.template, args.docx)
    print(f"Generated DOCX: {built_docx}")
    if args.pdf:
        pdf_target = args.pdf_out or built_docx.with_suffix(".pdf")
        built_pdf = convert_docx_to_pdf(built_docx, pdf_target)
        print(f"Generated PDF: {built_pdf}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
