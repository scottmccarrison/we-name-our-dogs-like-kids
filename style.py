"""
Design tokens for the data story infographic.
Single source of truth for palette, fonts, and matplotlib styling.
"""
from pathlib import Path
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

FONT_DIR = Path(__file__).parent / "fonts"
for ttf in FONT_DIR.glob("Inter-*.ttf"):
    fm.fontManager.addfont(str(ttf))

PALETTE = {
    "bg":       "#FAF5EE",
    "ink":      "#2B2622",
    "ink_soft": "#6B655F",
    "coral":    "#E87461",
    "coral_dk": "#C95A48",
    "blue":     "#6B8896",
    "blue_dk":  "#4F6B78",
    "neutral":  "#9A918A",
    "accent":   "#D4A574",
    "grid":     "#E8DFD2",
}

def apply_style():
    plt.rcParams.update({
        "font.family":       "Inter",
        "font.weight":       "regular",
        "axes.edgecolor":    PALETTE["ink_soft"],
        "axes.labelcolor":   PALETTE["ink"],
        "axes.linewidth":    0.8,
        "axes.facecolor":    PALETTE["bg"],
        "figure.facecolor":  PALETTE["bg"],
        "savefig.facecolor": PALETTE["bg"],
        "savefig.edgecolor": PALETTE["bg"],
        "text.color":        PALETTE["ink"],
        "xtick.color":       PALETTE["ink_soft"],
        "ytick.color":       PALETTE["ink_soft"],
        "xtick.major.size":  0,
        "ytick.major.size":  0,
        "axes.spines.top":    False,
        "axes.spines.right":  False,
        "axes.spines.left":   False,
        "axes.spines.bottom": False,
        "axes.grid":         False,
        "figure.dpi":        100,
        "savefig.dpi":       200,
        "pdf.fonttype":      42,
    })
