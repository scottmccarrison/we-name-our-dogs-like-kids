# We Name Our Dogs Like Kids

A data story about the convergence of Pittsburgh dog names and American baby names, built from 1.7 million Allegheny County dog license registrations (2007-2026).

Final deliverable for *The Art of Data Visualization*, University of Pittsburgh Master of Data Science program.

**Read the story:** open `index.html` in a browser.

## The argument

Over the past 18 years, Pittsburgh dog names have drifted from classic "dog names" (Buddy, Shadow, Lucky) toward names that dominate the SSA top baby-name charts (Luna, Cooper, Charlie). The shift parallels broader cultural signals: pet industry spending tripled, pet insurance enrollment grew 20 percent a year, birth rates fell, and the median age of a first-time mother rose. The piece reads the data as generational adaptation, not failure.

## What's here

| File | Role |
|---|---|
| `index.html` | Final single-page data story (HTML + CSS) |
| `04_narrative.md` | Locked 435-word narrative (four paragraphs) |
| `00_narrative.md` | Design spine - thesis, visuals, course principles checklist |
| `style.py` | Matplotlib design tokens (palette, fonts, rcParams) |
| `viz_map.py` | Visual 1: Allegheny County zip choropleth |
| `viz_slope.py` | Visual 2: Slope chart of climbers and fallers |
| `viz_timeseries.py` | Visual 3: Aggregate baby-name share over time |
| `viz_wordcloud.py` | Visual 4: Top 100 dog names, colored by baby-name status |
| `pull_data.py` | Fetches dog license dataset from WPRDC API |
| `out_*.png/pdf` | Rendered visuals |

## Reproducing the analysis

### 1. Dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas numpy matplotlib wordcloud geopandas pygris
```

### 2. Data

**Dog licenses** - regenerate with:
```bash
python pull_data.py
```
Writes `dog_licenses_all.csv` (~160 MB) from the Western Pennsylvania Regional Data Center's datastore API.

**SSA baby names** - download the national-data file from the Social Security Administration:
```
https://www.ssa.gov/oact/babynames/names.zip
```
Unzip into `ssa_names/` so the `yob*.txt` files sit there directly.

**Inter font (for matplotlib)** - download from the Inter release and drop the TTFs into `fonts/`:
```
https://github.com/rsms/inter/releases
```

### 3. Render the visuals

```bash
python viz_slope.py
python viz_wordcloud.py
python viz_map.py
python viz_timeseries.py
```

### 4. View the story

Open `index.html` in a browser. For a local server:
```bash
python -m http.server 8000
# then visit http://localhost:8000
```

### 5. Export as PDF

Use the browser's Print dialog → Save as PDF. The `@media print` block in `index.html` produces a clean letter-paper output.

## Sources

- **Dog licenses**: Western Pennsylvania Regional Data Center (WPRDC), *Allegheny County Treasurer Dog Licenses 2007-2026*
- **Baby names**: US Social Security Administration, `yob*.txt`
- **Pet industry spending**: American Pet Products Association (APPA), *National Pet Owners Survey* / 2025 State of the Industry Report
- **Pet insurance**: North American Pet Health Insurance Association (NAPHIA), 2025 State of the Industry Report
- **Birth rate and age of first-time mother**: CDC National Center for Health Statistics, *Vital Statistics*

## Author

Scott McCarrison  
University of Pittsburgh, Master of Data Science
