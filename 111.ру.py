#Шаг 1. Создание интерфейса и базовой структуры приложения
#1.1. Импорт библиотек и инициализация приложения

import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime
import os
#1.2. Создание главного окна и полей ввода

class WeatherDiary:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Diary")
        self.records = []
        self.load_data()

        # Поля ввода
        ttk.Label(root, text="Дата (YYYY-MM-DD):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.date_entry = ttk.Entry(root)
        self.date_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(root, text="Температура (°C):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.temp_entry = ttk.Entry(root)
        self.temp_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(root, text="Описание погоды:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.desc_entry = ttk.Entry(root)
        self.desc_entry.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(root, text="Осадки:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.precip_var = tk.BooleanVar()
        ttk.Checkbutton(root, variable=self.precip_var).grid(row=3, column=1, sticky="w", padx=5, pady=5)
#1.3. Добавление кнопки «Добавить запись» и таблицы для отображения

        # Кнопка добавления
        ttk.Button(root, text="Добавить запись", command=self.add_record).grid(row=4, column=0, columnspan=2, pady=10)

        # Таблица для отображения записей
        self.tree = ttk.Treeview(root, columns=("Date", "Temp", "Desc", "Precip"), show="headings")
        self.tree.heading("Date", text="Дата")
        self.tree.heading("Temp", text="Температура")
        self.tree.heading("Desc", text="Описание")
        self.tree.heading("Precip", text="Осадки")
        self.tree.grid(row=5, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")

        # Фильтры
        ttk.Label(root, text="Фильтр по дате:").grid(row=6, column=0, sticky="w", padx=5, pady=5)
        self.filter_date_entry = ttk.Entry(root)
        self.filter_date_entry.grid(row=6, column=1, padx=5, pady=5)

        ttk.Label(root, text="Фильтр по температуре (>):").grid(row=7, column=0, sticky="w", padx=5, pady=5)
        self.filter_temp_entry = ttk.Entry(root)
        self.filter_temp_entry.grid(row=7, column=1, padx=5, pady=5)

        ttk.Button(root, text="Применить фильтры", command=self.apply_filters).grid(row=8, column=0, columnspan=2, pady=10)

        # Кнопки сохранения и загрузки
        ttk.Button(root, text="Сохранить в JSON", command=self.save_data).grid(row=9, column=0, pady=5)
        ttk.Button(root, text="Загрузить из JSON", command=self.load_data).grid(row=9, column=1, pady=5)
#Шаг 2. Реализация логики добавления записей с проверкой данных

    def validate_input(self):
        """Проверка корректности ввода"""
        try:
            date = datetime.strptime(self.date_entry.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты. Используйте YYYY-MM-DD")
            return False

        try:
            temp = float(self.temp_entry.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Температура должна быть числом")
            return False

        if not self.desc_entry.get():
            messagebox.showerror("Ошибка", "Описание не может быть пустым")
            return False

        return True

    def add_record(self):
        """Добавление новой записи"""
        if self.validate_input():
            record = {
                "date": self.date_entry.get(),
                "temperature": float(self.temp_entry.get()),
                "description": self.desc_entry.get(),
                "precipitation": self.precip_var.get()
            }
            self.records.append(record)
            self.update_table()
            self.clear_entries()
#Шаг 3. Реализация фильтрации
#
    def apply_filters(self):
        """Применение фильтров"""
        filtered_records = self.records

        # Фильтр по дате
        filter_date = self.filter_date_entry.get()
        if filter_date:
            filtered_records = [r for r in filtered_records if r["date"] == filter_date]

        # Фильтр по температуре
        filter_temp = self.filter_temp_entry.get()
        if filter_temp:
            try:
                temp_threshold = float(filter_temp)
                filtered_records = [r for r in filtered_records if r["temperature"] > temp_threshold]
            except ValueError:
                messagebox.showerror("Ошибка", "Температура для фильтра должна быть числом")
                return

        self.update_table(filtered_records)
#Шаг 4. Сохранение и загрузка данных в JSON
#
    def save_data(self):
        """Сохранение записей в JSON-файл"""
        with open("weather_data.json", "w", encoding="utf-8") as f:
            json.dump(self.records, f, ensure_ascii=False, indent=4)
        messagebox.showinfo("Успех", "Данные сохранены в weather_data.json")

    def load_data(self):
        """Загрузка записей из JSON-файла"""
        if os.path.exists("weather_data.json"):
            with open("weather_data.json", "r", encoding="utf-8") as f:
                self.records = json.load(f)
            self.update_table()
        else:
            self.records = []
#Шаг 5. Вспомогательные методы
#
    def update_table(self, records=None):
        """Обновление таблицы с записями"""
        for item in self.tree.get_children():
            self.tree.delete(item)

        target_records = records if records is not None else self.records
        for record in target_records:
            self.tree.insert("", "end", values=(
                record["date"],
                f"{record['temperature']}°C",
                record["description"],
                "Да" if record["precipitation"] else "Нет"
            ))

    def clear_entries(self):
        """Очистка полей ввода"""
        self.date_entry.delete(0, tk.END)
        self.temp_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.precip_var.set(False)
#Шаг 6. Запуск приложения
#
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherDiary(root)
    root.mainloop()
________________________________________
#Шаг 7. Настройка Git и публикация на GitHub
# Инициализация Git репозитория
#В папке проекта выполните:
#bash
#git init
#Создание файла .111

