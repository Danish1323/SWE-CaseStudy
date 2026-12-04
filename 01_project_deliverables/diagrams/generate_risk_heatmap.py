#!/usr/bin/env python3
"""Generate CaterPro 5x5 Risk Probability-Impact Heatmap (SVG)."""

import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SVG_PATH = os.path.join(OUT_DIR, "10_risk_pi_heatmap.svg")

# Risks: (ID, Short Label, Prob 1..5, Impact 1..5)
RISKS = [
    ("R-01", "Master-Data Delays", 4, 5),      # 20 (Rank 1 - Critical)
    ("R-02", "Staff Resistance", 4, 4),        # 16 (Rank 2 - High)
    ("R-03", "Capacity Logic / Concurrency Defect", 3, 5), # 15 (Rank 3 - High)
    ("R-04", "Incorrect Initial Price Data", 3, 4), # 12 (Rank 4 - Medium-High)
    ("R-05", "Scope Creep (Portal Pressure)", 3, 4),# 12 (Rank 4 - Medium-High)
    ("R-06", "Testing Compression / Delays", 3, 4), # 12 (Rank 4 - Medium-High)
    ("R-07", "Incomplete Capacity Requirements", 2, 5), # 10 (Rank 7 - Medium)
    ("R-08", "Data Integrity / Migration Error", 2, 4), # 8 (Rank 8 - Medium)
    ("R-09", "Staff Training Gaps", 3, 3),     # 9 (Rank 9 - Medium)
    ("R-10", "Infrastructure / Network Downtime", 2, 3), # 6 (Rank 10 - Low)
]

W, H = 860, 560
GRID_X, GRID_Y = 135, 95
CELL_W, CELL_H = 115, 76

def cell_color(p, i):
    score = p * i
    if score >= 15:
        return "#FCA5A5", "#991B1B"  # Red (Critical/High)
    elif score >= 10:
        return "#FDE68A", "#92400E"  # Amber (Medium-High)
    elif score >= 5:
        return "#FEF9C3", "#854D0E"  # Yellow (Medium)
    else:
        return "#DCFCE7", "#166534"  # Green (Low)

lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">']
lines.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
lines.append(f'<text x="{W/2}" y="30" text-anchor="middle" font-size="17" font-weight="bold" fill="#0F172A">CaterPro — 5×5 Probability–Impact Risk Matrix</text>')
lines.append(f'<text x="{W/2}" y="50" text-anchor="middle" font-size="11.5" fill="#475569">Exposure = Probability (1–5) × Impact (1–5) [Day 29 Convention] | Top-3 RMMM Targets: R-01 (20), R-02 (16), R-03 (15)</text>')

prob_labels = ["5: Very High", "4: High", "3: Medium", "2: Low", "1: Very Low"]
imp_labels = ["1: Negligible", "2: Minor", "3: Moderate", "4: Major", "5: Catastrophic"]

# Axis Titles
lines.append(f'<text x="{GRID_X + 2.5*CELL_W}" y="{GRID_Y + 5*CELL_H + 55}" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E293B">Impact Score (1–5) →</text>')
lines.append(f'<text x="30" y="{GRID_Y + 2.5*CELL_H}" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E293B" transform="rotate(-90 30 {GRID_Y + 2.5*CELL_H})">Probability Score (1–5) →</text>')

# Group risks per cell
cell_map = {}
for rid, rname, p, i in RISKS:
    cell_map.setdefault((p, i), []).append(f"{rid} ({p*i})")

for row_idx, p in enumerate([5, 4, 3, 2, 1]):
    cy = GRID_Y + row_idx * CELL_H
    lines.append(f'<text x="{GRID_X - 10}" y="{cy + CELL_H/2 + 4}" text-anchor="end" font-size="11" font-weight="bold" fill="#334155">{prob_labels[row_idx]}</text>')
    for col_idx, i in enumerate([1, 2, 3, 4, 5]):
        cx = GRID_X + col_idx * CELL_W
        bg, fg = cell_color(p, i)
        lines.append(f'<rect x="{cx}" y="{cy}" width="{CELL_W}" height="{CELL_H}" fill="{bg}" stroke="#FFFFFF" stroke-width="2"/>')
        lines.append(f'<text x="{cx + CELL_W - 6}" y="{cy + 14}" text-anchor="end" font-size="9.5" fill="{fg}" opacity="0.75">{p*i}</text>')
        items = cell_map.get((p, i), [])
        for k, txt in enumerate(items):
            ty = cy + 28 + k * 15
            lines.append(f'<rect x="{cx + 8}" y="{ty - 11}" width="{CELL_W - 16}" height="14" rx="3" fill="#FFFFFF" opacity="0.88"/>')
            lines.append(f'<text x="{cx + CELL_W/2}" y="{ty}" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">{txt}</text>')

for col_idx, lbl in enumerate(imp_labels):
    cx = GRID_X + col_idx * CELL_W
    lines.append(f'<text x="{cx + CELL_W/2}" y="{GRID_Y + 5*CELL_H + 22}" text-anchor="middle" font-size="11" font-weight="bold" fill="#334155">{lbl}</text>')

# Legend box on right
lx = GRID_X + 5 * CELL_W + 20
ly = GRID_Y
lines.append(f'<rect x="{lx}" y="{ly}" width="120" height="190" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>')
lines.append(f'<text x="{lx + 10}" y="{ly + 20}" font-size="11" font-weight="bold" fill="#0F172A">Exposure Bands</text>')
bands = [("#FCA5A5", "15–25: Critical/High"), ("#FDE68A", "10–14: Med-High"), ("#FEF9C3", "5–9: Medium"), ("#DCFCE7", "1–4: Low")]
for b_idx, (c, txt) in enumerate(bands):
    by = ly + 36 + b_idx * 34
    lines.append(f'<rect x="{lx + 10}" y="{by}" width="16" height="16" fill="{c}" stroke="#64748B" rx="2"/>')
    lines.append(f'<text x="{lx + 32}" y="{by + 12}" font-size="9.5" fill="#334155">{txt}</text>')

lines.append('</svg>')
with open(SVG_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Wrote:", SVG_PATH)
