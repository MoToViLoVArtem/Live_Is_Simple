import cv2
import sys
import os

def test_camera_simple():
    """Простой тест камеры без MediaPipe"""
    print("📹 Простой тест камеры...")
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Камера не доступна!")
        return False
    
    print("✅ Камера открыта успешно!")
    
    # Пробуем прочитать несколько кадров
    for i in range(5):
        ret, frame = cap.read()
        if ret:
            print(f"✅ Кадр {i+1} прочитан успешно")
            # Покажем размер кадра
            if i == 0:
                print(f"Размер кадра: {frame.shape}")
        else:
            print(f"❌ Ошибка чтения кадра {i+1}")
    
    cap.release()
    print("✅ Простой тест камеры завершен!")
    return True

def test_mediapipe_import():
    """Тест импорта MediaPipe"""
    print("🔍 Тестируем импорт MediaPipe...")
    try:
        import mediapipe as mp
        print(f"✅ MediaPipe импортирован, версия: {mp.__version__}")
        print(f"✅ Путь к MediaPipe: {mp.__path__[0]}")
        return True
    except Exception as e:
        print(f"❌ Ошибка импорта MediaPipe: {e}")
        return False

def test_with_real_movements():
    """Тест с реальными движениями"""
    try:
        from exercise_tracker import RealExerciseTracker
        print("🎯 Тестируем трекер с реальными движениями...")
        print("💪 Сделайте несколько отжиманий перед камерой!")
        
        tracker = RealExerciseTracker()
        result = tracker.start_real_tracking(max_duration=15)  # 15 секунд
        print(f"✅ Результат: {result} отжиманий")
        
        if result > 0:
            print("🎉 Трекер работает и распознает движения!")
        else:
            print("🔍 Трекер не распознал движения. Возможные причины:")
            print("   - Слишком далеко от камеры")
            print("   - Недостаточное освещение")
            print("   - Нужна калибровка углов")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

# Добавьте этот тест в ваш файл

if __name__ == "__main__":
    print("=" * 50)
    print("ТЕСТ СИСТЕМЫ КОМПЬЮТЕРНОГО ЗРЕНИЯ")
    print("=" * 50)
    
    # Тест 1: Базовая камера
    print("\n1. Тестируем камеру...")
    camera_ok = test_camera_simple()
    
    if camera_ok:
        # Тест 2: Импорт MediaPipe
        print("\n2. Тестируем MediaPipe...")
        mediapipe_ok = test_mediapipe_import()
        
        if mediapipe_ok:
            # Тест 3: Короткий тест трекера
            print("\n3. Тестируем трекер...")
            test_with_real_movements()
        else:
            print("❌ MediaPipe не импортируется, проверьте установку")
    else:
        print("❌ Камера не работает, проверьте подключение")

        