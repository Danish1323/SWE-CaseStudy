#!/usr/bin/env python3
"""Generate CaterPro Gantt Chart (SVG) with zero-duration milestones and float visualization."""

import html
import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SVG_PATH = os.path.join(OUT_DIR, "09_gantt_chart_caterpro.svg")

TASKS = [
    ("M0", "Milestone: Project Kickoff", 0, 0, 0, True, "milestone", ""),
    ("A", "A. Requirements Engineering", 0, 5, 0, True, "critical", "—"),
    ("B", "B. Price & Menu Master Data", 5, 13, 0, True, "critical", "A"),
    ("M1", "Milestone: Master Data Ready", 13, 13, 0, True, "milestone", "B"),
    ("C", "C. Quotation Module", 13, 23, 0, True, "critical", "B"),
    ("D", "D. Booking & Capacity Module", 5, 17, 0, True, "critical", "A"),
    ("E", "E. Payment Tracking Module", 17, 23, 0, True, "critical", "D"),
    ("F", "F. Event Checklist Module", 17, 22, 1, False, "noncritical", "D"),
    ("M2", "Milestone: Core Dev Complete", 23, 23, 0, True, "milestone", "C,E,F"),
    ("G", "G. System & UAT Testing", 23, 29, 0, True, "critical", "C,E,F"),
    ("M3", "Milestone: Testing Sign-Off", 29, 29, 0, True, "milestone", "G"),
    ("H", "H. Staff Training", 29, 32, 0, True, "critical", "G"),
    ("M4", "Milestone: System Live (Rel 1)", 32, 32, 0, True, "milestone", "H"),
]

LEFT_LABEL_W = 290
INFO_COLS_W = 185
CHART_LEFT = LEFT_LABEL_W + INFO_COLS_W
DAY_W = 22
MAX_DAYS = 34
CHART_W = MAX_DAYS * DAY_W
RIGHT_PAD = 40
TOTAL_W = CHART_LEFT + CHART_W + RIGHT_PAD

HEADER_H = 95
ROW_H = 34
FOOTER_H = 95
TOTAL_H = HEADER_H + len(TASKS) * ROW_H + FOOTER_H

lines = []
lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{TOTAL_W}" height="{TOTAL_H}" viewBox="0 0 {TOTAL_W} {TOTAL_H}" font-family="Helvetica, Arial, sans-serif">')
lines.append(f'<rect width="{TOTAL_W}" height="{TOTAL_H}" fill="#FFFFFF"/>')

# Title banner
lines.append(f'<text x="{TOTAL_W/2}" y="28" text-anchor="middle" font-size="17" font-weight="bold" fill="#0F172A">CaterPro — Project Gantt Chart (CPM Baseline: 32 Working Days)</text>')
lines.append(f'<text x="{TOTAL_W/2}" y="48" text-anchor="middle" font-size="11.5" fill="#475569">Dual Critical Paths: A→B→C→G→H &amp; A→D→E→G→H (32d) | Non-Critical: F (1d Total Float) | Release 2 Customer Portal (+25d Deferred per DEC-02)</text>')

# Column Headers
y_hdr = 64
lines.append(f'<rect x="16" y="{y_hdr}" width="{TOTAL_W - 32}" height="28" fill="#1E293B" rx="4"/>')
lines.append(f'<text x="26" y="{y_hdr + 18}" font-size="11" font-weight="bold" fill="#FFFFFF">WBS / Activity &amp; Milestones</text>')
lines.append(f'<text x="{LEFT_LABEL_W + 10}" y="{y_hdr + 18}" font-size="11" font-weight="bold" fill="#FFFFFF">Dur</text>')
lines.append(f'<text x="{LEFT_LABEL_W + 52}" y="{y_hdr + 18}" font-size="11" font-weight="bold" fill="#FFFFFF">ES–EF</text>')
lines.append(f'<text x="{LEFT_LABEL_W + 110}" y="{y_hdr + 18}" font-size="11" font-weight="bold" fill="#FFFFFF">Float</text>')

