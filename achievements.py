# achievements.py
class AchievementSystem:
    def __init__(self):
        self.achievements = {
            "first_blood": {"name": "Первая кровь", "desc": "Выполните первую тренировку", "reward": 100, "completed": False},
            "streak_3": {"name": "Заводной", "desc": "3 дня подряд тренировок", "reward": 200, "completed": False},
            "pushup_master": {"name": "Мастер отжиманий", "desc": "100 отжиманий за сессию", "reward": 500, "completed": False},
            "week_warrior": {"name": "Воин недели", "desc": "7 тренировок за неделю", "reward": 300, "completed": False}
        }
    
    def check_achievements(self, player_stats, workout_history):
        unlocked = []
        # Логика проверки достижений
        if len(workout_history) >= 1 and not self.achievements["first_blood"]["completed"]:
            self.achievements["first_blood"]["completed"] = True
            unlocked.append(self.achievements["first_blood"])
        
        return unlocked