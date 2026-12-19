"""Export DRAFT_REPORT.md into formatted DOCX and PDF matching DRAFT_REPORT_ORIGINAL.docx."""

from __future__ import annotations

import argparse
import re
import struct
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
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"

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
    r"\Delta": "Δ",
    r"\tau": "τ",
    r"\mu": "μ",
    r"\sum": "∑",
    r"\prod": "∏",
    r"\argmax": "arg max",
    r"\max": "max",
    r"\min": "min",
    r"\mid": "|",
    r"\sim": "~",
    r"\in": "∈",
    r"\notin": "∉",
    r"\land": "∧",
    r"\emptyset": "∅",
    r"\sqrt": "√",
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
                "speed",
                "headway",
                "front",
                "ego",
                "lane",
                "orig",
                "target",
                "bias",
                "jika",
                "lainnya",
                "PBRS",
                "Fixed",
                "Optuna",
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


def _build_table(
    rows: list[list[str]],
    col_aligns: list[str] | None = None,
) -> ET.Element:
    tbl = ET.Element(_w("tbl"))
    n_cols = len(rows[0])
    # Give wide text/description and identifier columns extra room.
    head_first = rows[0][0].strip() if rows and rows[0] else ""
    head_second = rows[0][1].strip() if rows and len(rows[0]) > 1 else ""
    if n_cols == 2:
        if head_first == "Algoritma":
            weights = [1.0, 4.0]
        elif head_first == "Pengaturan":
            weights = [1.85, 3.15]
        elif head_first.startswith("Pemeriksaan"):
            weights = [2.30, 2.70]
        else:
            weights = [1.85, 3.15]
    elif n_cols == 3:
        if head_first == "Kategori":
            weights = [1.95, 1.85, 1.20]
        elif head_first == "Kategori Variabel":
            weights = [1.30, 1.65, 3.65]
        elif head_first == "Parameter" and head_second == "Nilai":
            weights = [1.30, 1.05, 3.65]
        elif head_first == "Parameter" and head_second == "Tipe Pencarian":
            weights = [1.65, 1.25, 2.50]
        elif head_first == "Parameter":
            weights = [1.95, 1.75, 1.75]
        elif head_first == "Algoritma":
            weights = [0.95, 1.85, 3.20]
        elif head_first == "Tahap":
            weights = [2.35, 1.55, 0.90]
        elif head_first == "Simbol":
            weights = [1.45, 1.55, 3.50]
        else:
            weights = [1.5, 2.7, 2.2]
    elif n_cols == 4:
        if head_first == "ID":
            weights = [0.75, 1.20, 1.65, 2.00]
        elif head_first == "Parameter" and head_second == "`highway-v0`":
            weights = [1.90, 1.00, 1.05, 2.65]
        elif head_first == "Parameter":
            weights = [1.95, 1.15, 1.15, 1.15]
        elif head_first == "Kategori":
            weights = [1.20, 1.45, 1.70, 2.65]
        else:
            weights = [1.45, 1.55, 1.55, 1.85]
    elif n_cols == 5:
        if head_first == "Kebijakan":
            weights = [1.50, 1.45, 1.10, 1.25, 1.30]
        elif head_first == "Algoritma":
            weights = [0.85, 1.40, 1.10, 1.15, 1.50]
        elif head_first == "Varian Lingkungan":
            weights = [1.45, 0.95, 1.20, 1.15, 1.25]
        elif head_first == "Kandidat":
            weights = [1.20, 1.15, 1.25, 1.35, 1.45]
        elif head_first == "Studi":
            weights = [1.55, 1.45, 1.35, 1.10, 1.15]
        else:
            weights = [1.15, 1.55, 1.20, 1.20, 1.50]
    elif n_cols == 6:
        if head_first == "Kebijakan":
            weights = [1.30, 1.35, 1.05, 0.90, 0.95, 1.00]
        elif head_first == "Kandidat":
            weights = [1.10, 1.00, 0.95, 1.15, 1.20, 1.15]
        elif head_first == "Studi":
            weights = [1.55, 0.90, 0.90, 1.10, 1.10, 1.15]
        else:
            weights = [1.6, 1.3, 1.4, 1.5, 1.3, 2.1]
    elif n_cols == 7:
        weights = [1.55, 0.85, 1.00, 1.08, 0.85, 0.98, 0.78]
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
    for edge in ("top", "bottom", "left", "right", "insideH", "insideV"):
        b_el = ET.SubElement(borders, _w(edge))
        b_el.set(_w("val"), "single")
        b_el.set(_w("sz"), "4")
        b_el.set(_w("space"), "0")
        b_el.set(_w("color"), "000000")

    cell_mar = ET.SubElement(tbl_pr, _w("tblCellMar"))
    for side, val in (("top", "60"), ("bottom", "60"), ("left", "90"), ("right", "90")):
        s_el = ET.SubElement(cell_mar, _w(side))
        s_el.set(_w("w"), val)
        s_el.set(_w("type"), "dxa")

    tbl_grid = ET.SubElement(tbl, _w("tblGrid"))
    for cw in col_widths:
        gc = ET.SubElement(tbl_grid, _w("gridCol"))
        gc.set(_w("w"), str(cw))

    merge_first_col = n_cols == 3 and head_first == "Kategori"
    prev_cat: str | None = None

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

            text_val = cell_text.strip()
            if merge_first_col and r_idx > 0 and c_idx == 0:
                vm = ET.SubElement(tc_pr, _w("vMerge"))
                if text_val and text_val == prev_cat:
                    text_val = ""
                else:
                    vm.set(_w("val"), "restart")
                    prev_cat = text_val

            cell_align = (
                col_aligns[c_idx]
                if col_aligns and c_idx < len(col_aligns) and r_idx > 0
                else "left"
            )
            p = _make_paragraph(
                align=cell_align,
                line_spacing=240,
                before=0,
                after=0,
                left_ind=None,
                first_line=None,
            )
            if text_val:
                _append_formatted_runs(
                    p,
                    text_val,
                    bold=(r_idx == 0),
                    size_half_pt=18,
                )
            tc.append(p)
    return tbl


