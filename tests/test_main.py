import sys
from io import StringIO
import pytest

from src.main import main


def test_main_happy_path(temp_csv_file, monkeypatch, capsys):
    """
    Проверяем запуск скрипта с валидными аргументами.
    Ожидаем таблицу в выводе.
    """
    content = """country,year,gdp
USA,2023,25000
USA,2022,24000
"""
    path = temp_csv_file(content)

    # Подменяем sys.argv (аргументы командной строки)
    monkeypatch.setattr(sys, 'argv', ['main.py', '--files', str(path), '--report', 'average-gdp'])

    # Запускаем main()
    main()

    # Захватываем вывод в консоль
    captured = capsys.readouterr()

    # Проверяем, что в выводе есть ожидаемые строки
    assert "Country" in captured.out
    assert "USA" in captured.out
    assert "24500" in captured.out  # среднее (25000 + 24000) / 2 = 24500


def test_main_invalid_report(monkeypatch, capsys):
    """
    Проверяем, что при неверном --report скрипт завершается с ошибкой argparse.
    """
    monkeypatch.setattr(sys, 'argv', ['main.py', '--files', 'file.csv', '--report', 'invalid-report'])

    # Ожидаем SystemExit с кодом 2 (стандартный код argparse при неверных аргументах)
    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 2

    captured = capsys.readouterr()
    assert "invalid choice" in captured.err.lower()  # сообщение от argparse