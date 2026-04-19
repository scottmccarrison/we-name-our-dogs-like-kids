"""
Visual 3 (NEW): Time-series line chart - "The share of dogs with baby names rose every year"
Proves the climax paragraph's aggregate trend: % of Pittsburgh dogs with SSA top-200 baby names,
2008-2026. Monotonic rise from 9.2% to 15.6%.
"""
import math
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from style import apply_style, PALETTE

apply_style()

# --- Load + clean dog data ---
dogs = pd.read_csv("dog_licenses_all.csv", low_memory=False)
dogs = dogs.dropna(subset=["DogName"])
dogs["DogName"] = dogs["DogName"].astype(str).str.strip().str.upper()
noise = {"", "NAN", "UNKNOWN", "NONE", "N/A", "NO NAME", "DOG", "PUPPY", "NULL", "NONAME"}
dogs = dogs[~dogs["DogName"].isin(noise)]

# --- Load all SSA years once, compute year-matched top-200 for each dog year ---
ssa_frames = []
for f in sorted(Path("ssa_names").glob("yob*.txt")):
    year = int(f.stem[3:])
    df_s = pd.read_csv(f, names=["name", "sex", "count"])
    df_s["year"] = year
    ssa_frames.append(df_s)
ssa = pd.concat(ssa_frames, ignore_index=True)
ssa["name"] = ssa["name"].str.upper()
ssa_latest_year = ssa["year"].max()

def ssa_top_for_year(y, top_n=200):
    """Get SSA top-N baby names for given year (fall back to latest if beyond)."""
    ref = min(y, ssa_latest_year)
    names = ssa[ssa["year"] == ref].groupby("name")["count"].sum()
    return set(names.sort_values(ascending=False).head(top_n).index)

# --- Compute % per year using year-matched SSA top-200 ---
years = sorted(dogs["Year"].unique())
records = []
for y in years:
    if y < 2008 or y > 2026:
        continue
    year_dogs = dogs[dogs["Year"] == y]
    total = len(year_dogs)
    if total == 0:
        continue
    ssa_top200 = ssa_top_for_year(y, 200)
    matched = year_dogs[year_dogs["DogName"].isin(ssa_top200)].shape[0]
    records.append({"year": int(y), "pct": round(100 * matched / total, 2)})

df = pd.DataFrame(records)
print(df.to_string(index=False))

# --- Plot ---
fig, ax = plt.subplots(figsize=(11, 6))

# Main line
ax.plot(df["year"], df["pct"],
        color=PALETTE["blue_dk"],
        linewidth=3.2, solid_capstyle="round", zorder=4)
# Filled area under
ax.fill_between(df["year"], df["pct"], alpha=0.15, color=PALETTE["blue"], zorder=2)
# Data points
ax.scatter(df["year"], df["pct"], color=PALETTE["blue_dk"], s=30,
           edgecolor=PALETTE["bg"], linewidth=1.5, zorder=5)

# Start and end annotations
start = df.iloc[0]
end = df.iloc[-1]
ax.annotate(f"{start['pct']:.1f}%",
            xy=(start["year"], start["pct"]),
            xytext=(start["year"] - 0.3, start["pct"] - 1.0),
            fontsize=12, fontweight="bold",
            color=PALETTE["blue_dk"],
            ha="right", va="center")
ax.annotate(f"{end['pct']:.1f}%",
            xy=(end["year"], end["pct"]),
            xytext=(end["year"] + 0.3, end["pct"]),
            fontsize=13, fontweight="bold",
            color=PALETTE["blue_dk"],
            ha="left", va="center")

# Axis formatting
ax.set_xlim(df["year"].min() - 0.8, df["year"].max() + 1.8)
ax.set_ylim(0, max(df["pct"]) * 1.25)
ax.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
ax.yaxis.set_major_locator(mtick.MultipleLocator(5))

# Light horizontal gridlines only
ax.yaxis.grid(True, color=PALETTE["grid"], linewidth=0.6, zorder=1)
ax.set_axisbelow(True)

# X-ticks at 4-year intervals
tick_years = [y for y in df["year"] if y % 4 == 0 or y == df["year"].iloc[0] or y == df["year"].iloc[-1]]
ax.set_xticks(tick_years)
ax.tick_params(axis="both", labelsize=10, colors=PALETTE["ink_soft"])

# Remove spines
for spine in ax.spines.values():
    spine.set_visible(False)

# Title + subtitle
fig.text(0.07, 0.95, "Dogs drift toward the baby charts",
         fontsize=26, fontweight="bold", color=PALETTE["ink"], ha="left", va="top")
fig.text(0.07, 0.90,
         "Share of Pittsburgh dogs registered with an SSA top-200 baby name, 2008-2026",
         fontsize=11, color=PALETTE["ink_soft"], ha="left", va="top", style="italic")

# Source
fig.text(0.93, 0.03,
         "Source: WPRDC Allegheny County Dog Licenses, SSA baby names (2020)",
         fontsize=9, color=PALETTE["ink_soft"], ha="right", style="italic")

plt.subplots_adjust(top=0.82, bottom=0.15, left=0.08, right=0.95)
plt.savefig("out_timeseries.png", bbox_inches="tight", pad_inches=0.3)
plt.savefig("out_timeseries.pdf", bbox_inches="tight", pad_inches=0.3)
print("Saved: out_timeseries.png, out_timeseries.pdf")
