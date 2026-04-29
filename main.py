import webbrowser
import os
from pathlib import Path
from datetime import datetime
from fonts_reader import get_system_fonts
from html_builder import generate_html

def main():
    fonts = get_system_fonts()
    if not fonts:
        print("Не удалось получить список шрифтов.")
        return

    html = generate_html(fonts)

    # Сохраняем в той же папке, что и скрипт (если скрипт запущен как файл)
    script_dir = Path(__file__).parent if '__file__' in globals() else Path.cwd()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"font_gallery_{timestamp}.html"
    file_path = script_dir / filename

    file_path.write_text(html, encoding='utf-8')

    webbrowser.open(file_path.as_uri())
    print(f"Галерея открыта: {file_path}")

if __name__ == '__main__':
    main()