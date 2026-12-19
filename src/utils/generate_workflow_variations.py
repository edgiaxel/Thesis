"""Generate four editable SVG and 300-DPI PNG variations of the Chapter III workflow diagram."""

from __future__ import annotations

import argparse
import html
import subprocess
from pathlib import Path

from src.utils.config import REPO_ROOT

FONT_FAMILY = "Liberation Sans, Arial, sans-serif"
COLOR_INK = "#111827"
COLOR_MUTED = "#475569"
COLOR_BORDER = "#1F2937"
COLOR_CONTAINER_BORDER = "#475569"
COLOR_CONTAINER_FILL = "#F8FAFC"
COLOR_SUBCONTAINER_FILL = "#F1F5F9"
COLOR_HEADER_FILL = "#E2E8F0"
COLOR_WHITE = "#FFFFFF"


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _svg_wrap(width: int, height: int, body: list[str]) -> str:
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',
        "  <defs>",
        '    <marker id="arrow" viewBox="0 0 10 10" refX="8.5" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">',
        f'      <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="{COLOR_INK}"/>',
        "    </marker>",
        '    <marker id="arrow-muted" viewBox="0 0 10 10" refX="8.5" refY="5" '
        'markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">',
        f'      <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="{COLOR_MUTED}"/>',
        "    </marker>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{width}" height="{height}" fill="{COLOR_WHITE}"/>',
        *body,
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def _rect(
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    rx: float = 8,
    fill: str = COLOR_WHITE,
    stroke: str = COLOR_BORDER,
    sw: float = 1.4,
    dash: str | None = None,
) -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx:.1f}" ry="{rx:.1f}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw:.1f}"{dash_attr}/>'
    )


def _text(
    x: float,
    y: float,
    text: str,
    *,
    size: float = 12,
    weight: str = "normal",
    fill: str = COLOR_INK,
    anchor: str = "middle",
    style: str = "normal",
) -> str:
    return (
        f'  <text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
        f'dominant-baseline="central" font-family="{FONT_FAMILY}" '
        f'font-size="{size:.1f}" font-weight="{weight}" font-style="{style}" '
        f'fill="{fill}">{_esc(text)}</text>'
    )


def _titled_box(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subs: list[str] | None = None,
    *,
    rx: float = 7,
    fill: str = COLOR_WHITE,
    stroke: str = COLOR_BORDER,
    sw: float = 1.4,
    title_size: float = 12.2,
    sub_size: float = 10.4,
    title_color: str = COLOR_INK,
    sub_color: str = COLOR_MUTED,
    line_gap: float = 14.5,
) -> list[str]:
    out = [_rect(x, y, w, h, rx=rx, fill=fill, stroke=stroke, sw=sw)]
    cx = x + w / 2.0
    subs = subs or []
    if not subs:
        out.append(_text(cx, y + h / 2.0, title, size=title_size, weight="bold", fill=title_color))
        return out
    total_h = title_size + 5.0 + len(subs) * line_gap
    top_y = y + (h - total_h) / 2.0 + title_size / 2.0
    out.append(_text(cx, top_y, title, size=title_size, weight="bold", fill=title_color))
    cur_y = top_y + title_size / 2.0 + 5.0 + line_gap / 2.0
    for line in subs:
        out.append(_text(cx, cur_y, line, size=sub_size, fill=sub_color))
        cur_y += line_gap
    return out


def _pill(cx: float, cy: float, w: float, h: float, label: str, *, size: float = 12.5) -> list[str]:
    return [
        _rect(cx - w / 2.0, cy - h / 2.0, w, h, rx=h / 2.0, fill=COLOR_WHITE, stroke=COLOR_INK, sw=1.6),
        _text(cx, cy, label, size=size, weight="bold", fill=COLOR_INK),
    ]


def _container(
    x: float,
    y: float,
    w: float,
    h: float,
    header: str,
    *,
    subtitle: str | None = None,
    fill: str = COLOR_CONTAINER_FILL,
    stroke: str = COLOR_CONTAINER_BORDER,
    sw: float = 1.3,
    rx: float = 10,
    header_size: float = 12.5,
    sub_size: float = 10.3,
) -> list[str]:
    out = [_rect(x, y, w, h, rx=rx, fill=fill, stroke=stroke, sw=sw)]
    out.append(_text(x + w / 2.0, y + 20.0, header, size=header_size, weight="bold", fill=COLOR_INK))
    div_y = y + 34.0
    if subtitle:
        out.append(_text(x + w / 2.0, y + 38.0, subtitle, size=sub_size, fill=COLOR_MUTED))
        div_y = y + 51.0
    out.append(
        f'  <line x1="{x + 14:.1f}" y1="{div_y:.1f}" x2="{x + w - 14:.1f}" y2="{div_y:.1f}" '
        f'stroke="#CBD5E1" stroke-width="1.0"/>'
    )
    return out


