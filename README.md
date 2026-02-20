# Скрипт для обработки CSV-файла.



В данный момент реализован отчёт **средний ВВП по странам**.

## Быстрый запуск

## Клонирование репозитория:
```bash
git clone https://github.com/Maksim-73/test_task_csv.git
cd test_task_csv 
```

## Установка зависимостей
```Bash
pip install -r requirements.txt
```

## примеры использования
```bash
python -m src.main --files data/*.csv --report average-gdp
python -m src.main --files data/2023.csv --report average-gdp
```

## Как добавить новый отчёт

1. Создать класс, реализующий протокол Report:
```bash
class MyNewReport:
    def generate(self, data: list[CountryData]) -> Tuple[list[str], list[list[Any]]]:
        # ваша логика
        return ["Header1", "Header2"], rows
```
2. Добавть в REPORT_REGISTRY:
```bash
REPORT_REGISTRY["my-new-report"] = MyNewReport()
```
3. Запустить: ``` --report my-new-report ```


## Структура проекта
src/main.py          — запуск, аргументы, вызов отчёта  
src/data_loader.py   — чтение и объединение csv файлов  
src/reports.py       — логика отчётов   
tests/               — тесты   
data/                — csv файлы  

## Результаты запуска
### economic1:
![Запуск](screenshots/economic1.png)
### economic2:
![Запуск](screenshots/economic2.png)
