import json
import datetime
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
from exercise_tracker import RealExerciseTracker

@dataclass
class Player:
    name: str
    level: int = 1
    exp: int = 0
    exp_to_next_level: int = 100
    health_stats: Dict = None
    currency: int = 0
    
    def __post_init__(self):
        if self.health_stats is None:
            self.health_stats = {
                "strength": 10,      # Базовая сила
                "endurance": 10,     # Выносливость  
                "weight": 70.0,      # Текущий вес
                "goal_weight": 65.0, # Целевой вес
                "last_workout": None # Дата последней тренировки
            }
    
    def add_exp(self, amount: int):
        """Добавление опыта и проверка повышения уровня"""
        self.exp += amount
        if self.exp >= self.exp_to_next_level:
            return self.level_up()
    
    def level_up(self):
        """Повышение уровня персонажа"""
        self.level += 1
        self.exp -= self.exp_to_next_level
        self.exp_to_next_level = int(self.exp_to_next_level * 1.2)  # Увеличиваем требуемый опыт
        self.health_stats["strength"] += 2
        self.health_stats["endurance"] += 2
        self.currency += 50  # Награда за уровень
        return f"🎉 Уровень повышен! Теперь у вас {self.level} уровень!"

@dataclass
class Quest:
    title: str
    description: str
    exercise_type: str  # "pushups", "squats", etc.
    target_count: int
    exp_reward: int
    currency_reward: int
    completed: bool = False
    created_date: str = None
    
    def __post_init__(self):
        if self.created_date is None:
            self.created_date = datetime.datetime.now().isoformat()
    
    def complete(self):
        self.completed = True
        return self.exp_reward, self.currency_reward