def _path(
    points: list[tuple[float, float]],
    *,
    stroke: str = COLOR_INK,
    sw: float = 1.5,
    arrow: bool = True,
    muted: bool = False,
    dash: str | None = None,
) -> str:
    d_cmds = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
    for px, py in points[1:]:
        d_cmds.append(f"L {px:.1f} {py:.1f}")
    marker = ""
    if arrow:
        marker = ' marker-end="url(#arrow-muted)"' if muted else ' marker-end="url(#arrow)"'
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <path d="{" ".join(d_cmds)}" fill="none" stroke="{stroke}" '
        f'stroke-width="{sw:.1f}" stroke-linejoin="round"{dash_attr}{marker}/>'
    )


def _badge_label(cx: float, cy: float, text: str, *, w: float = 190, h: float = 22, size: float = 10.0) -> list[str]:
    return [
        _rect(cx - w / 2.0, cy - h / 2.0, w, h, rx=4, fill=COLOR_WHITE, stroke="#94A3B8", sw=1.0),
        _text(cx, cy, text, size=size, weight="bold", fill=COLOR_MUTED),
    ]


def build_variation_a() -> str:
    """Variation A: Chronological Research Pipeline with parallel 8-condition matrix."""
    w, h = 980, 1270
    cx = w / 2.0
    el: list[str] = []

    # Start
    el += _pill(cx, 32, 136, 34, "Mulai")
    el.append(_path([(cx, 49), (cx, 73)]))

    # Stage 1: Research Preparation
    el += _container(40, 76, 900, 114, "TAHAP 1: PERSIAPAN PENELITIAN")
    prep_items = [
        ("Identifikasi Masalah", ["Kendali jalan tol & PBRS"]),
        ("Studi Literatur", ["RL, DQN, PPO, PBRS, HPO"]),
        ("Analisis Kesenjangan", ["Interaksi PBRS x HPO"]),
        ("Rancangan Eksperimen", ["Desain faktorial 2 x 2 x 2"]),
    ]
    bw, bh, gap = 192, 54, 26
    x0 = 67
    for idx, (t, s) in enumerate(prep_items):
        bx = x0 + idx * (bw + gap)
        el += _titled_box(bx, 122, bw, bh, t, s, title_size=11.6, sub_size=9.8)
        if idx < len(prep_items) - 1:
            el.append(_path([(bx + bw, 149), (bx + bw + gap - 2, 149)]))

    el.append(_path([(cx, 190), (cx, 214)]))

    # Stage 2: Preliminary Experiments (P1-P6)
    el += _container(
        40,
        218,
        900,
        238,
        "TAHAP 2: STUDI PENDAHULUAN (PILOT P1-P6)",
        subtitle="Dilakukan berurutan pada pilot seeds (100-103) untuk mengunci keputusan eksperimen",
    )
    pilots_r1 = [
        ("P1: Uji Baseline Awal", ["DQN & PPO bawaan SB3 vs acak", "Hasil: bawaan gagal seimbang"]),
        ("P2: Kalibrasi Fixed", ["Uji manual DQN T1-T3 & PPO T1-T3", "Keputusan: pilih DQN T3 & PPO T2"]),
        ("P3: Uji Wrapper PBRS", ["Verifikasi speed_headway_exp", "Keputusan: rasio 2,93%-4,44%, kunci"]),
    ]
    pilots_r2 = [
        ("P4: Validasi Optuna", ["4 studi mini (5 trial x 12k, seed 200)", "Keputusan: kunci aturan HPO utama"]),
        ("P5: Seleksi Lingkungan", ["highway-v0 vs highway-fast-v0", "Keputusan: pilih highway-fast-v0"]),
        ("P6: Validasi Integrasi", ["Uji mini 8 kondisi (E01-E08, 4k)", "Keputusan: pipeline siap eksperimen"]),
    ]
    pw, ph, pgap = 264, 68, 28
    px0 = 66
    y_r1, y_r2 = 282, 376
    for idx, (t, s) in enumerate(pilots_r1):
        bx = px0 + idx * (pw + pgap)
        el += _titled_box(bx, y_r1, pw, ph, t, s, title_size=11.5, sub_size=9.8, line_gap=13.5)
        if idx < 2:
            el.append(_path([(bx + pw, y_r1 + ph / 2), (bx + pw + pgap - 2, y_r1 + ph / 2)]))
    # Connector P3 -> P4 cleanly centered in 26px middle channel
    p3_cx = px0 + 2 * (pw + pgap) + pw / 2
    p4_cx = px0 + pw / 2
    el.append(_path([(p3_cx, y_r1 + ph), (p3_cx, 362), (p4_cx, 362), (p4_cx, y_r2 - 2)]))
    for idx, (t, s) in enumerate(pilots_r2):
        bx = px0 + idx * (pw + pgap)
        el += _titled_box(bx, y_r2, pw, ph, t, s, title_size=11.5, sub_size=9.8, line_gap=13.5)
        if idx < 2:
            el.append(_path([(bx + pw, y_r2 + ph / 2), (bx + pw + pgap - 2, y_r2 + ph / 2)]))

    # Transition P6 -> Stage 3 with lock badge
    el.append(_path([(cx, 456), (cx, 502)]))
    el += _badge_label(cx, 478, "Penguncian Konfigurasi Eksperimen", w=230, h=22, size=10.2)

    # Stage 3: Main Factorial Experiment (8 Parallel Independent Conditions)
    el += _container(
        40,
        506,
        900,
        456,
        "TAHAP 3: EKSPERIMEN UTAMA (MATRIKS FAKTORIAL 2 x 2 x 2)",
        subtitle="8 kondisi independen paralel (bukan berurutan) pada highway-fast-v0 | 20 seed x 100.000 langkah = 160 model",
    )

    # Strategy split buses inside Stage 3
    el.append(_path([(cx, 558), (cx, 570), (266, 570), (266, 584)]))
    el.append(_path([(cx, 558), (cx, 570), (714, 570), (714, 584)]))

    # Left strategy container: Fixed
    el += _titled_box(
        68,
        586,
        396,
        52,
        "Jalur Fixed (Setelan Tetap Pilot P2)",
        ["Muat konfigurasi terkunci DQN T3 & PPO T2"],
        fill=COLOR_SUBCONTAINER_FILL,
        title_size=11.8,
        sub_size=10.0,
    )
    # Right strategy container: Optuna
    el += _titled_box(
        516,
        586,
        396,
        52,
        "Jalur Optuna (4 Studi HPO Independen)",
        ["40 trial x 25.000 langkah, seed 200; pilih konfigurasi terbaik"],
        fill=COLOR_SUBCONTAINER_FILL,
        title_size=11.8,
        sub_size=10.0,
    )

    # Parallel fan-out from Fixed to 4 independent conditions (2x2 grid with top parallel rail)
    fixed_cards = [
        (68, 668, "E01", "DQN | Original | Fixed"),
        (274, 668, "E02", "DQN | PBRS | Fixed"),
        (68, 752, "E05", "PPO | Original | Fixed"),
        (274, 752, "E06", "PPO | PBRS | Fixed"),
    ]
    optuna_cards = [
        (516, 668, "E03", "DQN | Original | Optuna"),
        (722, 668, "E04", "DQN | PBRS | Optuna"),
        (516, 752, "E07", "PPO | Original | Optuna"),
        (722, 752, "E08", "PPO | PBRS | Optuna"),
    ]

    # Fork lines from Fixed & Optuna into their parallel pairs (no sequential arrows between conditions!)
    # Fixed bus
    el.append(_path([(266, 638), (266, 652)], arrow=False))
    el.append(_path([(163, 652), (369, 652)], arrow=False))
    el.append(_path([(163, 652), (163, 666)]))
    el.append(_path([(369, 652), (369, 666)]))
    # Outer vertical rails feeding E05 and E06 in parallel without passing through E01/E02
    el.append(_path([(163, 652), (56, 652), (56, 783), (66, 783)]))
    el.append(_path([(369, 652), (476, 652), (476, 783), (466, 783)]))

    # Optuna bus
    el.append(_path([(714, 638), (714, 652)], arrow=False))
    el.append(_path([(611, 652), (817, 652)], arrow=False))
    el.append(_path([(611, 652), (611, 666)]))
    el.append(_path([(817, 652), (817, 666)]))
    el.append(_path([(611, 652), (504, 652), (504, 783), (514, 783)]))
    el.append(_path([(817, 652), (924, 652), (924, 783), (914, 783)]))

    cw, ch = 190, 62
    for x, y, cid, desc in fixed_cards + optuna_cards:
        el += _titled_box(
            x,
            y,
            cw,
            ch,
            cid,
            [desc, "20 seed x 100.000 langkah"],
            title_size=12.0,
            sub_size=9.7,
            line_gap=13.5,
        )

    # Parallel convergence rails from all 8 boxes into shared Training Output Bar
    el.append(_path([(258, 699), (266, 699), (266, 838)], arrow=False))
    el.append(_path([(274, 699), (266, 699)], arrow=False))
    el.append(_path([(163, 814), (163, 838)], arrow=False))
    el.append(_path([(369, 814), (369, 838)], arrow=False))
    el.append(_path([(163, 838), (369, 838)], arrow=False))
    el.append(_path([(266, 838), (266, 860)]))

    el.append(_path([(706, 699), (714, 699), (714, 838)], arrow=False))
    el.append(_path([(722, 699), (714, 699)], arrow=False))
    el.append(_path([(611, 814), (611, 838)], arrow=False))
    el.append(_path([(817, 814), (817, 838)], arrow=False))
    el.append(_path([(611, 838), (817, 838)], arrow=False))
    el.append(_path([(714, 838), (714, 860)]))

    # Shared convergence bar inside Stage 3
    el += _titled_box(
        68,
        862,
        844,
        54,
        "Keluaran Pelatihan Utama: 160 Model Terlatih (8 Kondisi x 20 Seed Independen)",
        ["Seed pelatihan 1000-1019 | Evaluasi berkala tiap 10.000 langkah | Checkpoint tiap 25.000 langkah"],
        fill=COLOR_WHITE,
        sw=1.5,
        title_size=11.8,
        sub_size=10.0,
    )
    el.append(
        _text(
            cx,
            938,
            "Catatan: E01-E08 dijalankan secara independen (tidak berurutan); seluruh model bermuara ke evaluasi yang seragam.",
            size=10.0,
            style="italic",
            fill=COLOR_MUTED,
        )
    )

    el.append(_path([(cx, 962), (cx, 992)]))

    # Stage 4: Final Evaluation & Statistical Comparison
    el += _container(40, 994, 900, 162, "TAHAP 4: EVALUASI AKHIR DAN ANALISIS PERBANDINGAN")
    el += _titled_box(
        68,
        1044,
        396,
        92,
        "Evaluasi Deterministik Tanpa Shaping",
        [
            "30 episode uji per model (seed 5000-5029)",
            "Reward asli simulator (wrapper PBRS nonaktif)",
            "Metrik kinerja, keselamatan, dan efisiensi belajar",
        ],
        title_size=11.8,
        sub_size=10.0,
        line_gap=14.5,
    )
    el.append(_path([(464, 1090), (514, 1090)]))
    el += _titled_box(
        516,
        1044,
        396,
        92,
        "Agregasi Per Seed & Analisis Statistik",
        [
            "Rata-rata 30 episode menjadi 1 nilai per seed (20 seed)",
            "Mean, SD, Median, IQR, IQM, dan Bootstrap CI 95%",
            "Perbandingan efek utama & interaksi (DiD)",
        ],
        title_size=11.8,
        sub_size=10.0,
        line_gap=14.5,
    )

    el.append(_path([(cx, 1156), (cx, 1190)]))
    el += _pill(cx, 1212, 224, 36, "Kesimpulan dan Selesai")

    return _svg_wrap(w, h, el)