# Day scale labels (every 2 days + week markers)
for d in range(0, MAX_DAYS + 1):
    x = CHART_LEFT + d * DAY_W
    if d % 5 == 0 and d <= 30:
        wk = (d // 5) + 1
        lines.append(f'<text x="{x + 3}" y="{y_hdr + 12}" font-size="9.5" font-weight="bold" fill="#93C5FD">W{wk}</text>')
    if d % 2 == 0 and d <= 32:
        lines.append(f'<text x="{x}" y="{y_hdr + 23}" text-anchor="middle" font-size="9" fill="#E2E8F0">D{d}</text>')

# Grid lines
grid_top = HEADER_H
grid_bottom = HEADER_H + len(TASKS) * ROW_H
for d in range(0, MAX_DAYS + 1):
    x = CHART_LEFT + d * DAY_W
    stroke = "#CBD5E1" if d % 5 == 0 else "#F1F5F9"
    sw = "1.2" if d % 5 == 0 else "0.8"
    lines.append(f'<line x1="{x}" y1="{grid_top}" x2="{x}" y2="{grid_bottom}" stroke="{stroke}" stroke-width="{sw}"/>')

# Rows
for idx, (tid, label, es, ef, flt, is_crit, kind, pred) in enumerate(TASKS):
    y = HEADER_H + idx * ROW_H
    row_bg = "#FFFBEB" if kind == "milestone" else ("#FFFFFF" if idx % 2 == 0 else "#F8FAFC")
    lines.append(f'<rect x="16" y="{y}" width="{TOTAL_W - 32}" height="{ROW_H}" fill="{row_bg}"/>')
    lines.append(f'<line x1="16" y1="{y + ROW_H}" x2="{TOTAL_W - 16}" y2="{y + ROW_H}" stroke="#E2E8F0" stroke-width="0.8"/>')

    txt_color = "#92400E" if kind == "milestone" else ("#991B1B" if is_crit else "#1E40AF")
    fw = "bold" if (kind == "milestone" or is_crit) else "normal"
    lines.append(f'<text x="26" y="{y + 21}" font-size="11" font-weight="{fw}" fill="{txt_color}">{html.escape(label)}</text>')

    dur = ef - es
    dur_str = "0d" if kind == "milestone" else f"{dur}d"
    es_ef_str = f"D{es}" if kind == "milestone" else f"D{es}–D{ef}"
    flt_str = "0d" if is_crit else f"{flt}d"
    lines.append(f'<text x="{LEFT_LABEL_W + 10}" y="{y + 21}" font-size="10.5" fill="#334155">{dur_str}</text>')
    lines.append(f'<text x="{LEFT_LABEL_W + 52}" y="{y + 21}" font-size="10.5" fill="#334155">{es_ef_str}</text>')
    lines.append(f'<text x="{LEFT_LABEL_W + 110}" y="{y + 21}" font-size="10.5" font-weight="{fw}" fill="{txt_color}">{flt_str}</text>')

    if kind == "milestone":
        cx = CHART_LEFT + es * DAY_W
        cy = y + ROW_H / 2
        r = 7
        m_color = "#166534" if tid == "M4" else ("#D97706" if tid == "M1" else "#334155")
        pts = f"{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}"
        lines.append(f'<polygon points="{pts}" fill="{m_color}" stroke="#0F172A" stroke-width="1"/>')
        lines.append(f'<text x="{cx + 12}" y="{cy + 4}" font-size="9.5" font-weight="bold" fill="{m_color}">◆ Day {es}</text>')
    else:
        bx = CHART_LEFT + es * DAY_W
        bw = dur * DAY_W
        by = y + 7
        bh = ROW_H - 14
        fill = "#DC2626" if is_crit else "#2563EB"
        stroke = "#991B1B" if is_crit else "#1E40AF"
        lines.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        lines.append(f'<text x="{bx + bw/2}" y="{by + 13.5}" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#FFFFFF">{tid} ({dur}d)</text>')
        if flt > 0:
            fx = bx + bw
            fw_px = flt * DAY_W
            lines.append(f'<rect x="{fx}" y="{by + 4}" width="{fw_px}" height="{bh - 8}" fill="#93C5FD" stroke="#2563EB" stroke-dasharray="3,2" stroke-width="1"/>')
            lines.append(f'<text x="{fx + fw_px + 6}" y="{by + 13.5}" font-size="9.5" fill="#1D4ED8">+{flt}d float</text>')

# Legend & Notes footer
fy = grid_bottom + 18
lines.append(f'<rect x="16" y="{fy}" width="{TOTAL_W - 32}" height="62" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>')
lines.append(f'<rect x="32" y="{fy + 14}" width="18" height="12" rx="2" fill="#DC2626"/>')
lines.append(f'<text x="56" y="{fy + 24}" font-size="10.5" fill="#0F172A">Critical Activity (Total Float = 0d)</text>')

lines.append(f'<rect x="275" y="{fy + 14}" width="18" height="12" rx="2" fill="#2563EB"/>')
lines.append(f'<text x="299" y="{fy + 24}" font-size="10.5" fill="#0F172A">Non-Critical Activity (F: 5d)</text>')

lines.append(f'<rect x="495" y="{fy + 16}" width="18" height="8" fill="#93C5FD" stroke="#2563EB" stroke-dasharray="3,2"/>')
lines.append(f'<text x="519" y="{fy + 24}" font-size="10.5" fill="#0F172A">Total Float Window (+1d on F)</text>')

lines.append(f'<polygon points="738,{fy+13} 745,{fy+20} 738,{fy+27} 731,{fy+20}" fill="#D97706" stroke="#0F172A"/>')
lines.append(f'<text x="752" y="{fy + 24}" font-size="10.5" fill="#0F172A">Zero-Duration Milestone (M0–M4)</text>')

lines.append(f'<text x="32" y="{fy + 47}" font-size="10" fill="#475569">Note: Scale assumes 5-day working weeks (ASM-01). Parallel developers handle Branch 1 (B→C) and Branch 2 (D→E/F) concurrently (ASM-09). Customer Portal (+25 dev days) is deferred to Release 2 (DEC-02).</text>')

lines.append('</svg>')

with open(SVG_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Wrote:", SVG_PATH)
