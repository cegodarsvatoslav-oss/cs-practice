import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "source.csv"


def read_rows(path=DATA_PATH):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def parse_number(value):
    value = value.strip()
    return float(value) if value else None


def parse_movie(row):
    year = row["Year"].strip()
    if not year:
        return None
    budget = parse_number(row["Budget $"]) or 0.0
    fees = parse_number(row["Fees $"]) or 0.0
    return {
        "title": row["Title"].strip(),
        "year": int(float(year)),
        "genres": [g.strip() for g in row["Genres"].split(",") if g.strip()],
        "rating": parse_number(row["Rating Kinopoisk"]),
        "budget": budget,
        "fees": fees,
        "profit": fees - budget,
    }


def load_movies(path=DATA_PATH):
    return [m for m in (parse_movie(row) for row in read_rows(path)) if m]
