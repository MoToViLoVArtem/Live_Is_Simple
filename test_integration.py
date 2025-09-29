from health_module import HealthModule
from exercise_tracker import RealExerciseTracker

def test_integration():
    print("🔗 Тестируем интеграцию системы...")
    
    # Инициализация
    game = HealthModule("Тестер")
    tracker = RealExerciseTracker()
    
    # Создаем тестовые квесты
    game.create_daily_quests()
    
    print("Активные квесты:")
    for i, quest in enumerate(game.quests):
        print(f"{i+1}. {quest.title}")
    
    # Тестируем ручное завершение (без камеры)
    print("\n🧪 Тест 1: Ручное завершение квеста")
    if game.quests:
        # Симулируем выполнение квеста
        test_count = 15  # Тестовое количество
        result = game.complete_quest(0, test_count)
        print("Результат:", result)
    
    # Проверяем сохранение
    print("\n💾 Тест 2: Сохранение прогресса")
    game.save_data()
    
    # Проверяем загрузку
    print("🔄 Тест 3: Загрузка прогресса")
    game2 = HealthModule("Тестер")
    print("Данные загружены:", game2.player.name, "Уровень:", game2.player.level)
    
    print("🎉 Интеграционный тест завершен!")

if __name__ == "__main__":
    test_integration()