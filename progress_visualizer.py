# progress_visualizer.py
import matplotlib.pyplot as plt
import json
from datetime import datetime, timedelta

def create_progress_dashboard(player_data):
    """Создает красивые графики прогресса"""
    dates = [datetime.strptime(entry['date'], '%Y-%m-%d') for entry in player_data]
    strength = [entry['strength'] for entry in player_data]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # График силы
    ax1.plot(dates, strength, 'o-', linewidth=2, markersize=8, color='#FF6B6B')
    ax1.set_title('📈 Рост силы', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Уровень силы')
    ax1.grid(True, alpha=0.3)
    
    # График выполненных упражнений
    exercises = [entry['total_exercises'] for entry in player_data]
    ax2.bar(dates, exercises, color='#4ECDC4', alpha=0.7)
    ax2.set_title('🏋️ Выполненные упражнения', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Количество')
    
    plt.tight_layout()
    plt.savefig('progress_dashboard.png', dpi=150, bbox_inches='tight')
    plt.show()