def build_variation_b() -> str:
    """Variation B: Pilot Decision Pipeline focusing exclusively on P1-P6."""
    w, h = 980, 1040
    cx = w / 2.0
    el: list[str] = []

    # Header banner
    el += _titled_box(
        40,
        24,
        900,
        58,
        "Alur Keputusan Studi Pendahuluan (Pilot P1-P6)",
        ["Setiap tahap pilot menguji komponen tertentu dan menghasilkan keputusan terkunci untuk tahap berikutnya"],
        fill=COLOR_CONTAINER_FILL,
        stroke=COLOR_CONTAINER_BORDER,
        title_size=13.5,
        sub_size=10.6,
    )

    # Column Headers
    el += _titled_box(40, 100, 412, 34, "Tahap Studi Pendahuluan & Apa yang Diuji", fill=COLOR_HEADER_FILL, stroke=COLOR_CONTAINER_BORDER, title_size=11.4, rx=5)
    el += _titled_box(528, 100, 412, 34, "Temuan Utama & Keputusan Terkunci", fill=COLOR_HEADER_FILL, stroke=COLOR_CONTAINER_BORDER, title_size=11.4, rx=5)

    rows = [
        (
            "Pilot P1: Uji Baseline Awal",
            ["Uji DQN & PPO bawaan Stable-Baselines3 2.9.2", "Dibandingkan kebijakan acak (20.000 langkah, seed 100-101)"],
            "Keputusan P1: Lanjut Kalibrasi Manual (P2)",
            ["DQN bawaan tabrakan 100% (FASTER); PPO pasif 100% SLOWER", "Setelan bawaan hanya disimpan sebagai acuan awal"],
        ),
        (
            "Pilot P2: Kalibrasi Hyperparameter Fixed",
            ["Uji 3 kandidat DQN (T1-T3) & 3 kandidat PPO (T1-T3)", "n_envs = 4, 20.000 langkah pada highway-fast-v0"],
            "Keputusan P2: Kunci DQN T3 & PPO T2",
            ["DQN T3 terbaik (return 19,85; sukses 83,3%)", "PPO T2 stabil (sukses 96,7%, SD 0,35, aktif pindah lajur)"],
        ),
        (
            "Pilot P3: Implementasi & Uji Wrapper PBRS",
            ["Pasang speed_headway_exp pada DQN T3 & PPO T2", "Audit penjumlahan reward, terminal Phi = 0, dan skala sinyal"],
            "Keputusan P3: Kunci Parameter PBRS",
            ["Penjumlahan akurat; rasio shaping 2,93%-4,44% dari reward asli", "Konstanta PBRS (alpha = 0,5) dikunci di luar ruang Optuna"],
        ),
        (
            "Pilot P4: Validasi Pipeline Optuna (HPO)",
            ["4 studi mini (5 trial x 12.000 langkah, seed 200)", "Uji TPESampler, MedianPruner, dan objektif tanpa shaping"],
            "Keputusan P4: Kunci Protokol HPO Utama",
            ["0 kegagalan NaN; objektif murni pisahkan kebijakan aman & rawan", "Tetapkan 40 trial x 25.000 langkah, 10 startup, 40% warmup"],
        ),
        (
            "Pilot P5: Perbandingan & Seleksi Lingkungan",
            ["Bandingkan highway-v0 vs highway-fast-v0 (10.000 langkah)", "Evaluasi kecepatan komputasi & perilaku interaksi lalu lintas"],
            "Keputusan P5: Kunci highway-fast-v0",
            ["highway-fast-v0 10,35x-11,16x lebih cepat & lalu lintas tetap rapat", "highway-v0 tidak layak komputasi (proyeksi 136-229 jam)"],
        ),
        (
            "Pilot P6: Validasi Integrasi Pipeline",
            ["Uji integrasi mini seluruh 8 kondisi (E01-E08)", "4.000 langkah (seed 103), cek evaluasi akhir & agregasi"],
            "Keputusan P6: Kunci Spesifikasi Utama",
            ["Paritas evaluasi penutup diperbaiki (selisih 0,0 di 8 kondisi)", "Seluruh pipeline lulus 47 uji otomatis dan siap jalan utama"],
        ),
    ]

    row_h = 100
    row_gap = 24
    y_start = 152

    for idx, (lt, ls, rt, rs) in enumerate(rows):
        ry = y_start + idx * (row_h + row_gap)
        el += _titled_box(40, ry, 412, row_h, lt, ls, title_size=11.8, sub_size=10.1, line_gap=15.0)
        el += _titled_box(528, ry, 412, row_h, rt, rs, fill=COLOR_CONTAINER_FILL, title_size=11.4, sub_size=10.0, line_gap=15.0)
        # Horizontal arrow Stage -> Decision
        el.append(_path([(452, ry + row_h / 2), (526, ry + row_h / 2)]))
        el += _badge_label(490, ry + row_h / 2 - 14, "Hasil", w=46, h=17, size=9.2)
        # Vertical progression arrow to next stage
        if idx < len(rows) - 1:
            el.append(_path([(246, ry + row_h), (246, ry + row_h + row_gap - 2)]))
            # Subtle dashed dependency arrow from Decision box back to next Stage box
            mid_y = ry + row_h + row_gap / 2
            el.append(
                _path(
                    [(734, ry + row_h), (734, mid_y), (254, mid_y)],
                    stroke=COLOR_MUTED,
                    sw=1.1,
                    arrow=False,
                    dash="4,3",
                )
            )

    # Final convergence arrows into Locked Specification Bar
    last_bottom = y_start + 5 * (row_h + row_gap) + row_h
    el.append(_path([(246, last_bottom), (246, 916)]))
    el.append(_path([(734, last_bottom), (734, 916)]))

    el += _titled_box(
        40,
        918,
        900,
        88,
        "Spesifikasi Eksperimen Utama Terkunci (Masuk ke Matriks E01-E08)",
        [
            "Lingkungan: highway-fast-v0  |  Setelan Tetap: DQN T3 & PPO T2  |  PBRS: speed_headway_exp (alpha = 0,5)",
            "Optuna: 4 studi x 40 trial x 25.000 langkah (seed 200)  |  Pelatihan Utama: 8 kondisi x 20 seed x 100.000 langkah",
        ],
        fill=COLOR_WHITE,
        stroke=COLOR_INK,
        sw=1.7,
        title_size=12.4,
        sub_size=10.2,
        line_gap=16.0,
    )

    return _svg_wrap(w, h, el)


