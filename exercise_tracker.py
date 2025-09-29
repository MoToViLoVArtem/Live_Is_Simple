import cv2
import mediapipe as mp
import numpy as np
import os
import tempfile
from datetime import datetime
import time

class RealExerciseTracker:
    def __init__(self):
        # Создаем временную директорию без кириллицы для MediaPipe
        self.temp_dir = tempfile.mkdtemp()
        self.original_cwd = os.getcwd()
        
        # Переходим во временную директорию перед инициализацией MediaPipe
        os.chdir(self.temp_dir)
        
        try:
            self.mp_pose = mp.solutions.pose
            self.mp_drawing = mp.solutions.drawing_utils
            self.pose = self.mp_pose.Pose(
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5
            )
            self.pushup_count = 0
            self.pushup_state = "up"
            self.squat_count = 0  # ДОБАВЛЕНО
            self.squat_state = "up"  # ДОБАВЛЕНО
            self.is_tracking = False
            print("✅ MediaPipe инициализирован в временной директории")
        except Exception as e:
            # Возвращаемся обратно в случае ошибки
            os.chdir(self.original_cwd)
            raise e
        finally:
            # Всегда возвращаемся в оригинальную директорию после инициализации
            os.chdir(self.original_cwd)
    
    def __del__(self):
        """Очистка временной директории при удалении объекта"""
        if hasattr(self, 'temp_dir'):
            import shutil
            try:
                shutil.rmtree(self.temp_dir)
            except:
                pass
    
    def calculate_angle(self, a, b, c):
        """Вычисляем угол между тремя точками"""
        a = np.array(a)
        b = np.array(b)
        c = np.array(c)
        
        radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
        angle = np.abs(radians * 180.0 / np.pi)
        
        if angle > 180.0:
            angle = 360 - angle
            
        return angle
    
    def count_pushups(self, frame):
        """Считаем отжимания на основе позы тела"""
        try:
            # Временно переходим в директорию без кириллицы для обработки
            original_cwd = os.getcwd()
            os.chdir(self.temp_dir)
            
            # Конвертируем BGR в RGB
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            
            # Детекция позы
            results = self.pose.process(image)
            
            # Обратно в BGR для отрисовки
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            
            if results.pose_landmarks:
                # Рисуем landmarks  # ИСПРАВЛЕН ОТСТУП
                self.mp_drawing.draw_landmarks(
                    image, results.pose_landmarks, self.mp_pose.POSE_CONNECTIONS)
                
                # Получаем ключевые точки  # ИСПРАВЛЕН ОТСТУП
                landmarks = results.pose_landmarks.landmark
                
                # Координаты для угла локтя (отжимания) - пробуем оба локтя
                for side in ['LEFT', 'RIGHT']:
                    try:
                        shoulder = [landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_SHOULDER').value].x,
                                   landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_SHOULDER').value].y]
                        elbow = [landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_ELBOW').value].x,
                                landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_ELBOW').value].y]
                        wrist = [landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_WRIST').value].x,
                                landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_WRIST').value].y]
                        
                        # Вычисляем угол
                        angle = self.calculate_angle(shoulder, elbow, wrist)
                        
                        # Улучшенная логика подсчета отжиманий
                        if angle > 160:  # Рука выпрямлена
                            self.pushup_state = "up"
                        elif angle < 70:  # Рука согнута (более чувствительный порог)
                            if self.pushup_state == "up":
                                self.pushup_state = "down"
                                self.pushup_count += 1
                                print(f"🎯 Отжимание #{self.pushup_count} засчитано! Угол: {int(angle)}°")
                        
                        # Отображаем информацию на кадре
                        y_offset = 30 if side == 'LEFT' else 90
                        cv2.putText(image, f'{side} Угол: {int(angle)}', 
                                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                        
                    except Exception as e:
                        print(f"Ошибка обработки {side} стороны: {e}")
                
                # Общая информация  # ИСПРАВЛЕН ОТСТУП
                cv2.putText(image, f'Отжимания: {self.pushup_count}', 
                           (10, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(image, f'Состояние: {self.pushup_state}', 
                           (10, 190), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(image, 'Инструкция: Делайте отжимания перед камерой', 
                           (10, 230), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Возвращаемся в оригинальную директорию
            os.chdir(original_cwd)
            return image, self.pushup_count
            
        except Exception as e:
            # Возвращаемся в оригинальную директорию даже при ошибке
            os.chdir(original_cwd)
            print(f"❌ Ошибка в count_pushups: {e}")
            return frame, self.pushup_count
    def count_plank(self, frame):
        """Таймер планки с проверкой стабильности позы"""
        # Логика для планки
        pass

    def count_jumping_jacks(self, frame):
        """Подсчет прыжков джампинг джекс"""
        # Логика для прыжков
        pass
    def count_squats(self, frame):
        """Считаем приседания на основе угла в колене"""
        try:
            original_cwd = os.getcwd()
            os.chdir(self.temp_dir)
            
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = self.pose.process(image)
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            
            if results.pose_landmarks:
                self.mp_drawing.draw_landmarks(image, results.pose_landmarks, self.mp_pose.POSE_CONNECTIONS)
                landmarks = results.pose_landmarks.landmark
                
                for side in ['LEFT', 'RIGHT']:
                    try:
                        hip = [landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_HIP').value].x,
                              landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_HIP').value].y]
                        knee = [landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_KNEE').value].x,
                               landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_KNEE').value].y]
                        ankle = [landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_ANKLE').value].x,
                                landmarks[getattr(self.mp_pose.PoseLandmark, f'{side}_ANKLE').value].y]
                        
                        angle = self.calculate_angle(hip, knee, ankle)
                        
                        # Логика для приседаний
                        if angle > 160:
                            self.squat_state = "up"
                        elif angle < 90:
                            if self.squat_state == "up":
                                self.squat_state = "down"
                                self.squat_count += 1
                                print(f"🎯 Приседание #{self.squat_count} засчитано!")
                        
                        y_offset = 30 if side == 'LEFT' else 90
                        cv2.putText(image, f'{side} Угол: {int(angle)}', 
                                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
                        
                    except Exception as e:
                        print(f"Ошибка обработки {side} стороны: {e}")
                
                cv2.putText(image, f'Приседания: {self.squat_count}', 
                           (10, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
            
            os.chdir(original_cwd)
            return image, self.squat_count
            
        except Exception as e:
            os.chdir(original_cwd)
            print(f"❌ Ошибка в count_squats: {e}")
            return frame, self.squat_count

    def calibration_mode(self):
        """Режим калибровки для настройки параметров"""
        print("🔧 Режим калибровки запущен...")
        print("💪 Примите положение для отжиманий (верхняя позиция)")
        input("Нажмите Enter когда готовы...")
        
        cap = cv2.VideoCapture(0)
        angles = []
        
        for i in range(30):  # Собираем 30 кадров
            ret, frame = cap.read()
            if ret:
                frame = cv2.flip(frame, 1)
                image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = self.pose.process(image)
                
                if results.pose_landmarks:
                    landmarks = results.pose_landmarks.landmark
                    # Вычисляем угол для левой руки
                    shoulder = [landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                               landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                    elbow = [landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].x,
                            landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                    wrist = [landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].x,
                            landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].y]
                    
                    angle = self.calculate_angle(shoulder, elbow, wrist)
                    angles.append(angle)
                    print(f"Кадр {i+1}: Угол = {angle:.1f}°")
        
        cap.release()
        
        if angles:
            avg_angle = sum(angles) / len(angles)
            print(f"📊 Средний угол в верхней позиции: {avg_angle:.1f}°")
            return avg_angle
        return None
    
    def start_real_tracking(self, exercise_type="pushups", max_duration=30):
        """Запуск реального отслеживания через камеру с ограничением по времени"""
        print(f"🎯 Начинаем отслеживание {exercise_type} через камеру...")
        print(f"⏰ Максимальное время: {max_duration} секунд")
        print("📹 Камера запускается... Нажмите 'q' для выхода")
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Не удалось открыть камеру!")
            return 0
        
        # Сбрасываем счетчики в зависимости от типа упражнения
        if exercise_type == "pushups":
            self.pushup_count = 0
            self.pushup_state = "up"
            print("🔧 Режим: ОТЖИМАНИЯ")
        elif exercise_type == "squats":
            self.squat_count = 0
            self.squat_state = "up"
            print("🔧 Режим: ПРИСЕДАНИЯ")
        else:
            print(f"❌ Неизвестный тип упражнения: {exercise_type}")
            return 0
        
        self.is_tracking = True
        start_time = time.time()
        
        while self.is_tracking:
            # Проверяем время выполнения
            if time.time() - start_time > max_duration:
                print("⏰ Время тестирования истекло")
                break
                
            ret, frame = cap.read()
            if not ret:
                print("❌ Ошибка чтения кадра")
                break
                
            # Отражаем изображение для зеркального отображения
            frame = cv2.flip(frame, 1)
            
            # Обрабатываем кадр в зависимости от типа упражнения
            if exercise_type == "pushups":
                processed_frame, count = self.count_pushups(frame)
                current_count = self.pushup_count
            elif exercise_type == "squats":
                processed_frame, count = self.count_squats(frame)
                current_count = self.squat_count
            
            # Показываем результат
            cv2.imshow('Exercise Tracker - Нажмите Q для выхода', processed_frame)
            
            # Выход по нажатию 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # ВЫНЕСЕНО ИЗ count_squats - ЭТО ДОЛЖНО БЫТЬ ЗДЕСЬ
        cap.release()
        cv2.destroyAllWindows()
        self.is_tracking = False
        
        # Возвращаем правильное количество
        if exercise_type == "pushups":
            result_count = self.pushup_count
            print(f"✅ Тренировка завершена! Выполнено отжиманий: {result_count}")
        elif exercise_type == "squats":
            result_count = self.squat_count
            print(f"✅ Тренировка завершена! Выполнено приседаний: {result_count}")
        else:
            result_count = 0
        
        return result_count