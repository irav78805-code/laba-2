from dataclasses import dataclass
from datetime import time
import uuid

@dataclass
class Classroom:
    number: str
    capacity: int

class Event:
    def __init__(self, title: str, start: time, end: time, room: Classroom):
        self.id = str(uuid.uuid4())[:8]
        self._start = start
        self.room = room
        self.title = title
        self.end = end

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        if len(value) < 3:
            raise ValueError("Назва предмета повинна містити хоча б 3 символи!")
        self._title = value

    @property
    def end(self) -> time:
        return self._end

    @end.setter
    def end(self, value: time):
        if value <= self._start:
            raise ValueError("Подія не може закінчуватися раніше її початку!")
        self._end = value

# Класи-нащадки
class Lecture(Event):
    def __str__(self): return f"Лекція: {self.title}"

class Practice(Event):
    def __str__(self): return f"Практика: {self.title}"

class Exam(Event):
    def __str__(self): return f"Екзамен: {self.title}"

if __name__ == "__main__":
    print("--- Система створення розкладу ---")

    try:
        # Вибір типу події
        print("Оберіть тип події: 1 - Лекція, 2 - Практика, 3 - Екзамен")
        choice = input("Ваш вибір: ")

        event_name = input("Введіть назву дисципліни: ")
        room_num = input("Введіть номер аудиторії: ")
        
        print("Введіть час початку (наприклад 8 30):")
        h1, m1 = map(int, input().split())
        
        print("Введіть час закінчення (наприклад 10 0):")
        h2, m2 = map(int, input().split())

        my_room = Classroom(room_num, 30)

        # Створюємо об'єкт залежно від вибору
        if choice == "1":
            my_event = Lecture(event_name, time(h1, m1), time(h2, m2), my_room)
        elif choice == "2":
            my_event = Practice(event_name, time(h1, m1), time(h2, m2), my_room)
        elif choice == "3":
            my_event = Exam(event_name, time(h1, m1), time(h2, m2), my_room)
        else:
            print("Невірний вибір, створюю звичайну Подію.")
            my_event = Event(event_name, time(h1, m1), time(h2, m2), my_room)

        print(f"\nОб'єкт успішно створено!")
        print(f"Тип: {type(my_event).__name__}") # Покаже назву класу (Lecture/Practice/Exam)
        print(f"Назва: {my_event.title} (ID: {my_event.id})")

        print("\n--- Внутрішній стан об'єкта ---")
        print(vars(my_event))

        # Краш-тест
        print(f"\nСпроба змінити назву на коротку...")
        my_event.title = "Ф"

    except ValueError as e:
        print(f"Помилка: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")