def build_variation_c() -> str:
    """Variation C: Swimlane Experimental Design separating DQN and PPO parallel paths."""
    w, h = 1120, 956
    cx = w / 2.0
    el: list[str] = []

    # Top shared phase
    el += _titled_box(
        40,
        24,
        1040,
        84,
        "Tahap Persiapan dan Penguncian Studi Pendahuluan (Pilot P1-P6)",
        [
            "Identifikasi masalah, studi literatur, kesenjangan, desain faktorial 2 x 2 x 2",
            "Keputusan terkunci: highway-fast-v0  |  DQN T3 & PPO T2  |  PBRS speed_headway_exp  |  Protokol Optuna",
        ],
        fill=COLOR_CONTAINER_FILL,
        stroke=COLOR_CONTAINER_BORDER,
        title_size=13.0,
        sub_size=10.4,
        line_gap=15.5,
    )

    # Fan-out into two swimlanes
    dqn_cx, ppo_cx = 294.0, 826.0
    el.append(_path([(cx, 108), (cx, 126), (dqn_cx, 126), (dqn_cx, 144)]))
    el.append(_path([(cx, 108), (cx, 126), (ppo_cx, 126), (ppo_cx, 144)]))

    def _draw_lane(x0: float, lane_title: str, fixed_sub: str, conds: list[tuple[str, str, str]], total_label: str) -> None:
        lw = 508.0
        lcx = x0 + lw / 2.0
        el.extend(_container(x0, 146, lw, 534, lane_title))

        # Two strategy boxes side by side
        fix_cx = x0 + 128.0
        opt_cx = x0 + 380.0
        el.append(_path([(lcx, 180), (lcx, 194), (fix_cx, 194), (fix_cx, 208)]))
        el.append(_path([(lcx, 180), (lcx, 194), (opt_cx, 194), (opt_cx, 208)]))

        el.extend(
            _titled_box(
                x0 + 18,
                210,
                220,
                56,
                "Strategi Fixed",
                [fixed_sub],
                fill=COLOR_SUBCONTAINER_FILL,
                title_size=11.6,
                sub_size=9.8,
            )
        )
        el.extend(
            _titled_box(
                x0 + 270,
                210,
                220,
                56,
                "Strategi Optuna (HPO)",
                ["2 studi: 40 trial x 25k (seed 200)"],
                fill=COLOR_SUBCONTAINER_FILL,
                title_size=11.6,
                sub_size=9.8,
            )
        )

        for gx, pair in [(x0 + 18, conds[:2]), (x0 + 270, conds[2:])]:
            g_cx = gx + 110.0
            fork_x = gx + 10.0
            join_x = gx + 210.0
            box_x = gx + 24.0
            box_w = 172.0
            y1, y2 = 296.0, 396.0
            bh = 74.0

            el.append(_path([(g_cx, 266), (g_cx, 280), (fork_x, 280), (fork_x, y2 + bh / 2)], arrow=False))
            el.append(_path([(fork_x, y1 + bh / 2), (box_x - 2, y1 + bh / 2)]))
            el.append(_path([(fork_x, y2 + bh / 2), (box_x - 2, y2 + bh / 2)]))

            for by, (cid, rew, strat) in zip((y1, y2), pair):
                el.extend(
                    _titled_box(
                        box_x,
                        by,
                        box_w,
                        bh,
                        f"{cid}: {rew}",
                        [strat, "20 seed x 100.000 langkah"],
                        title_size=11.6,
                        sub_size=9.6,
                        line_gap=13.5,
                    )
                )

            el.append(_path([(box_x + box_w, y1 + bh / 2), (join_x, y1 + bh / 2)], arrow=False))
            el.append(_path([(box_x + box_w, y2 + bh / 2), (join_x, y2 + bh / 2)], arrow=False))
            el.append(_path([(join_x, y1 + bh / 2), (join_x, 496), (g_cx, 496), (g_cx, 514)]))

        el.extend(
            _titled_box(
                x0 + 18,
                516,
                472,
                84,
                total_label,
                [
                    "4 kondisi independen x 20 seed (1000-1019) x 100.000 langkah",
                    "Evaluasi berkala tiap 10.000 langkah | Checkpoint tiap 25.000 langkah",
                ],
                fill=COLOR_WHITE,
                sw=1.5,
                title_size=11.8,
                sub_size=9.9,
                line_gap=15.0,
            )
        )
        el.append(
            _text(
                lcx,
                628,
                "Seluruh 4 kondisi dijalankan paralel tanpa ketergantungan urutan antar-sel",
                size=9.9,
                style="italic",
                fill=COLOR_MUTED,
            )
        )
        el.append(
            _text(
                lcx,
                650,
                "Wrapper PBRS aktif hanya saat pelatihan kondisi PBRS; nonaktif pada evaluasi",
                size=9.9,
                style="italic",
                fill=COLOR_MUTED,
            )
        )

    _draw_lane(
        40,
        "SWIMLANE 1: ALGORITMA DQN (OFF-POLICY)",
        "Konfigurasi tetap DQN T3 (P2)",
        [
            ("E01", "Original", "DQN | Tanpa Shaping | Fixed"),
            ("E02", "PBRS", "DQN | Wrapper PBRS | Fixed"),
            ("E03", "Original", "DQN | Tanpa Shaping | Optuna"),
            ("E04", "PBRS", "DQN | Wrapper PBRS | Optuna"),
        ],
        "Keluaran Pelatihan DQN: 80 Model Terlatih (E01-E04)",
    )
    _draw_lane(
        572,
        "SWIMLANE 2: ALGORITMA PPO (ON-POLICY)",
        "Konfigurasi tetap PPO T2 (P2)",
        [
            ("E05", "Original", "PPO | Tanpa Shaping | Fixed"),
            ("E06", "PBRS", "PPO | Wrapper PBRS | Fixed"),
            ("E07", "Original", "PPO | Tanpa Shaping | Optuna"),
            ("E08", "PBRS", "PPO | Wrapper PBRS | Optuna"),
        ],
        "Keluaran Pelatihan PPO: 80 Model Terlatih (E05-E08)",
    )

    # Convergence from both swimlanes into shared evaluation & analysis
    el.append(_path([(dqn_cx, 680), (dqn_cx, 702), (cx, 702), (cx, 720)]))
    el.append(_path([(ppo_cx, 680), (ppo_cx, 702), (cx, 702), (cx, 720)]))

    el += _container(40, 722, 1040, 212, "KONVERGENSI EVALUASI AKHIR DAN ANALISIS PERBANDINGAN")
    el += _titled_box(
        64,
        768,
        460,
        84,
        "Evaluasi Akhir Deterministik Tanpa Shaping",
        [
            "160 model (80 DQN + 80 PPO) x 30 episode uji (seed 5000-5029)",
            "Seluruh model dinilai dengan reward asli simulator HighwayEnv",
        ],
        title_size=11.8,
        sub_size=10.1,
        line_gap=15.0,
    )
    el.append(_path([(524, 810), (594, 810)]))
    el += _titled_box(
        596,
        768,
        460,
        84,
        "Analisis Perbandingan Statistik 2 x 2 x 2",
        [
            "Efek utama PBRS, efek utama Optuna, interaksi PBRS x HPO (DiD)",
            "Moderasi DQN vs PPO memakai rerata per seed, IQM, & Bootstrap CI 95%",
        ],
        title_size=11.8,
        sub_size=10.1,
        line_gap=15.0,
    )

    el += _pill(cx, 900, 224, 34, "Kesimpulan dan Selesai", size=12.0)
    el.append(_path([(826, 852), (826, 900), (cx + 114, 900)]))

    return _svg_wrap(w, h, el)


