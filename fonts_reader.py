"""Получение списка системных шрифтов с помощью tkinter."""

import tkinter as tk
from tkinter import font


def get_system_fonts():
    """Возвращает отсортированный список названий шрифтовых семейств.
    Шрифты, начинающиеся с '@', перемещены в конец списка."""
    root = tk.Tk()
    root.withdraw()
    fonts = sorted(font.families())
    root.destroy()

    # Разделяем на обычные и "@"-шрифты
    normal = [f for f in fonts if not f.startswith('@')]
    at_fonts = [f for f in fonts if f.startswith('@')]
    return normal + at_fonts