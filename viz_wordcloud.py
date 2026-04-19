"""
Visual 2: Word cloud - "What we name our dogs"
Single cloud of top 100 dog names (2023-2025), sized by frequency.
Coral = name also appears in SSA top 500 baby names (2020).
Blue-gray = name is not in the baby top 500.
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from wordcloud import WordCloud
from style import apply_style, PALETTE

apply_style()

# --- Dog names: top 100 in 2023-2025 window ---
dogs = pd.read_csv("dog_licenses_all.csv", low_memory=False)
dogs = dogs.dropna(subset=["DogName"])
dogs["DogName"] = dogs["DogName"].astype(str).str.strip().str.upper()
noise = {"", "NAN", "UNKNOWN", "NONE", "N/A", "NO NAME", "DOG", "PUPPY", "NULL", "NONAME"}
dogs = dogs[~dogs["DogName"].isin(noise)]
recent = dogs[(dogs["Year"] >= 2023) & (dogs["Year"] <= 2025)]
top_dogs = recent["DogName"].value_counts().head(100)

# --- Baby names: SSA 2020 top 500, combined M + F ---
ssa = pd.read_csv("ssa_names/yob2020.txt", names=["name", "sex", "count"])
ssa["name"] = ssa["name"].str.upper()
ssa_top500 = set(ssa.groupby("name")["count"].sum().sort_values(ascending=False).head(500).index)

# Intersection: dog names that are also baby names
shared = set(top_dogs.index) & ssa_top500
print(f"Dog top 100: {len(top_dogs)}")
print(f"SSA top 500 babies: {len(ssa_top500)}")
print(f"Dog names also in baby top 500: {len(shared)}")

def color_func(word, font_size, position, orientation, random_state=None, **kwargs):
    if word in shared:
        return PALETTE["blue_dk"]
    return PALETTE["coral_dk"]

font_path = str(Path("fonts") / "Inter-Bold.ttf")

wc = WordCloud(
    width=1800,
    height=1200,
    background_color=PALETTE["bg"],
    font_path=font_path,
    color_func=color_func,
    prefer_horizontal=1.0,
    relative_scaling=0.55,
    min_font_size=14,
    max_font_size=200,
    margin=6,
    random_state=42,
)
wc.generate_from_frequencies(top_dogs.to_dict())

fig, ax = plt.subplots(figsize=(12, 9))
ax.imshow(wc.to_array(), interpolation="bilinear")
ax.axis("off")

fig.text(0.06, 0.97, "What we name our dogs",
         fontsize=30, fontweight="bold", color=PALETTE["ink"], ha="left", va="top")
fig.text(0.06, 0.925,
         f"Pittsburgh's top 100 dog names, 2023-2025. "
         f"{len(shared)} of them are also top 500 human baby names.",
         fontsize=13, color=PALETTE["ink_soft"], ha="left", va="top", style="italic")

fig.text(0.06, 0.04, f"ALSO A TOP 500 BABY NAME  ({len(shared)} of 100)",
         fontsize=10, color=PALETTE["blue_dk"], fontweight="bold", ha="left")
fig.text(0.06, 0.02, "NOT A TOP 500 BABY NAME",
         fontsize=10, color=PALETTE["coral_dk"], fontweight="bold", ha="left")
fig.text(0.94, 0.02,
         "Source: WPRDC Allegheny County Dog Licenses, SSA baby names (2020)",
         fontsize=9, color=PALETTE["ink_soft"], ha="right", style="italic")

plt.subplots_adjust(top=0.88, bottom=0.08, left=0.05, right=0.95)
plt.savefig("out_wordcloud.png", bbox_inches="tight", pad_inches=0.3)
plt.savefig("out_wordcloud.pdf", bbox_inches="tight", pad_inches=0.3)
print("Saved: out_wordcloud.png, out_wordcloud.pdf")

# Quick sanity list
print("\nTop 10 dogs and whether they're also baby names:")
for name, count in top_dogs.head(10).items():
    flag = "baby" if name in shared else "not baby"
    print(f"  {name:12s} {count:6,}  [{flag}]")
