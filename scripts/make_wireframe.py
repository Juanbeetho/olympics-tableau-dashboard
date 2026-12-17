"""Draw the planned dashboard layout (F-pattern, Generic Desktop 1366 x 768)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "images" / "dashboard_wireframe.png"
W, H = 1366, 768
boxes = [  # (x, y_top, w, h, label, color)
    (10, 10, 110, 70, "Olympic\nlogo\n(image)", "#fde2b3"),
    (130, 10, 830, 70, "Title: Summer Olympics 1896–2020: A Century of Medals\nSubtitle: Summer Games only · click a country to filter", "#dbe9f6"),
    (970, 10, 386, 70, "Filters\nGame Year (range slider)\nMedal Type (dropdown)", "#e6e6e6"),
    (10, 90, 330, 80, "KPI 1: Medals awarded", "#eef5e9"),
    (350, 90, 330, 80, "KPI 2: Summer Games", "#eef5e9"),
    (690, 90, 330, 80, "KPI 3: Countries with a medal", "#eef5e9"),
    (1030, 90, 326, 80, "KPI 4: Medal events", "#eef5e9"),
    (10, 180, 670, 300, "① Top 10 Countries by Medals\nstacked horizontal bar: Gold / Silver / Bronze\n(click = filter action on the other sheets)", "#f6e3d4"),
    (690, 180, 666, 300, "② Number of Medal Events per Games\nline chart with markers (1896 → 2020)", "#e1ecf7"),
    (10, 490, 670, 268, "③ Gender Representation of Events\n100% stacked area: Men / Women / Mixed / Open", "#efe0f3"),
    (690, 490, 666, 268, "④ Top 10 Disciplines by Medals\nhorizontal bar (Athletics, Swimming, ...)", "#e3f2ef"),
]
fig, ax = plt.subplots(figsize=(13.66, 7.68), dpi=110)
ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
ax.add_patch(FancyBboxPatch((0, 0), W, H, boxstyle="square,pad=0", fc="white", ec="#555", lw=1.5))
for x, y, w, h, label, color in boxes:
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=6", fc=color, ec="#666", lw=1))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=10.5)
# F-pattern reading path
ax.annotate("", xy=(1350, 85), xytext=(4, 85), arrowprops=dict(arrowstyle="->", color="#c0392b", lw=2.5, alpha=0.6))
ax.annotate("", xy=(1000, 175), xytext=(4, 175), arrowprops=dict(arrowstyle="->", color="#c0392b", lw=2.5, alpha=0.6))
ax.annotate("", xy=(4, 760), xytext=(4, 85), arrowprops=dict(arrowstyle="->", color="#c0392b", lw=2.5, alpha=0.6))
ax.text(W - 10, H - 8, "Red arrows = F-pattern reading path · Generic Desktop 1366 × 768", ha="right", va="bottom",
        fontsize=9, color="#c0392b")
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