def build_variation_d() -> str:
    """Variation D: Compact Two-Level Experimental Architecture optimized for a single thesis page."""
    w, h = 1120, 790
    cx = w / 2.0
    el: list[str] = []

    # LEVEL 1 (UPPER): Research Preparation & Preliminary Experiments
    el += _container(
        32,
        20,
        1056,
        296,
        "TINGKAT 1: PERSIAPAN PENELITIAN DAN STUDI PENDAHULUAN (PILOT P1-P6)",
    )

    # Left block inside Level 1: Research Preparation
    el += _container(52, 68, 256, 228, "Persiapan Penelitian", fill=COLOR_WHITE, stroke="#64748B", header_size=11.6)
    prep_steps = [
        "1. Identifikasi Masalah",
        "2. Studi Literatur",
        "3. Analisis Kesenjangan",
        "4. Desain Faktorial 2 x 2 x 2",
    ]
    for idx, step in enumerate(prep_steps):
        sy = 112 + idx * 45
        el += _titled_box(68, sy, 224, 30, step, fill=COLOR_CONTAINER_FILL, stroke="#94A3B8", sw=1.1, title_size=10.8, rx=5)
        if idx < len(prep_steps) - 1:
            el.append(_path([(180, sy + 30), (180, sy + 43)], sw=1.2))

    # Arrow Prep -> Pilot P1-P6
    el.append(_path([(308, 182), (344, 182)]))

    # Right block inside Level 1: Pilot P1-P6 compact 3x2 grid
    el += _container(
        346,
        68,
        722,
        228,
        "Studi Pendahuluan Berurutan (Pilot P1-P6, Seed 100-103)",
        fill=COLOR_WHITE,
        stroke="#64748B",
        header_size=11.6,
    )
    p_r1 = [
        ("P1: Baseline Awal", ["DQN & PPO bawaan vs acak"]),
        ("P2: Kalibrasi Fixed", ["Pilih DQN T3 & PPO T2"]),
        ("P3: Wrapper PBRS", ["Uji speed_headway_exp"]),
    ]
    p_r2 = [
        ("P4: Validasi Optuna", ["4 studi mini & pruner"]),
        ("P5: Seleksi Env", ["Pilih highway-fast-v0"]),
        ("P6: Uji Integrasi", ["Validasi 8 kondisi E01-E08"]),
    ]
    pw, ph, pgap = 208, 62, 24
    px0 = 370
    py1, py2 = 116, 210
    for idx, (t, s) in enumerate(p_r1):
        bx = px0 + idx * (pw + pgap)
        el += _titled_box(bx, py1, pw, ph, t, s, fill=COLOR_CONTAINER_FILL, title_size=11.2, sub_size=9.7)
        if idx < 2:
            el.append(_path([(bx + pw, py1 + ph / 2), (bx + pw + pgap - 2, py1 + ph / 2)], sw=1.3))
    # Connector P3 -> P4
    p3_mid = px0 + 2 * (pw + pgap) + pw / 2
    p4_mid = px0 + pw / 2
    el.append(_path([(p3_mid, py1 + ph), (p3_mid, 194), (p4_mid, 194), (p4_mid, py2 - 2)], sw=1.3))
    for idx, (t, s) in enumerate(p_r2):
        bx = px0 + idx * (pw + pgap)
        el += _titled_box(bx, py2, pw, ph, t, s, fill=COLOR_CONTAINER_FILL, title_size=11.2, sub_size=9.7)
        if idx < 2:
            el.append(_path([(bx + pw, py2 + ph / 2), (bx + pw + pgap - 2, py2 + ph / 2)], sw=1.3))

    # Central transition Level 1 -> Level 2
    el.append(_path([(cx, 316), (cx, 370)], sw=1.8))
    el += _badge_label(
        cx,
        342,
        "Penguncian Konfigurasi: highway-fast-v0, DQN T3 & PPO T2, PBRS, dan Optuna",
        w=490,
        h=24,
        size=10.3,
    )

    # LEVEL 2 (LOWER): Main Factorial Experiment, Evaluation, Analysis
    el += _container(
        32,
        374,
        1056,
        396,
        "TINGKAT 2: EKSPERIMEN UTAMA FAKTORIAL 2 x 2 x 2, EVALUASI, DAN ANALISIS",
    )

    # Left wide block: 8-Condition Factorial Matrix (Zero sequential arrows!)
    mx, my, mw, mh = 52, 422, 668, 326
    el += _container(
        mx,
        my,
        mw,
        mh,
        "Matriks Eksperimen Utama: 8 Kondisi Independen Paralel (E01-E08)",
        subtitle="Setiap sel dilatih terpisah pada 20 seed (1000-1019) x 100.000 langkah | Total: 160 model",
        fill=COLOR_WHITE,
        stroke="#64748B",
        header_size=11.6,
        sub_size=9.8,
    )

    # Matrix headers
    col_lbl_x = mx + 18
    col1_x = mx + 162
    col2_x = mx + 414
    cell_w = 236
    el += _titled_box(col_lbl_x, 484, 134, 34, "Algoritma & Reward", fill=COLOR_HEADER_FILL, stroke="#94A3B8", sw=1.1, title_size=10.3, rx=4)
    el += _titled_box(col1_x, 484, cell_w, 34, "Fixed (Setelan P2)", fill=COLOR_HEADER_FILL, stroke="#94A3B8", sw=1.1, title_size=10.6, rx=4)
    el += _titled_box(col2_x, 484, cell_w, 34, "Optuna (40 x 25k, seed 200)", fill=COLOR_HEADER_FILL, stroke="#94A3B8", sw=1.1, title_size=10.6, rx=4)

    matrix_rows = [
        ("DQN | Original", ("E01", "DQN / Original / Fixed"), ("E03", "DQN / Original / Optuna")),
        ("DQN | PBRS", ("E02", "DQN / PBRS / Fixed"), ("E04", "DQN / PBRS / Optuna")),
        ("PPO | Original", ("E05", "PPO / Original / Fixed"), ("E07", "PPO / Original / Optuna")),
        ("PPO | PBRS", ("E06", "PPO / PBRS / Fixed"), ("E08", "PPO / PBRS / Optuna")),
    ]
    row_h = 46
    for r_idx, (rlbl, c1, c2) in enumerate(matrix_rows):
        ry = 526 + r_idx * (row_h + 8)
        el += _titled_box(col_lbl_x, ry, 134, row_h, rlbl, fill=COLOR_SUBCONTAINER_FILL, stroke="#94A3B8", sw=1.1, title_size=10.4, rx=5)
        el += _titled_box(col1_x, ry, cell_w, row_h, c1[0], [c1[1]], fill=COLOR_WHITE, stroke=COLOR_BORDER, sw=1.3, title_size=11.0, sub_size=9.5, line_gap=13.0, rx=5)
        el += _titled_box(col2_x, ry, cell_w, row_h, c2[0], [c2[1]], fill=COLOR_WHITE, stroke=COLOR_BORDER, sw=1.3, title_size=11.0, sub_size=9.5, line_gap=13.0, rx=5)

    # Arrow from entire 8-condition matrix -> top of right column (Evaluasi Akhir Tanpa Shaping)
    el.append(_path([(mx + mw, 469), (760, 469)], sw=1.8))

    # Right convergence column inside Level 2
    rx0, rw = 762, 306
    el += _titled_box(
        rx0,
        422,
        rw,
        94,
        "Evaluasi Akhir Tanpa Shaping",
        [
            "160 model x 30 episode (seed 5000-5029)",
            "Mode deterministik, reward asli saja",
            "Kinerja, keselamatan, efisiensi belajar",
        ],
        fill=COLOR_WHITE,
        sw=1.5,
        title_size=11.6,
        sub_size=9.9,
        line_gap=14.5,
    )
    el.append(_path([(rx0 + rw / 2, 516), (rx0 + rw / 2, 544)]))
    el += _titled_box(
        rx0,
        546,
        rw,
        96,
        "Analisis Perbandingan Statistik",
        [
            "Agregasi per seed (20 seed per kondisi)",
            "Mean, SD, Median, IQR, IQM",
            "Bootstrap CI 95% & interaksi DiD",
        ],
        fill=COLOR_WHITE,
        sw=1.5,
        title_size=11.6,
        sub_size=9.9,
        line_gap=14.5,
    )
    el.append(_path([(rx0 + rw / 2, 642), (rx0 + rw / 2, 670)]))
    el += _titled_box(
        rx0,
        672,
        rw,
        76,
        "Kesimpulan Penelitian",
        [
            "Evaluasi efek PBRS, HPO, interaksi,",
            "dan moderasi DQN vs PPO (Bab V)",
        ],
        fill=COLOR_SUBCONTAINER_FILL,
        stroke=COLOR_INK,
        sw=1.6,
        title_size=11.8,
        sub_size=9.9,
        line_gap=14.5,
    )

    return _svg_wrap(w, h, el)


