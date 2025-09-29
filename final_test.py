from exercise_tracker import RealExerciseTracker

def full_system_test():
    print("🎯 ПОЛНЫЙ ТЕСТ СИСТЕМЫ")
    print("=" * 50)
    
    # Создаем трекер
    tracker = RealExerciseTracker()
    
    # Тест 1: Калибровка
    print("\n1. 🔧 КАЛИБРОВКА")
    print("Определим ваши углы для отжиманий...")
    calib_angle = tracker.calibration_mode()
    
    if calib_angle:
        print(f"✅ Калибровка завершена. Ваш угол: {calib_angle:.1f}°")
    else:
        print("❌ Калибровка не удалась, используем стандартные значения")
    
    # Тест 2: Тренировка
    print("\n2. 💪 ТРЕНИРОВКА")
    print("Сделайте 5-10 отжиманий перед камерой за 20 секунд")
    print("Камера запустится через 3 секунды...")
    
    import time
    for i in range(3, 0, -1):
        print(f"⏱️ {i}...")
        time.sleep(1)
    
    result = tracker.start_real_tracking(max_duration=20)
    
    # Тест 3: Результаты
    print("\n3. 📊 РЕЗУЛЬТАТЫ")
    print(f"✅ Система насчитала: {result} отжиманий")
    
    if result > 0:
        print("🎉 ПОЗДРАВЛЯЕМ! Система работает корректно!")
        print("Теперь можно интегрировать с игровой механикой")
    else:
        print("🔍 Система не распознала движения. Рекомендации:")
        print("   - Убедитесь, что вы в хорошо освещенном месте")
        print("   - Расположитесь так, чтобы вся верхняя часть тела была видна")
        print("   - Попробуйте сделать более четкие движения")

if __name__ == "__main__":
    full_system_test()