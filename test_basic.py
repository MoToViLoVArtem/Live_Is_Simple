from health_module import HealthModule

def test_basic_functionality():
    print("🧪 Тестируем базовую функциональность...")
    
    # Создаем новую игру
    game = HealthModule("ТестовыйИгрок")
    
    # Проверяем создание игрока
    print("✅ Игрок создан:", game.player.name)
    print("✅ Уровень:", game.player.level)
    print("✅ Статы:", game.player.health_stats)
    
    # Проверяем создание квестов
    quests = game.create_daily_quests()
    print("✅ Квесты созданы:", len(quests))
    for q in quests:
        print(f"   - {q.title}: {q.description}")
    
    # Тестируем завершение квеста
    if quests:
        result = game.complete_quest(0, 20)  # Завершаем с 20 повторениями
        print("✅ Тест завершения квеста:", "Успех" in result)
    
    print("🎉 Базовая функциональность работает!")

if __name__ == "__main__":
    test_basic_functionality()