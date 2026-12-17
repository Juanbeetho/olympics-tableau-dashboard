# Dashboard Plan

## Goal
Build a dashboard for the International Olympic Committee (IOC) that presents the history of the **Summer Olympics** (1896–2020), to promote the upcoming Summer Games.

## Audience
Fans, media and partners: the dashboard must be readable in a few seconds and invite exploration.

## Questions answered

| # | Question | Visual | Why this chart type |
|---|---|---|---|
| KPI | How big is the history of the Summer Games? | 4 big numbers (BANs) | Headline figures are read first |
| 1 | Which countries won the most medals? | Stacked horizontal bar, Top 10, Gold / Silver / Bronze | Horizontal bars compare categories with long names; stacking shows medal quality |
| 2 | How have the Games grown? | Line chart of medal events per Games | Lines show a trend over time |
| 3 | How has gender representation changed? | 100% stacked area by event gender | Shows the share of each group over time |
| 4 | Which sports award the most medals? | Horizontal bar, Top 10 disciplines | Ranked comparison of categories |

## Data model
- `olympic_medals.csv` related to `olympic_hosts.csv` on **Slug Game = Game Slug** (Tableau relationship)
- **Data source filter:** Game Season = Summer, so every sheet shows Summer Games only

## Calculated fields

| Field | Formula | Why |
|---|---|---|
| Medal Key | `[Slug Game] + "\|" + [Discipline Title] + "\|" + [Event Title] + "\|" + [Event Gender] + "\|" + [Medal Type] + "\|" + [Country Name]` | Identifies one medal |
| Medals | `COUNTD([Medal Key])` | Team medals appear once per athlete in the raw file; this counts each medal once (16,680 medals instead of 17,919 rows) |
| Event Key | `[Slug Game] + "\|" + [Discipline Title] + "\|" + [Event Title] + "\|" + [Event Gender]` | Identifies one event at one Games |
| Events | `COUNTD([Event Key])` | Number of medal events |
| Medal | `CASE [Medal Type] WHEN "GOLD" THEN "Gold" WHEN "SILVER" THEN "Silver" WHEN "BRONZE" THEN "Bronze" END` | Readable labels, ordered Gold → Silver → Bronze |

## Interactivity
- **Game Year** range slider and **Medal** dropdown, applied to all worksheets (added to context, so the Top 10 lists update correctly)
- **Dashboard filter action:** clicking a country in the Top 10 chart filters the other visuals

## Layout (F-pattern, Generic Desktop 1366 × 768)

![Wireframe](../images/dashboard_wireframe.png)

Logo and title on the top line, KPIs on the second line, then the most important chart (Top 10 countries) on the left, where the eye goes first.

## Colors
| Element | Color |
|---|---|
| Gold / Silver / Bronze | `#D4AF37` / `#A8A9AD` / `#CD7F32` |
| Men / Women / Mixed / Open | `#4E79A7` / `#E15759` / `#59A14F` / `#9C755F` |
| Single-color bars and lines | `#0081C8` (Olympic blue) |