def _render_png(svg_path: Path, png_path: Path, scale: float = 2.5) -> Path:
    proc = subprocess.run(
        [
            "rsvg-convert",
            "-z",
            str(scale),
            "-b",
            "#FFFFFF",
            "-o",
            str(png_path),
            str(svg_path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"rsvg-convert failed for {svg_path}: {proc.stderr}")
    return png_path


def generate_all_variations(out_dir: Path | None = None) -> list[tuple[Path, Path]]:
    target = (out_dir or (REPO_ROOT / "docs" / "figures" / "variations")).resolve()
    target.mkdir(parents=True, exist_ok=True)
    specs = [
        ("variation_a_research_pipeline", build_variation_a),
        ("variation_b_pilot_decision_pipeline", build_variation_b),
        ("variation_c_swimlane_experimental", build_variation_c),
        ("variation_d_two_level_architecture", build_variation_d),
    ]
    results: list[tuple[Path, Path]] = []
    for stem, builder in specs:
        svg_path = target / f"{stem}.svg"
        png_path = target / f"{stem}.png"
        svg_path.write_text(builder(), encoding="utf-8")
        _render_png(svg_path, png_path)
        results.append((svg_path, png_path))
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate four Chapter III workflow diagram variations.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=REPO_ROOT / "docs" / "figures" / "variations",
        help="Output directory for SVG and PNG files.",
    )
    args = parser.parse_args(argv)
    for svg_p, png_p in generate_all_variations(args.out_dir):
        print(f"Generated: {svg_p} | {png_p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