def _build_code_block(code_lines: list[str]) -> ET.Element:
    """Render a fenced Markdown pseudocode block inside a bordered shaded box."""
    tbl = ET.Element(_w("tbl"))
    tbl_pr = ET.SubElement(tbl, _w("tblPr"))
    tbl_w = ET.SubElement(tbl_pr, _w("tblW"))
    tbl_w.set(_w("w"), str(PRINTABLE_WIDTH_TWIPS))
    tbl_w.set(_w("type"), "dxa")
    tbl_jc = ET.SubElement(tbl_pr, _w("jc"))
    tbl_jc.set(_w("val"), "left")

    borders = ET.SubElement(tbl_pr, _w("tblBorders"))
    for edge in ("top", "bottom", "left", "right"):
        b_el = ET.SubElement(borders, _w(edge))
        b_el.set(_w("val"), "single")
        b_el.set(_w("sz"), "6")
        b_el.set(_w("space"), "0")
        b_el.set(_w("color"), "CCCCCC")

    cell_mar = ET.SubElement(tbl_pr, _w("tblCellMar"))
    for side, val in (("top", "90"), ("bottom", "90"), ("left", "140"), ("right", "140")):
        s_el = ET.SubElement(cell_mar, _w(side))
        s_el.set(_w("w"), val)
        s_el.set(_w("type"), "dxa")

    tbl_grid = ET.SubElement(tbl, _w("tblGrid"))
    gc = ET.SubElement(tbl_grid, _w("gridCol"))
    gc.set(_w("w"), str(PRINTABLE_WIDTH_TWIPS))

    tr = ET.SubElement(tbl, _w("tr"))
    tr_pr = ET.SubElement(tr, _w("trPr"))
    ET.SubElement(tr_pr, _w("cantSplit"))
    tc = ET.SubElement(tr, _w("tc"))
    tc_pr = ET.SubElement(tc, _w("tcPr"))
    tc_w = ET.SubElement(tc_pr, _w("tcW"))
    tc_w.set(_w("w"), str(PRINTABLE_WIDTH_TWIPS))
    tc_w.set(_w("type"), "dxa")
    shd = ET.SubElement(tc_pr, _w("shd"))
    shd.set(_w("val"), "clear")
    shd.set(_w("color"), "auto")
    shd.set(_w("fill"), "F7F9FB")

    lines_to_emit = code_lines if code_lines else [""]
    for code_line in lines_to_emit:
        p = _make_paragraph(
            align="left",
            line_spacing=240,
            before=0,
            after=0,
            left_ind=None,
            first_line=None,
        )
        _append_run(p, code_line if code_line else " ", size_half_pt=17, font_name="Courier New")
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


def _read_png_dimensions(png_bytes: bytes) -> tuple[int, int]:
    """Read (width, height) in pixels from a PNG IHDR chunk."""
    if png_bytes[:8] != b"\x89PNG\r\n\x1a\n" or len(png_bytes) < 24:
        raise ValueError("Invalid PNG image bytes")
    width, height = struct.unpack(">II", png_bytes[16:24])
    return int(width), int(height)


