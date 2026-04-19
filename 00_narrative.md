# Data Story: Pittsburgh's Dog Names

*Spine document. Everything downstream (analysis, visuals, final infographic) is designed against this. Updated as we learn.*

## Assignment Requirements (self-check)

- [ ] **Title** - options below, lock later
- [ ] **Narrative (500 words)** - outline below, full draft after analysis
- [ ] **3 different visual elements** - map, word cloud, time chart (3 distinct visual languages)
- [ ] **Main takeaway** - stated explicitly on the infographic
- [ ] **Promotes a change** - change in *interpretation*, not policy: "read adaptation, not failure"
- [ ] **Single primary dataset** - Allegheny County dog licenses. SSA baby names = reference context, not a second analyzed dataset. External stats (birth rate, age of first mother) = narrative citations only.

## Thesis

We are naming our dogs like we name our children. In Allegheny County dog-license data, the top dog names have steadily shifted from classic "dad-for-dog" names (Buddy, Shadow, Jake) toward names that dominate the SSA baby-name charts (Luna, Charlie, Cooper). The share of dogs registered with SSA top-1000 baby names rose monotonically from 30.7% in 2008 to 38.4% in 2026. The naming shift is small in any one year but unmistakable across nearly two decades - and it runs alongside a generation's shift away from traditional family formation.

## Main Takeaway (the change to promote)

> *What we name things tells us what they are to us. Pittsburgh's dogs carry the names of the children a generation is having later, fewer, or not at all. When you hear someone called a "dog mom," don't laugh - read the data. The change I want is simple: take the signal seriously.*

## Audience

- **Primary**: Coursera instructor + peer reviewers (grading)
- **Secondary**: casual web reader if hosted on mccarrison.me

## Title (locked)

**"We Name Our Dogs Like Kids"**

Short, direct, relatable. Immediately interesting; most readers know someone this applies to (or they are that someone).

## Visual 1: MAP - "Where 1.7 Million Pittsburgh Dogs Live"

- **Purpose**: Geographic anchor. Establishes scale and the personal hook.
- **Form**: Allegheny County choropleth by zip code, shaded by total dog registrations 2007-2026.
- **Annotations**:
  - Scott's zip (15025) highlighted: "Rank 22 of 528, nearly 30,000 registrations" - exact framing TBD (lean understated since rank 22 is honest but less dramatic than "sixth most")
  - Caveat in small text: "City of Pittsburgh licenses separately and is not included."
