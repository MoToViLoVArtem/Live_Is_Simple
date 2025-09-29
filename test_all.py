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

def test_camera_fixed():
    """Тест с исправленным трекером"""
    try:
        from exercise_tracker import RealExerciseTracker
        print("🎯 Тестируем исправленный трекер...")
        
        tracker = RealExerciseTracker()
        result = tracker.start_real_tracking(max_duration=10)  # Тест на 10 секунд
        print(f"✅ Трекер завершил работу. Результат: {result} отжиманий")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в трекере: {e}")
        return False

if __name__ == "__main__":
    print("1. Простой тест камеры")
    if test_camera_simple():
        print("\n2. Тест с MediaPipe")
        test_camera_fixed()
    else:
        print("❌ Не удалось запустить камеру, проверьте подключение")