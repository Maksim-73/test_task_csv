from pathlib import Path
from typing import TypedDict  # для TypedDict
import csv

class CountryData(TypedDict):
    country: str
    year: str
    gdp: str
    gdp_growth: str
    inflation: str
    unemployment: str
    population: str
    continent: str

def load_data(file_paths: list[str]) -> list[CountryData]:
    all_rows: list[CountryData] = []

    for path_str in file_paths:
        path = Path(path_str)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {path}")

        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            all_rows.extend(list(reader))  # reader возвращает dict[str, str], но mypy будет знать CountryData

    if not all_rows:
        raise ValueError("Нет данных после загрузки файлов")

    return all_rows