"""Запуск галереи шрифтов: получаем системные шрифты, генерируем HTML и открываем в браузере."""

import webbrowser
import tempfile
import os
from fonts_reader import get_system_fonts
from html_builder import generate_html


def main():
    fonts = get_system_fonts()
    if not fonts:
        print("Не удалось получить список шрифтов. Убедитесь, что установлен python3-tk.")
        return

    html = generate_html(fonts)

    # Сохраняем во временный HTML и открываем
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html)
        temp_path = f.name

    webbrowser.open('file://' + os.path.abspath(temp_path))
    print(f"Галерея открыта в браузере. Временный файл: {temp_path}")


if __name__ == '__main__':
    main()