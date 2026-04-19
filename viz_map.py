"""
Visual 1: Choropleth map - "Where Pittsburgh's dogs live"
Allegheny County zip codes, shaded by total dog registrations 2007-2026.
Scott's zip (15025) highlighted. City of Pittsburgh (not in dataset) acknowledged.
"""
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from pygris import zctas, counties
from style import apply_style, PALETTE

apply_style()

# --- Load dog license counts by zip ---
dogs = pd.read_csv("dog_licenses_all.csv", low_memory=False)
dogs = dogs.dropna(subset=["OwnerZip"])
dogs["OwnerZip"] = dogs["OwnerZip"].astype(str).str.strip().str[:5]
zip_counts = dogs["OwnerZip"].value_counts().rename_axis("ZCTA5CE20").reset_index(name="dog_count")

# --- Load Allegheny County zip boundaries (2020 ZCTAs) ---
print("Fetching PA ZCTAs + Allegheny County boundary (cached after first fetch)...")
pa_zcta = zctas(state="PA", year=2010, cache=True)
zip_col = "ZCTA5CE10" if "ZCTA5CE10" in pa_zcta.columns else "ZCTA5CE20"
pa_zcta = pa_zcta.rename(columns={zip_col: "ZCTA5CE20"})

# Get Allegheny County boundary (FIPS 42003)
pa_counties = counties(state="PA", year=2010, cache=True)
allegheny = pa_counties[pa_counties["NAME10"] == "Allegheny"]

# Spatially filter: only ZCTAs that intersect Allegheny County
pa_zcta = pa_zcta.to_crs(allegheny.crs)
ac = gpd.sjoin(pa_zcta, allegheny[["geometry"]], predicate="intersects").drop(columns="index_right")
# Merge with dog counts; keep ZCTAs even if no dog data (shown as 0)
ac = ac.merge(zip_counts, on="ZCTA5CE20", how="left")
ac["dog_count"] = ac["dog_count"].fillna(0).astype(int)
print(f"Allegheny County ZCTA polygons: {len(ac)}")

# --- Build the figure ---
fig, ax = plt.subplots(figsize=(11, 11))

# Custom cream -> blue gradient (using our palette so it's consistent)
cmap = LinearSegmentedColormap.from_list(
    "bluefade", ["#F0E6D2", PALETTE["blue"], PALETTE["blue_dk"]], N=256,
)

# Main choropleth - use quantile-like cutoffs for readability
ac.plot(
    column="dog_count",
    cmap=cmap,
    linewidth=0.4,
    edgecolor=PALETTE["bg"],
    ax=ax,
    legend=False,
    missing_kwds={"color": "#ECE4D4", "edgecolor": PALETTE["bg"], "hatch": "///"},
)

# Label Pittsburgh proper (the donut hole) so the reader understands the light center
# City of Pittsburgh city hall coords: ~ -79.998, 40.44 (lon, lat)
# With EPSG:4269 (NAD83) the numbers are the lon/lat directly
pgh_x, pgh_y = -79.998, 40.441
ax.text(pgh_x, pgh_y, "PITTSBURGH",
        ha="center", va="center",
        fontsize=13, fontweight="bold",
        color=PALETTE["ink"],
        zorder=6)
ax.text(pgh_x, pgh_y - 0.018, "(licensed separately)",
        ha="center", va="center",
        fontsize=9, style="italic",
        color=PALETTE["ink_soft"],
        zorder=6)

# Cardinal / region labels with medium-dark gray pill boxes
REGION_BG = "#8B8680"
region_labels = [
    (-80.02, 40.60, "NORTH HILLS"),
    (-80.23, 40.50, "MOON TWP"),
    (-80.05, 40.35, "SOUTH HILLS"),
    (-79.77, 40.48, "EAST SUBURBS"),
]
for rx, ry, label in region_labels:
    ax.text(rx, ry, label,
            ha="center", va="center",
            fontsize=9, color="#FAF5EE", fontweight="bold",
            bbox=dict(facecolor=REGION_BG, edgecolor="none",
                      boxstyle="round,pad=0.35"),
            zorder=6)

# Highlight 15025
scott_zip = ac[ac["ZCTA5CE20"] == "15025"]
if not scott_zip.empty:
    scott_zip.plot(ax=ax, facecolor="none", edgecolor=PALETTE["coral_dk"],
                   linewidth=2.8, zorder=5)
    # Label the zip with a line to its centroid
    cx, cy = scott_zip.geometry.iloc[0].centroid.x, scott_zip.geometry.iloc[0].centroid.y
    ax.annotate(
        "15025",
        xy=(cx, cy),
        xytext=(cx + 0.05, cy - 0.08),
        fontsize=12,
        fontweight="bold",
        color=PALETTE["coral_dk"],
        arrowprops=dict(arrowstyle="-", color=PALETTE["coral_dk"], lw=1.2),
    )
    n_count = int(scott_zip["dog_count"].iloc[0])
    ax.annotate(
        f"~{n_count:,} dogs",
        xy=(cx + 0.05, cy - 0.11),
        fontsize=10,
        color=PALETTE["coral_dk"],
        ha="left",
    )

ax.set_axis_off()

# Custom colorbar / legend (simple scale of 4 swatches)
import numpy as np
qs = np.quantile(ac["dog_count"][ac["dog_count"] > 0], [0.2, 0.4, 0.6, 0.8, 1.0])
swatch_x = 0.08
for i, q in enumerate(qs):
    val = q / qs[-1]
    fig.add_artist(plt.Rectangle(
        (swatch_x + i * 0.04, 0.08), 0.04, 0.025,
        facecolor=cmap(val),
        edgecolor=PALETTE["bg"], lw=0.5,
        transform=fig.transFigure,
    ))
fig.text(swatch_x, 0.065, "Fewer dogs", fontsize=9, color=PALETTE["ink_soft"], ha="left")
fig.text(swatch_x + 5 * 0.04 - 0.005, 0.065, "More dogs",
         fontsize=9, color=PALETTE["ink_soft"], ha="right")

# Title + subtitle
fig.text(0.06, 0.96, "Where Pittsburgh's dogs live",
         fontsize=28, fontweight="bold", color=PALETTE["ink"], ha="left", va="top")
fig.text(0.06, 0.92,
         "Allegheny County zip codes, shaded by total dog registrations 2007-2026",
         fontsize=12, color=PALETTE["ink_soft"], ha="left", va="top", style="italic")

# Caveat about Pittsburgh proper
fig.text(0.06, 0.04,
         "City of Pittsburgh licenses dogs separately and is not included in this dataset",
         fontsize=9, color=PALETTE["ink_soft"], ha="left", style="italic")
fig.text(0.94, 0.04,
         "Source: WPRDC Allegheny County Dog Licenses",
         fontsize=9, color=PALETTE["ink_soft"], ha="right", style="italic")

plt.subplots_adjust(top=0.88, bottom=0.12, left=0.04, right=0.96)
plt.savefig("out_map.png", bbox_inches="tight", pad_inches=0.3)
plt.savefig("out_map.pdf", bbox_inches="tight", pad_inches=0.3)
print("Saved: out_map.png, out_map.pdf")

print(f"\nTop 5 zips by dog count:")
for _, row in ac.sort_values("dog_count", ascending=False).head(5).iterrows():
    print(f"  {row['ZCTA5CE20']}: {row['dog_count']:,}")
print(f"\n15025 count: {int(scott_zip['dog_count'].iloc[0]):,}" if not scott_zip.empty else "15025 not matched")
