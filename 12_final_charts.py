
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

# ==========================================
# 1. ПУТИ К ФАЙЛАМ
# ==========================================

INPUT_FILE = Path("data/processed/final_bank_analysis.xlsx")
OUTPUT_DIR = Path("data/processed/final_charts")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. ЦВЕТОВАЯ ПАЛИТРА
# ==========================================

PINK = "#E9AFC3"
BLUE = "#A9D6E5"
LAVENDER = "#C9B8E8"
MINT = "#B9DCCB"
YELLOW = "#F3E5A5"

PALETTE = [
    PINK, BLUE, LAVENDER, MINT, YELLOW,
    PINK, BLUE, LAVENDER, MINT, YELLOW
]

BACKGROUND = "#FFFAFC"
GRID = "#F0E5ED"
DARK = "#66566B"

# ==========================================
# 3. ОБЩИЕ НАСТРОЙКИ
# ==========================================

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 15,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "text.color": DARK,
    "axes.labelcolor": DARK,
    "xtick.color": DARK,
    "ytick.color": DARK,
    "figure.facecolor": BACKGROUND,
    "axes.facecolor": BACKGROUND,
    "savefig.facecolor": BACKGROUND
})

# ==========================================
# 4. ЗАГРУЗКА ДАННЫХ
# ==========================================

df = pd.read_excel(INPUT_FILE)

df = df.sort_values("Активы", ascending=True).reset_index(drop=True)

df_profit = df.sort_values(
    "Прибыль", ascending=True
).reset_index(drop=True)

df_share = df.sort_values(
    "Доля активов, %", ascending=True
).reset_index(drop=True)


def style_axes(ax):
    """Единое оформление осей графиков."""
    ax.set_axisbelow(True)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)


def add_labels(ax, bars, suffix=""):
    """Подписи значений рядом со столбцами."""
    for bar in bars:
        width = bar.get_width()
        ax.text(
            width,
            bar.get_y() + bar.get_height() / 2,
            f" {width:,.1f}{suffix}".replace(",", " "),
            va="center",
            ha="left",
            fontsize=8,
            color=DARK
        )


# ==========================================
# 5. ГРАФИК 1 — АКТИВЫ БАНКОВ
# ==========================================

fig, ax = plt.subplots(figsize=(11, 7))

bars = ax.barh(
    df["Банк"],
    df["Активы"],
    color=PALETTE,
    height=0.65
)

ax.set_title(
    "Активы крупнейших российских банков",
    pad=20
)

ax.set_xlabel("Активы, млрд руб.")

style_axes(ax)
add_labels(ax, bars)

ax.set_xlim(0, df["Активы"].max() * 1.15)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "01_assets.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==========================================
# 6. ГРАФИК 2 — ЧИСТАЯ ПРИБЫЛЬ
# ==========================================

fig, ax = plt.subplots(figsize=(11, 7))

bars = ax.barh(
    df_profit["Банк"],
    df_profit["Прибыль"],
    color=PALETTE,
    height=0.65
)

ax.set_title(
    "Чистая прибыль крупнейших российских банков",
    pad=20
)

ax.set_xlabel("Прибыль, млрд руб.")

style_axes(ax)
add_labels(ax, bars)

ax.set_xlim(0, df_profit["Прибыль"].max() * 1.15)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "02_profit.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==========================================
# 7. ГРАФИК 3 — ДОЛЯ БАНКОВ В АКТИВАХ
# ==========================================

fig, ax = plt.subplots(figsize=(11, 7))

bars = ax.barh(
    df_share["Банк"],
    df_share["Доля активов, %"],
    color=PALETTE,
    height=0.65
)

ax.set_title(
    "Доли крупнейших банков в совокупных активах",
    pad=20
)

ax.set_xlabel("Доля активов, %")

style_axes(ax)
add_labels(ax, bars, "%")

ax.set_xlim(0, df_share["Доля активов, %"].max() * 1.18)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "03_market_share.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==========================================
# 8. ГРАФИК 4 — СРАВНЕНИЕ ДОЛЕЙ АКТИВОВ И ПРИБЫЛИ
# ==========================================

