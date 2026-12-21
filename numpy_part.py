"""Небольшая часть проекта с NumPy."""
import numpy as np


def show_numpy(rows):
    popularity = np.array([float(row["popularity"]) for row in rows])
    duration = np.array([float(row["duration_ms"]) for row in rows])

    print("\n--- NumPy ---")
    print("Форма массива popularity:", popularity.shape)
    print("Средняя популярность:", round(popularity.mean(), 2))
    print("Максимальная популярность:", popularity.max())

    above_average = popularity[popularity > popularity.mean()]
    print("Количество треков выше средней популярности:", len(above_average))

    # Таблица из двух числовых столбцов: популярность и длительность.
    table = np.column_stack((popularity, duration))
    print("Форма таблицы (строки, столбцы):", table.shape)
    print("Первые три строки и два столбца:")
    print(table[:3, :2])