class HealthModule:
    def __init__(self, player_name: str = "Игрок"):
        self.player = Player(player_name)
        self.quests: List[Quest] = []
        self.completed_quests: List[Quest] = []
        self.load_data()
    
    def create_daily_quests(self):
        """Создание ежедневных квестов на основе уровня игрока"""
        base_count = 10 + (self.player.level * 5)
        
        daily_quests = [
            Quest(
                title="Утренняя зарядка",
                description=f"Сделайте {base_count} отжиманий",
                exercise_type="pushups",
                target_count=base_count,
                exp_reward=20 + (self.player.level * 5),
                currency_reward=10
            ),
            Quest(
                title="Силовые приседания", 
                description=f"Выполните {base_count} приседаний",
                exercise_type="squats",
                target_count=base_count,
                exp_reward=25 + (self.player.level * 5),
                currency_reward=15
            )
        ]
        
        self.quests = daily_quests
        return daily_quests
    
    def complete_quest(self, quest_index: int, actual_count: int) -> str:
        """Завершение квеста с подтверждением количества - ЭТОТ МЕТОД БЫЛ ОТСУТСТВОВАЛ!"""
        if quest_index >= len(self.quests):
            return "Ошибка: квест не найден"
        
        quest = self.quests[quest_index]
        
        if actual_count >= quest.target_count:
            exp, currency = quest.complete()
            level_up_message = self.player.add_exp(exp)
            self.player.currency += currency
            
            # Удаляем из активных, добавляем в завершенные
            self.quests.pop(quest_index)
            self.completed_quests.append(quest)
            
            self.save_data()
            
            result_message = (f"✅ Квест '{quest.title}' завершен!\n"
                            f"🎯 Выполнено: {actual_count}/{quest.target_count}\n"
                            f"💰 Награда: +{exp} XP, +{currency} монет")
            
            if level_up_message:
                result_message += f"\n{level_up_message}"
                
            return result_message
        else:
            return f"❌ Недостаточно! Выполнено {actual_count}, нужно {quest.target_count}"
    
    def complete_quest_with_camera(self, quest_index: int) -> str:
        """Завершение квеста с реальным компьютерным зрением"""
        if quest_index >= len(self.quests):
            return "Ошибка: квест не найден"
        
        quest = self.quests[quest_index]
        
        print(f"🎯 Начинаем квест: {quest.title}")
        print(f"📝 {quest.description}")
        print("💪 Готовьтесь! Камера запустится через 3 секунды...")
        
        import time
        for i in range(3, 0, -1):
            print(f"⏱️ {i}...")
            time.sleep(1)
        
        # Используем реальный трекер
        tracker = RealExerciseTracker()
        actual_count = tracker.start_real_tracking(exercise_type=quest.exercise_type, max_duration=60)
        
        # Проверяем, что actual_count не None
        if actual_count is None:
            actual_count = 0
        
        # Голосовое подтверждение (как в концепции NoteBookLM)
        print(f"🎤 Ассистент: 'Вы выполнили {actual_count} {quest.exercise_type}. Подтверждаете результат? (да/нет)'")
        response = input().lower().strip()
        
        if response in ['да', 'yes', 'y', 'д']:
            result = self.complete_quest(quest_index, actual_count)
            
            # Добавляем "импакт" как в концепции
            if actual_count >= quest.target_count:
                print("🎉 ФАНФАРЫ! Квест выполнен! +100 к мотивации!")
            
            return result
        else:
            print("Введите правильное количество:")
            correct_count = int(input())
            return self.complete_quest(quest_index, correct_count)
    
    def complete_quest_manual(self, quest_index: int) -> str:
        """Завершение квеста вручную (без камеры)"""
        if quest_index >= len(self.quests):
            return "Ошибка: квест не найден"
        
        quest = self.quests[quest_index]
        print(f"Введите количество выполненных {quest.exercise_type}:")
        
        try:
            count = int(input())
            return self.complete_quest(quest_index, count)
        except ValueError:
            return "❌ Введите число"
    
    def get_player_stats(self) -> str:
        """Получение статистики игрока"""
        return (f"👤 {self.player.name} | Уровень: {self.player.level}\n"
               f"⭐ XP: {self.player.exp}/{self.player.exp_to_next_level}\n"
               f"💪 Сила: {self.player.health_stats['strength']}\n"
               f"🏃 Выносливость: {self.player.health_stats['endurance']}\n"
               f"💰 Монеты: {self.player.currency}")
    
    def save_data(self):
        """Сохранение прогресса в JSON файл"""
        data = {
            "player": asdict(self.player),
            "quests": [asdict(q) for q in self.quests],
            "completed_quests": [asdict(q) for q in self.completed_quests]
        }
        
        with open("health_module_save.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load_data(self):
        """Загрузка прогресса из JSON файла"""
        try:
            with open("health_module_save.json", "r", encoding="utf-8") as f:
                data = json.load(f)
            
            self.player = Player(**data["player"])
            self.quests = [Quest(**q) for q in data["quests"]]
            self.completed_quests = [Quest(**q) for q in data["completed_quests"]]
        except FileNotFoundError:
            print("Сохранение не найдено, начинаем новую игру!")
            self.create_daily_quests()

def main():
    game = HealthModule("Санжин")
    
    print("🎮 Добро пожаловать в систему прокачки здоровья с компьютерным зрением!")
    print("=" * 50)
    
    while True:
        print("\n" + "=" * 50)
        print(game.get_player_stats())
        print("\n📋 Активные квесты:")
        
        for i, quest in enumerate(game.quests):
            print(f"{i+1}. {quest.title}: {quest.description}")
        
        print("\n1. Выполнить квест с камерой 🎥")
        print("2. Выполнить квест вручную")
        print("3. Создать новые квесты")
        print("4. Выйти")
        
        choice = input("\nВыберите действие: ")
        
        if choice == "1":
            if not game.quests:
                print("❌ Нет активных квестов! Создайте новые.")
                continue
            
            try:
                quest_num = int(input("Номер квеста: ")) - 1
                if 0 <= quest_num < len(game.quests):
                    result = game.complete_quest_with_camera(quest_num)
                    print(f"\n{result}")
                else:
                    print("❌ Неверный номер квеста")
            except ValueError:
                print("❌ Введите число")
        
        elif choice == "2":
            if not game.quests:
                print("❌ Нет активных квестов! Создайте новые.")
                continue
            
            try:
                quest_num = int(input("Номер квеста: ")) - 1
                if 0 <= quest_num < len(game.quests):
                    result = game.complete_quest_manual(quest_num)
                    print(f"\n{result}")
                else:
                    print("❌ Неверный номер квеста")
            except ValueError:
                print("❌ Введите число")
        
        elif choice == "3":
            game.create_daily_quests()
            print("✅ Новые квесты созданы!")
        
        elif choice == "4":
            game.save_data()
            print("💾 Прогресс сохранен! До встречи!")
            break
        
        else:
            print("❌ Неверный выбор")

if __name__ == "__main__":
    main()