- **Principles applied**:
  - **Truthful** (Cairo #1): acknowledge the City of Pittsburgh gap
  - **Functional** (Cairo #2): single job - establish scale + geography
  - **Beautiful** (Cairo #3): single-hue gradient, generous whitespace
- **Data source**: `dog_licenses_all.csv`, group by `OwnerZip`

## Visual 2: WORD CLOUD - "What We Name Our Dogs"

- **Purpose**: The observation made visible. Whimsy + the overlap revealed at a glance.
- **Form**: Single word cloud of the top 100 dog names (2020-2026 combined), sized by registration count.
- **Color coding** (2 colors + subtle neutral):
  - **Warm coral** - names that appear in SSA top-500 baby names (2020)
  - **Cool blue-gray** - classic dog names (not in SSA top-500)
  - (Optional third tint for names outside top-500 but rising fast, if we need it - probably skip to keep it clean)
- **The point**: Most of the biggest words are coral - the "baby name takeover" is visible at a glance.
- **Principles applied**:
  - **Insightful** (Cairo #4): non-obvious comparison made obvious
  - **Beautiful** (Cairo #3): typography *is* the visual
  - **Chartjunk watch** (Tufte): no decorative borders, drop shadows, rotated text for no reason
- **Data source**: Top 100 names from `dog_licenses_all.csv` (2020-2026) + SSA top 500 from `ssa_names/yob2020.txt`

## Visual 3: SLOPE CHART - "Pittsburgh's steepest climbers and fallers"

- **Purpose**: The climax. Shows the shift as dramatic rank movements of named individuals, not an abstract percentage.
- **Form**: Two-column slope chart. Left column = ranks 2008-2010, right column = ranks 2023-2025. Lines connect the same name across columns.
- **Cast (8 names)**:

  **Climbers (coral, "baby name")**
  - LUNA: #247 → **#4** (+243 ranks - the hero line)
  - COOPER: #49 → #9 (+40)
  - CHARLIE: #23 → #6 (+17)
  - TUCKER: #44 → #18 (+26)

  **Fallers (blue-gray, "classic dog name")**
  - LUCKY: #16 → #75
  - SHADOW: #13 → #55
  - JAKE: #10 → #59
  - CODY: #19 → #90

  **Anchor (neutral)**
  - BUDDY: **#1** → #8 - still here, just no longer dominant

- **Annotations** (sparse):
  - Bold callout on LUNA's line: "+243 ranks"
  - Small end-label on BUDDY: "2008's #1, still in the top 10"
  - Header: "Share of dogs named with SSA top-200 baby names: **9.2% → 15.6%** (nearly doubled, 2008-2026)" - the "nearly doubled" editorial headline sits above the chart

- **Principles applied**:
  - **Truthful** (Cairo #1): exact ranks, no rounding; headline "nearly doubled" is accurate (+70% relative)
  - **Functional** (Cairo #2): dramatic rank movements carry the argument visually
  - **Beautiful** (Cairo #3): two-color coding (coral vs blue-gray), neutral anchor, no extra gridlines
  - **Insightful** (Cairo #4): Luna's 243-rank climb is the kind of non-obvious visual punch the infographic needs
  - **Data-ink ratio** (Tufte): slope chart is inherently high data-ink; ranks are the only thing on screen

- **Data source**: Computed from `dog_licenses_all.csv` (early = 2008-2010 3-year window; late = 2023-2025 3-year window) + SSA top-500 baby names from `yob2020.txt`

## Narrative (500 words) - Outline

*Word counts approximate; will tighten in final draft after analysis confirms exact numbers.*

**Hook (~75 words)** - Personal opening. Millennial. My zip (15025) is 6th most-registered. The dogs my neighbors are getting have names like the kids we're not.

**Setup (~125 words)** - What the data shows. In 2008 the #1 dog name was BUDDY (still there in 2024 - now 8th). Around it: Max, Bailey, Molly, Jake, Shadow, Lucky, Cody - classic "dog names." By 2024, Luna had climbed from outside the top 200 to 4th. Cooper, Charlie, Sophie, Tucker, Zoey entered the top 20 - all SSA top-500 baby names. Shadow, Lucky, Jake, Cody, Toby dropped out entirely. The old names didn't die - they just had to make room.

**Climax (~125 words)** - The shift isn't anecdote. Share of Pittsburgh dogs with SSA top-200 baby names nearly doubled (9.2% → 15.6%, 2008-2026). Meanwhile, Americans more than tripled what we spend on pets - from ~$43B in 2008 to ~$152B in 2024 (APPA 2025 SOI) - with the fastest growth in categories that look suspiciously like human healthcare, daycare, and grooming. Pet insurance enrollment grew 20% a year since 2020 (NAPHIA). Over the same period, US birth rates declined most years and the median age of first-time mother rose from ~25 to ~27 (CDC NCHS; exact 27.3 in 2019). Millennials delayed or forewent traditional family formation in historic numbers; dog licenses recorded the parallel shift.

**Takeaway / change to promote (~125 words)** - A generation was handed a checklist (job, home, marriage, kids) while the conditions that made it achievable shrank. Adaptation, not failure. The urge to nurture didn't disappear; it redirected. Don't laugh at "dog moms." Read the data. Take it seriously.

**Citations (visible on infographic, footnote style)**:
- Dog licenses: WPRDC, Allegheny County Treasurer Dog Licenses 2007-2026
- Baby names: US Social Security Administration, yob*.txt
- Pet industry spending: American Pet Products Association (APPA) National Pet Owners Survey
- Birth rate + age of first mother: CDC NCHS Vital Statistics

## Course Principles - Design Checklist

Every visual and every narrative decision is audited against this list. If something fails a principle, it gets cut or fixed.

| Principle | Source | Applied how |
|---|---|---|
| Truthful | Cairo #1 | Show actual numbers; acknowledge City of Pittsburgh gap; note partial 2026 |
| Functional | Cairo #2 | Each visual carries one message; cut anything decorative-only |
| Beautiful | Cairo #3 | Cohesive palette (coral + blue-gray + neutral), generous whitespace |
| Insightful | Cairo #4 | Non-obvious comparison: dog names ↔ baby names |
| Enlightening | Cairo #5 | Ties quirky observation to cultural signal |
| Ethically responsible | Cairo #6 | Frame as correlation/signal, not causation. Interpretation lives in narrative voice |
| Data-ink ratio | Tufte | Minimal gridlines, no chartjunk, annotations earn space |
| Narrative arc | Module 14 | Hook → supporting facts → climax → takeaway |
| Personal story | Module 14 | First-person millennial voice + personal zip anchor |
| Data credibility | Module 14 | Every non-dataset claim cited |

## Fallback (Option B from our earlier convo)

If Option A (generational-adaptation framing) feels strained once prototyped, fall back to softer observation: *"We treat dogs like family now - here's the evidence."* Same three visuals, same data, just strip the broken-promise voice from the narrative. Thesis becomes observational; rubric still met.

## Next Steps

1. **Review this doc** - align on thesis, visuals, takeaway before any code runs
2. **Analysis pipeline**: `01_clean_dogs.py` → `02_build_ssa.py` → `03_analysis.ipynb` → `04_findings.md` (confirm or kill each claim this doc makes)
3. **Prototype the three visuals** in a notebook - quick-and-dirty matplotlib/wordcloud first pass
4. **If prototypes feel right**: design the PDF infographic (Inkscape or similar, matplotlib outputs as starting shapes)
5. **If prototypes feel wrong**: fall back to Option B or adjust visuals
