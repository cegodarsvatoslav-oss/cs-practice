import sys

sys.stdout.reconfigure(encoding="utf-8")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from load_data import PROJECT_ROOT, load_movies

ANSWERS = PROJECT_ROOT / "results" / "answers.txt"
CHARTS = PROJECT_ROOT / "charts"
GENRE_A, GENRE_B = "драма", "комедия"


def money(value):
    return f"{value:,.0f}".replace(",", " ")


def average(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else 0.0


def count_rows(movies):
    return len(movies)


def total_fees(movies):
    return sum(m["fees"] for m in movies)


def count_by_genre(movies):
    counts = {}
    for m in movies:
        for g in m["genres"]:
            counts[g] = counts.get(g, 0) + 1
    return counts


def fees_by_genre(movies):
    totals = {}
    for m in movies:
        for g in m["genres"]:
            totals[g] = totals.get(g, 0.0) + m["fees"]
    return totals


def top_genre(movies):
    totals, counts = fees_by_genre(movies), count_by_genre(movies)
    best = max((g for g in totals if counts[g] >= 5), key=totals.get)
    return best, totals[best], counts[best]


def fees_by_decade(movies):
    groups = {}
    for m in movies:
        d = m["year"] // 10 * 10
        groups[d] = groups.get(d, 0.0) + m["fees"]
    return {f"{d}-е": v for d, v in sorted(groups.items())}


def fees_by_year(movies):
    groups = {}
    for m in movies:
        groups[m["year"]] = groups.get(m["year"], 0.0) + m["fees"]
    return dict(sorted(groups.items()))


def compare_genres(movies):
    result = {}
    for g in (GENRE_A, GENRE_B):
        sub = [m for m in movies if g in m["genres"]]
        result[g] = (average(m["fees"] for m in sub), average(m["rating"] for m in sub), len(sub))
    return result


def build_answers(movies):
    rows = count_rows(movies)
    fees = total_fees(movies)
    genre, g_fees, g_n = top_genre(movies)
    profit = sum(m["profit"] for m in movies)
    lines = [
        "Анализ фильмов (Кинопоиск + IMDb)",
        "Вопрос: какие жанры и годы связаны с самыми большими продажами и рейтингом?",
        "",
        f"1. Строк в файле: {rows}",
        f"2. Общие продажи: {money(fees)} $ (в среднем {money(fees / rows)} $ на фильм)",
        f"3. Самый доходный жанр: {genre} — {money(g_fees)} $ ({g_n} фильмов)",
        "4. Продажи по десятилетиям, $:",
        *[f"   {d}: {money(v)}" for d, v in fees_by_decade(movies).items()],
        "5. Сравнение двух жанров (средние продажи, рейтинг):",
        *[f"   {g}: {money(a)} $, рейтинг {r:.2f} ({n} фильмов)" for g, (a, r, n) in compare_genres(movies).items()],
        "6. Новое число: прибыль = сборы - бюджет",
        f"   всего: {money(profit)} $, в среднем на фильм: {money(profit / rows)} $",
    ]
    return "\n".join(lines) + "\n"


def numpy_block(movies):
    fees = np.array([m["fees"] for m in movies])
    print("--- NumPy ---")
    print("Форма массива продаж:", fees.shape)
    print("Средние и максимальные продажи:", money(fees.mean()), money(fees.max()))
    print("Фильмов с продажами выше среднего:", len(fees[fees > fees.mean()]))
    table = np.array([[m["budget"], m["fees"]] for m in movies])
    print("Форма таблицы (бюджет, сборы):", table.shape)
    print(table[:3, :2])


def make_charts(movies):
    CHARTS.mkdir(exist_ok=True)

    by_year = fees_by_year(movies)
    fig, ax = plt.subplots()
    ax.plot(list(by_year), list(by_year.values()))
    ax.set_title("Продажи фильмов по годам выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Сборы, $")
    fig.savefig(CHARTS / "by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    totals = fees_by_genre(movies)
    top = sorted(totals, key=totals.get, reverse=True)[:8]
    fig, ax = plt.subplots()
    ax.bar(top, [totals[g] for g in top])
    ax.set_title("Продажи по жанрам (топ-8)")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Сборы, $")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", labelrotation=30)
    fig.savefig(CHARTS / "by_genre.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fees = np.array([m["fees"] for m in movies])
    fig, ax = plt.subplots()
    ax.hist(fees, bins=20, edgecolor="white")
    ax.set_title("Распределение продаж фильмов")
    ax.set_xlabel("Сборы, $")
    ax.set_ylabel("Количество фильмов")
    fig.savefig(CHARTS / "fees_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    budgets = np.array([m["budget"] for m in movies])
    fig, ax = plt.subplots()
    ax.scatter(budgets, fees, alpha=0.6)
    ax.set_title("Связь бюджета и сборов")
    ax.set_xlabel("Бюджет, $")
    ax.set_ylabel("Сборы, $")
    fig.savefig(CHARTS / "budget_vs_fees.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    movies = load_movies()
    text = build_answers(movies)
    print(text)
    ANSWERS.parent.mkdir(exist_ok=True)
    ANSWERS.write_text(text, encoding="utf-8")
    numpy_block(movies)
    make_charts(movies)


if __name__ == "__main__":
    main()
