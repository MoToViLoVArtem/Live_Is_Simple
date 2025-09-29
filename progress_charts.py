# progress_charts.py
import matplotlib.pyplot as plt
import json
from datetime import datetime

def plot_progress():
    """Строит график прогресса игрока"""
    try:
        with open("health_module_save.json", "r") as f:
            data = json.load(f)
        
        # Собираем данные для графика
        dates = []
        strength_stats = []
        
        # Здесь будет логика сбора данных по датам
        # Пока просто пример
        
        plt.figure(figsize=(10, 5))
        plt.plot(dates, strength_stats, marker='o', linewidth=2)
        plt.title("Прогресс силы 💪")
        plt.xlabel("Дата")
        plt.ylabel("Уровень силы")
        plt.grid(True)
        plt.savefig("progress_chart.png")
        plt.show()
        
    except FileNotFoundError:
        print("Данные прогресса не найдены")