def _make_image_paragraph(
    rid: str,
    doc_pr_id: int,
    alt_text: str,
    png_bytes: bytes,
) -> ET.Element:
    """Create a centered paragraph embedding an inline PNG image sized for A4."""
    px_w, px_h = _read_png_dimensions(png_bytes)
    cx = 4_896_000  # 13.6 cm inside 14.0 cm printable width
    cy = int(round(cx * (px_h / max(px_w, 1))))
    max_cy = 6_400_000
    if cy > max_cy:
        cy = max_cy
        cx = int(round(cy * (px_w / max(px_h, 1))))

    p = _make_paragraph(
        align="center",
        line_spacing=240,
        before=120,
        after=80,
        left_ind=0,
        keep_next=True,
    )
    run = ET.SubElement(p, _w("r"))
    drawing = ET.SubElement(run, _w("drawing"))
    inline = ET.SubElement(
        drawing,
        f"{{{WP_NS}}}inline",
        {"distT": "0", "distB": "0", "distL": "0", "distR": "0"},
    )
    ET.SubElement(inline, f"{{{WP_NS}}}extent", {"cx": str(cx), "cy": str(cy)})
    ET.SubElement(
        inline, f"{{{WP_NS}}}effectExtent", {"l": "0", "t": "0", "r": "0", "b": "0"}
    )
    ET.SubElement(
        inline,
        f"{{{WP_NS}}}docPr",
        {"id": str(doc_pr_id), "name": alt_text or f"Figure {doc_pr_id}"},
    )
    c_nv_pr = ET.SubElement(inline, f"{{{WP_NS}}}cNvGraphicFramePr")
    ET.SubElement(
        c_nv_pr,
        f"{{{A_NS}}}graphicFrameLocks",
        {"noChangeAspect": "1"},
    )
    graphic = ET.SubElement(inline, f"{{{A_NS}}}graphic")
    graphic_data = ET.SubElement(
        graphic,
        f"{{{A_NS}}}graphicData",
        {"uri": PIC_NS},
    )
    pic = ET.SubElement(graphic_data, f"{{{PIC_NS}}}pic")
    nv_pic_pr = ET.SubElement(pic, f"{{{PIC_NS}}}nvPicPr")
    ET.SubElement(
        nv_pic_pr,
        f"{{{PIC_NS}}}cNvPr",
        {"id": str(doc_pr_id), "name": alt_text or f"Figure {doc_pr_id}"},
    )
    ET.SubElement(nv_pic_pr, f"{{{PIC_NS}}}cNvPicPr")
    blip_fill = ET.SubElement(pic, f"{{{PIC_NS}}}blipFill")
    ET.SubElement(blip_fill, f"{{{A_NS}}}blip", {_r("embed"): rid})
    stretch = ET.SubElement(blip_fill, f"{{{A_NS}}}stretch")
    ET.SubElement(stretch, f"{{{A_NS}}}fillRect")
    sp_pr = ET.SubElement(pic, f"{{{PIC_NS}}}spPr")
    xfrm = ET.SubElement(sp_pr, f"{{{A_NS}}}xfrm")
    ET.SubElement(xfrm, f"{{{A_NS}}}off", {"x": "0", "y": "0"})
    ET.SubElement(xfrm, f"{{{A_NS}}}ext", {"cx": str(cx), "cy": str(cy)})
    prst_geom = ET.SubElement(sp_pr, f"{{{A_NS}}}prstGeom", {"prst": "rect"})
    ET.SubElement(prst_geom, f"{{{A_NS}}}avLst")
    return p


