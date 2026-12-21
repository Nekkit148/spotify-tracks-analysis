"""Основной файл: расчёты, NumPy и графики."""
import sys
from pathlib import Path
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from load_data import load_data
from numpy_part import show_numpy

PROJECT_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_DIR / "results"
CHARTS_DIR = PROJECT_DIR / "charts"


def average(numbers):
    """Считает среднее значение списка чисел."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def group_values(rows, category_column, number_column):
    """Собирает числовые значения по категориям."""
    groups = defaultdict(list)
    for row in rows:
        groups[row[category_column]].append(float(row[number_column]))
    return groups


def to_bool(value):
    return str(value).strip().lower() in ("true", "1", "yes")


def make_charts(rows, genre_averages):
    CHARTS_DIR.mkdir(exist_ok=True)

    # 1. Линия: средняя популярность по жанрам (не по времени!).
    ordered_genres = sorted(genre_averages)
    line_values = [genre_averages[g] for g in ordered_genres]
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(ordered_genres, line_values, marker="o", linewidth=1)
    ax.set_title("Средняя популярность по жанрам (алфавитный порядок)")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средняя популярность")
    ax.tick_params(axis="x", rotation=75)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "01_line_by_genre.png", dpi=160)
    plt.close(fig)

    # 2. Столбцы: 15 жанров с самой высокой средней популярностью.
    top = sorted(genre_averages.items(), key=lambda item: item[1], reverse=True)[:15]
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar([x[0] for x in top], [x[1] for x in top])
    ax.set_title("Топ-15 жанров по средней популярности")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средняя популярность")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", rotation=55)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "02_genre_bar.png", dpi=160)
    plt.close(fig)

    # 3. Гистограмма популярности.
    popularity = [float(row["popularity"]) for row in rows]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(popularity, bins=20, edgecolor="black")
    ax.set_title("Распределение популярности треков")
    ax.set_xlabel("Популярность (0–100)")
    ax.set_ylabel("Количество треков")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "03_popularity_hist.png", dpi=160)
    plt.close(fig)

    # 4. Точечный график: длительность и популярность.
    durations = [float(row["duration_ms"]) / 60000 for row in rows]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(durations, popularity, alpha=0.15, s=8)
    ax.set_title("Связь длительности и популярности трека")
    ax.set_xlabel("Длительность (минуты)")
    ax.set_ylabel("Популярность")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "04_duration_scatter.png", dpi=160)
    plt.close(fig)


def main():
    rows = load_data()
    RESULTS_DIR.mkdir(exist_ok=True)
    CHARTS_DIR.mkdir(exist_ok=True)

    popularity = [float(row["popularity"]) for row in rows]
    durations_ms = [float(row["duration_ms"]) for row in rows]
    genre_groups = group_values(rows, "track_genre", "popularity")
    genre_averages = {genre: average(values) for genre, values in genre_groups.items()}

    best_genre = max(genre_averages, key=genre_averages.get)
    average_popularity = average(popularity)
    average_duration_min = average(durations_ms) / 60000

    explicit_yes = [float(r["popularity"]) for r in rows if to_bool(r["explicit"])]
    explicit_no = [float(r["popularity"]) for r in rows if not to_bool(r["explicit"])]

    # Дополнительный показатель, которого нет в исходном CSV:
    # длительность каждого трека в минутах.
    duration_minutes = [value / 60000 for value in durations_ms]
    average_duration = average(duration_minutes)

    # Для сравнения категорий считаем среднюю популярность по каждому жанру.
    top_genres = sorted(genre_averages.items(), key=lambda item: item[1], reverse=True)[:10]

    answers = [
        f"Строк прочитано из CSV: {len(rows)}",
        f"Средняя популярность всех треков: {average_popularity:.2f} из 100",
        f"Жанр с самой высокой средней популярностью: {best_genre} ({genre_averages[best_genre]:.2f})",
        f"Средняя длительность трека: {average_duration:.2f} минуты",
        f"Средняя популярность треков с explicit=True: {average(explicit_yes):.2f} (треков: {len(explicit_yes)})",
        f"Средняя популярность треков с explicit=False: {average(explicit_no):.2f} (треков: {len(explicit_no)})",
        "",
        "Топ-10 жанров по средней популярности:"
    ]
    answers += [f"{i}. {genre}: {value:.2f}" for i, (genre, value) in enumerate(top_genres, 1)]

    answer_text = "\n".join(answers)
    print(answer_text)
    (RESULTS_DIR / "answers.txt").write_text(answer_text + "\n", encoding="utf-8")

    show_numpy(rows)
    make_charts(rows, genre_averages)
    print("\nГотово! Результаты находятся в results/answers.txt, графики — в charts/.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Ошибка:", error)
        sys.exit(1)
