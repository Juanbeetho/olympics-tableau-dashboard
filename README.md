# Summer Olympics 1896–2020: A Century of Medals

![Tableau](https://img.shields.io/badge/Tableau-Public-E97627?logo=tableau&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Data](https://img.shields.io/badge/Data-Kaggle-20BEFF?logo=kaggle&logoColor=white)

An interactive **Tableau dashboard** on the history of the **Summer Olympic Games** (29 editions, 1896–2020), built as a junior analyst for the International Olympic Committee (IOC) to promote the upcoming Summer Games.

### 👉 [View the interactive dashboard on Tableau Public](TABLEAU_PUBLIC_LINK)

![Dashboard](images/dashboard.png)

> **Author:** Beauvais Juan Antonio Gamaliel · **Course:** Introduction to Data Analysis and Visualization with Tableau · **Date:** December 2026

---

## Table of Contents
- [Key Insights](#key-insights)
- [Dashboard Contents](#dashboard-contents)
- [Interactivity](#interactivity)
- [Data and Method](#data-and-method)
- [Design Choices](#design-choices)
- [Repository Structure](#repository-structure)
- [How to Reproduce](#how-to-reproduce)
- [Data Source](#data-source)

---

## Key Insights

| | Insight |
|---|---|
| 🥇 | The **United States** leads the all-time Summer medal table with **2,615 medals** (1,053 gold), more than 2.5 times the next country, the Soviet Union (1,005). |
| 📈 | The Games grew from **43 medal events in Athens 1896** to **339 in Tokyo 2020**, almost 8 times more. |
| ♀️ | **Women's events** went from **0%** of events in 1896 to **46%** in Tokyo 2020, and mixed events jumped to 12 in 2020. |
| 🏃 | **Athletics** (3,075 medals) and **Swimming** (1,760) award the most medals of all disciplines. |
| ⏸️ | No Games were held in **1916, 1940 and 1944** because of the World Wars (visible as gaps in the timeline). |

Overall: **16,680 medals**, **5,411 medal events** and **152 countries** with at least one medal across 29 Summer Games.

---

## Dashboard Contents

| # | Visual | Question | Chart type |
|---|---|---|---|
| KPI | Key figures | How big is the history of the Summer Games? | 4 big numbers (BANs) |
| 1 | Top 10 Countries by Medals | Which countries won the most medals? | Stacked horizontal bar (Gold / Silver / Bronze) |
| 2 | Medal Events per Games | How have the Games grown? | Line chart with markers |
| 3 | Gender Representation of Events | How has the share of women's events changed? | 100% stacked area |
| 4 | Top 10 Disciplines by Medals | Which sports award the most medals? | Horizontal bar |

---

## Interactivity
- **Game Year** range slider: focus on a period (e.g., 1992–2020).
- **Medal** dropdown: show Gold, Silver and/or Bronze.
- **Click a country** in the Top 10 chart: a dashboard filter action updates the other visuals for that country. Click again to reset.
- **Tooltips** show exact values with units (medals, events, %).

---

## Data and Method
- **Files:** `olympic_medals.csv` and `olympic_hosts.csv`
- **Relationship:** `Slug Game` (medals) = `Game Slug` (hosts)
- **Summer only:** data source filter `Game Season = Summer`
- **Correct medal counting:** in the raw file, a team medal appears **once per athlete**. Counting rows gives 17,919 "medals". The calculated field `Medals = COUNTD([Medal Key])` counts each medal once: **16,680 medals**.
- **Validation:** `scripts/validate_data.py` recomputes every figure with pandas. The results are in [`docs/reference_figures.md`](docs/reference_figures.md) and match the dashboard.

All calculated fields are documented in [`docs/dashboard_plan.md`](docs/dashboard_plan.md).

---

## Design Choices
- **F-pattern layout:** logo and title on the first line, key figures on the second, and the most important chart on the left, where readers look first. The layout plan is in [`docs/dashboard_plan.md`](docs/dashboard_plan.md).
- **Meaningful colors:** gold `#D4AF37`, silver `#A8A9AD`, bronze `#CD7F32` for medals; one consistent color per gender; Olympic blue `#0081C8` for single-series charts.
- **Consistent formatting:** title case titles, axis titles with units, thousands separators, no unnecessary gridlines.
- **Generic Desktop size** (1366 × 768) so the dashboard fits a standard screen.
---

## Repository Structure

```
olympics-tableau-dashboard/
├── README.md                     # Project overview (this file)
├── requirements.txt              # Python packages for the validation scripts
├── .gitignore
├── data/
│   └── README.md                 # Where to download the data (CSV files not committed)
├── docs/
│   ├── dashboard_plan.md         # Questions, visuals, calculated fields, layout, colors
│   └── reference_figures.md      # Figures computed with pandas to validate the dashboard
├── images/
│   ├── dashboard.png             # Screenshot of the final dashboard
│   └── dashboard_wireframe.png   # Layout plan (F-pattern)
├── scripts/
│   ├── validate_data.py          # Joins the files, filters Summer Games, computes reference figures
│   └── make_wireframe.py         # Draws the layout plan
└── tableau/
    └── Summer_Olympics_Dashboard.twbx   # Tableau workbook
```

---

## How to Reproduce

**Tableau dashboard**
1. Download the data from Kaggle (see [`data/README.md`](data/README.md)).
2. Open `tableau/Summer_Olympics_Dashboard.twbx` in **Tableau Public** (free), or explore it online with the link above.

**Validation figures (optional)**
```bash
git clone https://github.com/<your-username>/olympics-tableau-dashboard.git
cd olympics-tableau-dashboard
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/validate_data.py   # writes docs/reference_figures.md
```

---

## Data Source
**Olympic Games Medals 1896–2022** by piterfm on Kaggle:
https://www.kaggle.com/datasets/piterfm/olympic-games-medals-19862018

The Olympic rings logo is a trademark of the International Olympic Committee and is used here for educational purposes only.
