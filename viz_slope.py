"""
Visual 3: Slope chart - "Pittsburgh's steepest climbers and fallers"
"""
import math
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from style import apply_style, PALETTE

apply_style()

# (name, rank_2008_10, rank_2023_25, category)
NAMES = [
    ("LUNA",    247, 4,   "climber"),
    ("COOPER",  49,  9,   "climber"),
    ("CHARLIE", 23,  6,   "climber"),
    ("TUCKER",  44,  18,  "climber"),
    ("SHADOW",  13,  55,  "faller"),
    ("JAKE",    10,  59,  "faller"),
    ("LUCKY",   16,  75,  "faller"),
    ("CODY",    19,  90,  "faller"),
]

COLORS = {
    "climber": PALETTE["blue"],
    "faller":  PALETTE["coral"],
}

def stagger_log(y_values, min_log_gap):
    """
    Stagger label positions in log-space so visual gaps are uniform on log-scaled axis.
    """
    log_vals = [math.log10(v) for v in y_values]
    indexed = sorted(enumerate(log_vals), key=lambda t: t[1])
    adjusted = [None] * len(y_values)
    prev = None
    for idx, v in indexed:
        adjusted[idx] = v if prev is None or v - prev >= min_log_gap else prev + min_log_gap
        prev = adjusted[idx]
    return [10 ** v for v in adjusted]

fig, ax = plt.subplots(figsize=(9, 10))

x_left, x_right = 0.0, 1.0
LABEL_GAP_LEFT = 0.04
LABEL_GAP_RIGHT = 0.04

# Compute label y-positions, staggered in log space for uniform visual spacing
MIN_LOG_GAP = 0.13
y_early = [n[1] for n in NAMES]
y_late  = [n[2] for n in NAMES]
y_early_label = stagger_log(y_early, MIN_LOG_GAP)
y_late_label  = stagger_log(y_late, MIN_LOG_GAP)

for i, (name, r_early, r_late, cat) in enumerate(NAMES):
    color = COLORS[cat]
    lw = 3.2 if name == "LUNA" else 2.0
    alpha = 1.0 if cat == "climber" else 0.78

    # Slope line
    ax.plot([x_left, x_right], [r_early, r_late],
            color=color, linewidth=lw, alpha=alpha,
            solid_capstyle="round", zorder=3)
    # Endpoint dots
    ax.scatter([x_left, x_right], [r_early, r_late],
               color=color, s=55, zorder=4,
               edgecolor=PALETTE["bg"], linewidth=2)

    # Connector lines from data point to label (if label was repositioned)
    le_y = y_early_label[i]
    la_y = y_late_label[i]
    if abs(le_y - r_early) > 0.5:
        ax.plot([x_left - 0.005, x_left - LABEL_GAP_LEFT + 0.01], [r_early, le_y],
                color=PALETTE["ink_soft"], linewidth=0.6, alpha=0.5, zorder=2)
    if abs(la_y - r_late) > 0.5:
        ax.plot([x_right + 0.005, x_right + LABEL_GAP_RIGHT - 0.01], [r_late, la_y],
                color=PALETTE["ink_soft"], linewidth=0.6, alpha=0.5, zorder=2)

    weight = "bold" if name == "LUNA" else "semibold"
    size = 12 if name == "LUNA" else 11
    # Left label
    ax.text(x_left - LABEL_GAP_LEFT, le_y, f"#{r_early}  {name}",
            ha="right", va="center", fontsize=size,
            color=PALETTE["ink"], fontweight=weight)
    # Right label
    ax.text(x_right + LABEL_GAP_RIGHT, la_y, f"{name}  #{r_late}",
            ha="left", va="center", fontsize=size,
            color=PALETTE["ink"], fontweight=weight)

# Log scale on y-axis compresses the 100-250 range so Luna is not overwhelmingly extreme
ax.set_yscale('log')
ax.invert_yaxis()
ax.set_ylim(310, 2.5)
ax.set_xlim(-0.45, 1.45)

# Column headers
ax.text(x_left, 2.75, "2008-2010", ha="center", va="center",
        fontsize=12, color=PALETTE["ink_soft"], fontweight="bold")
ax.text(x_right, 2.75, "2023-2025", ha="center", va="center",
        fontsize=12, color=PALETTE["ink_soft"], fontweight="bold")


# Title + subtitle
fig.text(0.08, 0.965, "Pittsburgh's steepest",
         fontsize=28, fontweight="bold", color=PALETTE["ink"], ha="left", va="top")
fig.text(0.08, 0.925, "climbers and fallers",
         fontsize=28, fontweight="bold", color=PALETTE["ink"], ha="left", va="top")
fig.text(0.08, 0.885, "Dog name ranks, early vs late window",
         fontsize=12, color=PALETTE["ink_soft"], ha="left", va="top", style="italic")

# Legend / color key
fig.text(0.08, 0.04, "CLIMBERS  (also top 500 baby names)",
         fontsize=10, color=PALETTE["blue_dk"], fontweight="bold", ha="left")
fig.text(0.08, 0.02, "FALLERS   (classic dog names)",
         fontsize=10, color=PALETTE["coral_dk"], fontweight="bold", ha="left")

# Source caption
fig.text(0.92, 0.015,
         "Source: WPRDC Allegheny County Dog Licenses",
         fontsize=9, color=PALETTE["ink_soft"], ha="right", style="italic")

ax.set_xticks([])
ax.set_yticks([])
ax.yaxis.set_minor_locator(mtick.NullLocator())
ax.xaxis.set_minor_locator(mtick.NullLocator())

plt.subplots_adjust(top=0.86, bottom=0.1, left=0.1, right=0.9)

plt.savefig("out_slope.png", bbox_inches="tight", pad_inches=0.5)
plt.savefig("out_slope.pdf", bbox_inches="tight", pad_inches=0.5)
print("Saved: out_slope.png, out_slope.pdf")
