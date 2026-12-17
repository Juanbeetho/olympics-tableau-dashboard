# Data

The raw data is **not stored in this repository**. Download it from Kaggle:

**Olympic Games Medals 1896–2022** by piterfm
https://www.kaggle.com/datasets/piterfm/olympic-games-medals-19862018

Place these two files in this `data/` folder:

| File | Rows | Used for |
|---|---|---|
| `olympic_medals.csv` | 21,697 | One row per medal winner (athlete or team member) |
| `olympic_hosts.csv` | 53 | One row per Games: name, year, season, host country |

**Relationship used in Tableau:** `olympic_medals.slug_game` = `olympic_hosts.game_slug`
**Filter:** `game_season = "Summer"` (29 Summer Games, 1896–2020)
