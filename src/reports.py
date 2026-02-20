from collections import defaultdict
from typing import Protocol, Tuple, Any

from src.data_loader import CountryData


class Report(Protocol):
    def generate(self, data: list[CountryData]) -> Tuple[list[str], list[list[Any]]]:
        """Делает заголовки и строки таблицы."""
        ...

class AverageGDPReport:
    """Средний ВВП по странам"""
    def generate(self, data: list[CountryData]) -> Tuple[list[str], list[list[Any]]]:
        country_gdps: defaultdict[str, list[float]] = defaultdict(list)
        if not data:
            return ["Country", "Average GDP"], [["Нет данных", "0.00"]]

        for row in data:
            country = row.get("country")
            gdp_str = row.get("gdp")
            if not country or not gdp_str:
                continue
            try:
                gdp = float(gdp_str)
                country_gdps[country].append(gdp)
            except ValueError:
                continue

        averages = []
        for country, values in country_gdps.items():
            if values:
                avg = sum(values) / len(values)
                averages.append((country, round(avg, 2)))

        averages.sort(key=lambda x: x[1], reverse=True)

        headers = ["Country", "Average GDP"]
        rows = [[country, avg] for country, avg in averages]

        return headers, rows

REPORT_REGISTRY = {
    "average-gdp": AverageGDPReport(),
}