import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_DIR / "data" / "source.csv"


def load_data():
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Не найден файл {CSV_PATH}."
        )

    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        raise ValueError("CSV пустой.")

    required = {"track_genre", "popularity", "duration_ms", "explicit",
                "danceability", "energy", "tempo"}
    missing = required - set(rows[0].keys())
    if missing:
        raise ValueError("В CSV не найдены нужные столбцы: " + ", ".join(sorted(missing)))

    return rows