df_compare = df.sort_values(
    "Доля активов, %", ascending=True
).reset_index(drop=True)

y = np.arange(len(df_compare))
height = 0.35

fig, ax = plt.subplots(figsize=(12, 7))

bars_assets = ax.barh(
    y - height / 2,
    df_compare["Доля активов, %"],
    height,
    label="Доля активов",
    color=PINK
)

bars_profit = ax.barh(
    y + height / 2,
    df_compare["Доля прибыли, %"],
    height,
    label="Доля прибыли",
    color=BLUE
)

ax.set_yticks(y)
ax.set_yticklabels(df_compare["Банк"])

ax.set_title(
    "Сравнение долей банков в активах и прибыли",
    pad=20
)

ax.set_xlabel("Доля, %")

style_axes(ax)

ax.legend(
    frameon=False,
    loc="lower right"
)

ax.set_xlim(
    0,
    max(
        df_compare["Доля активов, %"].max(),
        df_compare["Доля прибыли, %"].max()
    ) * 1.25
)

for bars in [bars_assets, bars_profit]:
    for bar in bars:
        width = bar.get_width()
        ax.text(
            width,
            bar.get_y() + bar.get_height() / 2,
            f" {width:.1f}%",
            va="center",
            fontsize=8,
            color=DARK
        )

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "04_assets_profit.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()



# ==========================================
# 9. КРУГОВАЯ ДИАГРАММА — СТРУКТУРА АКТИВОВ
# ==========================================

fig, ax = plt.subplots(figsize=(10, 8))

wedges, texts, autotexts = ax.pie(
    df["Доля активов, %"],
    labels=df["Банк"],
    autopct="%1.1f%%",
    startangle=90,
    colors=PALETTE,
    pctdistance=0.78,
    labeldistance=1.08,
    wedgeprops={
        "edgecolor": BACKGROUND,
        "linewidth": 2
    },
    textprops={
        "color": DARK,
        "fontsize": 9
    }
)

for autotext in autotexts:
    autotext.set_color(DARK)
    autotext.set_fontsize(8)
    autotext.set_weight("bold")

ax.set_title(
    "Структура активов крупнейших российских банков",
    pad=20
)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "05_assets_pie.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==========================================
# 10. ДИАГРАММА РАССЕЯНИЯ — АКТИВЫ И ПРИБЫЛЬ
# ==========================================

fig, ax = plt.subplots(figsize=(11, 8))

cluster_colors = {
    1: LAVENDER,
    2: PINK,
    3: BLUE
}

for cluster in sorted(df["Кластер"].unique()):
    cluster_df = df[df["Кластер"] == cluster]

    ax.scatter(
        cluster_df["Активы"],
        cluster_df["Прибыль"],
        color=cluster_colors.get(cluster, MINT),
        s=120,
        alpha=0.9,
        edgecolors="white",
        linewidths=1.5,
        label=f"Кластер {cluster}"
    )

    for _, row in cluster_df.iterrows():
        ax.annotate(
            row["Банк"],
            (row["Активы"], row["Прибыль"]),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8,
            color=DARK
        )

ax.set_title(
    "Соотношение активов и чистой прибыли банков",
    pad=20
)

ax.set_xlabel("Активы, млрд руб.")
ax.set_ylabel("Чистая прибыль, млрд руб.")

style_axes(ax)

ax.legend(
    title="Группы банков",
    frameon=False
)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "06_assets_profit_scatter.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==========================================
# 11. ЗАВЕРШЕНИЕ
# ==========================================

print("Все графики успешно созданы!")
print(f"Папка с графиками: {OUTPUT_DIR.resolve()}")
print()
print("Созданные файлы:")
print("01_assets.png")
print("02_profit.png")
print("03_market_share.png")
print("04_assets_profit.png")
print("05_assets_pie.png")
print("06_assets_profit_scatter.png")