def _parse_markdown_body(
    md_text: str,
    md_dir: Path,
) -> tuple[list[ET.Element], list[tuple[str, str, bytes]]]:
    marker = "## BAB I PENDAHULUAN"
    start_idx = md_text.find(marker)
    if start_idx == -1:
        raise ValueError(f"Expected '{marker}' in input Markdown")
    lines = md_text[start_idx:].splitlines()

    elements: list[ET.Element] = []
    embedded_images: list[tuple[str, str, bytes]] = []
    in_references = False
    first_chapter = True
    current_level = 1  # 1 under ##/### (left=720), 2 under #### (left=1440)
    last_caption_kind = "table"
    after_block_gap = False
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

        # Fenced pseudocode / code block ```...```
        if line.startswith("```"):
            idx += 1
            code_lines: list[str] = []
            while idx < len(lines) and not lines[idx].strip().startswith("```"):
                code_lines.append(lines[idx].rstrip())
                idx += 1
            if idx < len(lines) and lines[idx].strip().startswith("```"):
                idx += 1
            elements.append(_build_code_block(code_lines))
            continue

        # Markdown table block
        if line.startswith("|") and idx + 1 < len(lines) and re.match(
            r"^\|\s*[-:]+", lines[idx + 1].strip()
        ):
            table_rows: list[list[str]] = []
            col_aligns: list[str] | None = None
            while idx < len(lines) and lines[idx].strip().startswith("|"):
                row_str = lines[idx].strip().strip("|")
                cells = [c.strip() for c in row_str.split("|")]
                if all(re.fullmatch(r"[-:\s]+", c) for c in cells):
                    col_aligns = []
                    for c in cells:
                        cs = c.strip()
                        if cs.startswith(":") and cs.endswith(":"):
                            col_aligns.append("center")
                        elif cs.endswith(":"):
                            col_aligns.append("right")
                        else:
                            col_aligns.append("left")
                else:
                    table_rows.append(cells)
                idx += 1
            if table_rows:
                elements.append(_build_table(table_rows, col_aligns=col_aligns))
                after_block_gap = True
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
            is_two_digit_sub = bool(m_sub and len(m_sub.group(1)) >= 4)
            p = _make_paragraph(
                align="both",
                line_spacing=480,
                before=120,
                after=0,
                left_ind=860 if is_two_digit_sub else 720,
                hanging=500 if is_two_digit_sub else 360,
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

        # Embedded image block ![alt](path)
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", line)
        if m_img:
            alt_text = m_img.group(1).strip()
            raw_img_path = Path(m_img.group(2).strip())
            img_path = raw_img_path if raw_img_path.is_absolute() else (md_dir / raw_img_path).resolve()
            if not img_path.exists():
                raise FileNotFoundError(f"Embedded image not found: {img_path}")
            png_bytes = img_path.read_bytes()
            img_idx = len(embedded_images) + 1
            rid = f"rIdEmbImg{img_idx}"
            target_rel = f"media/embedded_img_{img_idx}.png"
            embedded_images.append((rid, target_rel, png_bytes))
            elements.append(_make_image_paragraph(rid, 100 + img_idx, alt_text, png_bytes))
            last_caption_kind = "figure"
            idx += 1
            continue

        # Table or pseudocode caption above block
        if line.startswith("**Tabel ") or line.startswith("**Pseudocode "):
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
            last_caption_kind = "table"
            idx += 1
            continue

        # Figure caption below image
        if line.startswith("**Gambar "):
            p = _make_paragraph(
                align="center",
                line_spacing=240,
                before=80,
                after=40,
                left_ind=0,
                keep_next=True,
            )
            _append_formatted_runs(p, line, size_half_pt=20)
            elements.append(p)
            last_caption_kind = "figure"
            after_block_gap = True
            idx += 1
            continue

        # Table or figure source caption below table/figure
        if line.startswith("*Sumber:"):
            p = _make_paragraph(
                align="center" if last_caption_kind == "figure" else "left",
                line_spacing=240,
                before=60,
                after=180,
                left_ind=0,
            )
            _append_formatted_runs(p, line, size_half_pt=18)
            elements.append(p)
            after_block_gap = False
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
                before=120 if after_block_gap else 0,
                after=0,
                left_ind=base_ind,
                hanging=360,
            )
            after_block_gap = False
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
            before=120 if after_block_gap else 0,
            after=0,
            left_ind=base_ind,
            first_line=720,
        )
        after_block_gap = False
        _append_formatted_runs(p, line, size_half_pt=20)
        elements.append(p)
        idx += 1

    return elements, embedded_images


def build_docx(
    md_path: Path,
    template_docx: Path,
    out_docx: Path,
) -> Path:
    """Build a formatted DOCX cloning front-matter and styles from template_docx."""
    md_text = md_path.read_text(encoding="utf-8")
    new_body_elements, embedded_images = _parse_markdown_body(md_text, md_path.resolve().parent)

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
    for el in front_elements:
        for t_el in el.iter(_w("t")):
            if t_el.text and "Dhanny Setiawan, S.T., M.T." in t_el.text and "Dr. " not in t_el.text:
                t_el.text = t_el.text.replace(
                    "Dhanny Setiawan, S.T., M.T.",
                    "Dr. Dhanny Setiawan, S.T., M.T.",
                )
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
    for rid, target_rel, png_bytes in embedded_images:
        entries[f"word/{target_rel}"] = png_bytes
        if f'Id="{rid}"' not in rels_text:
            img_rel = (
                f'<Relationship Id="{rid}" '
                'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                f'Target="{target_rel}"/>'
            )
            rels_text = rels_text.replace("</Relationships>", f"{img_rel}</Relationships>")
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
