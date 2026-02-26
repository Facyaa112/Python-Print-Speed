import random
import time
import json
import os
from datetime import datetime


class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    END = '\033[0m'
    BOLD = '\033[1m'


class TypingTrainer:
    def __init__(self):
        self.texts = self.load_texts()
        self.stats = self.load_stats()
        self.difficulty = "medium"
        self.duration = 60

    def load_texts(self):
        default_texts = {
            "easy": ["Привет мир", "Я учусь печатать", "Слепая печать"],
            "medium": ["Программирование это искусство", "Python учить легко"],
            "hard": ["Слепая печать требует постоянной практики и терпения"]
        }

        try:
            if os.path.exists('texts.json') and os.path.getsize('texts.json') > 0:
                with open('texts.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
            return default_texts
        except:
            return default_texts

    def save_texts(self):
        """Сохранение текстов"""
        try:
            with open('texts.json', 'w', encoding='utf-8') as f:
                json.dump(self.texts, f, ensure_ascii=False, indent=2)
        except:
            pass

    def load_stats(self):
        """Загрузка статистики"""
        try:
            if os.path.exists('progress.json') and os.path.getsize('progress.json') > 0:
                with open('progress.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if isinstance(data, dict) and 'results' in data:
                        return data
            return {'results': []}
        except:
            return {'results': []}

    def save_stats(self):
        """Сохранение статистики"""
        try:
            with open('progress.json', 'w', encoding='utf-8') as f:
                json.dump(self.stats, f, ensure_ascii=False, indent=2)
        except:
            pass

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def header(self):
        self.clear()
        print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 50}{Colors.END}")
        print(f"{Colors.BOLD}ТРЕНАЖЕР СЛЕПОЙ ПЕЧАТИ".center(50))
        print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 50}{Colors.END}\n")

    def menu(self):
        print(f"{Colors.BOLD}МЕНЮ:{Colors.END}")
        print(f"1. Начать тренировку")
        print(f"2. Выбрать сложность")
        print(f"3. Выбрать время")
        print(f"4. Статистика")
        print(f"5. Добавить текст")
        print(f"6. Рекорды")
        print(f"7. Сброс статистики")
        print(f"0. Выход")

    # ===== НАСТРОЙКИ =====
    def set_difficulty(self):
        print(f"\nСложность:")
        print("1. Легкий")
        print("2. Средний")
        print("3. Сложный")

        while True:
            choice = input("Выбор (1-3): ")
            if choice == '1':
                self.difficulty = "easy"
                break
            elif choice == '2':
                self.difficulty = "medium"
                break
            elif choice == '3':
                self.difficulty = "hard"
                break

    def set_time(self):
        print(f"\nВремя:")
        print("1. 15 сек")
        print("2. 30 сек")
        print("3. 60 сек")
        print("4. 120 сек")
        print("5. Свое")

        times = {'1': 15, '2': 30, '3': 60, '4': 120}
        while True:
            choice = input("Выбор: ")
            if choice in times:
                self.duration = times[choice]
                break
            elif choice == '5':
                try:
                    t = int(input("Секунд: "))
                    if t > 0:
                        self.duration = t
                        break
                except:
                    pass

    # ===== ТЕКСТЫ =====
    def get_text(self):
        try:
            return random.choice(self.texts[self.difficulty])
        except:
            return "Привет мир"

    def add_text(self):
        self.header()
        print("ДОБАВЛЕНИЕ ТЕКСТА\n")

        print("Выберите сложность:")
        self.set_difficulty()

        print("\nВведите текст (пустая строка = выход):")
        lines = []
        while True:
            line = input()
            if not line:
                break
            lines.append(line)

        if lines:
            text = ' '.join(lines)
            self.texts[self.difficulty].append(text)
            self.save_texts()
            print(f"{Colors.GREEN}Текст добавлен!{Colors.END}")

        input("\nEnter для продолжения...")

    # ===== ТЕСТ =====
    def run_test(self):
        self.header()
        text = self.get_text()

        print(f"Сложность: {self.difficulty}")
        print(f"Время: {self.duration} сек\n")
        print(f"{Colors.YELLOW}Текст:{Colors.END}")
        print(f"{Colors.BOLD}{text}{Colors.END}\n")

        input("Enter для старта...")

        self.header()
        print(f"{Colors.YELLOW}Печатайте:{Colors.END}")
        print(f"{Colors.BOLD}{text}{Colors.END}\n")

        start = time.time()
        user_text = input("> ")
        elapsed = time.time() - start

        # Считаем результаты
        correct = 0
        for i, ch in enumerate(user_text):
            if i < len(text) and ch == text[i]:
                correct += 1

        accuracy = (correct / max(len(text), 1)) * 100
        speed = int(len(user_text) / (elapsed / 60)) if elapsed > 0 else 0
        mistakes = len(user_text) - correct

        # Показываем результаты
        print(f"\n{Colors.BOLD}РЕЗУЛЬТАТЫ:{Colors.END}")
        print(f"Время: {elapsed:.1f} сек")
        print(f"Скорость: {speed} зн/мин")
        print(f"Точность: {accuracy:.1f}%")
        print(f"Ошибок: {mistakes}")

        # Сохраняем
        self.stats['results'].append({
            'date': datetime.now().isoformat(),
            'difficulty': self.difficulty,
            'speed': speed,
            'accuracy': accuracy,
            'time': elapsed
        })
        self.save_stats()

        input("\nEnter для продолжения...")

    # ===== СТАТИСТИКА =====
    def show_stats(self):
        self.header()
        print("СТАТИСТИКА\n")

        results = self.stats.get('results', [])
        if not results:
            print("Пока нет результатов")
            input("\nEnter для продолжения...")
            return

        # Общая статистика
        total = len(results)
        speeds = [r.get('speed', 0) for r in results]
        accuracies = [r.get('accuracy', 0) for r in results]

        avg_speed = sum(speeds) / total
        avg_acc = sum(accuracies) / total
        best_speed = max(results, key=lambda x: x.get('speed', 0))
        best_acc = max(results, key=lambda x: x.get('accuracy', 0))

        print(f"Всего тестов: {total}")
        print(f"Средняя скорость: {avg_speed:.1f} зн/мин")
        print(f"Средняя точность: {avg_acc:.1f}%")
        print(f"Лучшая скорость: {best_speed.get('speed', 0)} зн/мин")
        print(f"Лучшая точность: {best_acc.get('accuracy', 0)}%\n")

        # Последние 10 тестов
        print("Последние тесты:")
        for r in results[-10:]:
            # Безопасно получаем значения
            date = r.get('date', '2000-01-01T00:00')[:16].replace('T', ' ')
            diff = r.get('difficulty', '?')
            speed = r.get('speed', 0)
            acc = r.get('accuracy', 0)
            print(f"{date} | {diff} | {speed} зн/мин | {acc:.1f}%")

        input("\nEnter для продолжения...")

    def show_records(self):
        self.header()
        print("РЕКОРДЫ\n")

        results = self.stats.get('results', [])
        if not results:
            print("Пока нет результатов")
            input("\nEnter для продолжения...")
            return

        # Топ по скорости
        top_speed = sorted(results, key=lambda x: x.get('speed', 0), reverse=True)[:3]
        print("ТОП-3 ПО СКОРОСТИ:")
        for i, r in enumerate(top_speed, 1):
            speed = r.get('speed', 0)
            date = r.get('date', '')[:10]
            acc = r.get('accuracy', 0)
            print(f"{i}. {speed} зн/мин - {date} ({acc:.1f}%)")

        # Топ по точности
        top_acc = sorted(results, key=lambda x: x.get('accuracy', 0), reverse=True)[:3]
        print("\nТОП-3 ПО ТОЧНОСТИ:")
        for i, r in enumerate(top_acc, 1):
            acc = r.get('accuracy', 0)
            date = r.get('date', '')[:10]
            speed = r.get('speed', 0)
            print(f"{i}. {acc:.1f}% - {date} ({speed} зн/мин)")

        input("\nEnter для продолжения...")

    def reset_stats(self):
        self.header()
        print("СБРОС СТАТИСТИКИ\n")
        print("Вы уверены?")

        if input("Введите 'ДА' для подтверждения: ") == 'ДА':
            self.stats = {'results': []}
            self.save_stats()
            print(f"{Colors.GREEN}Статистика сброшена{Colors.END}")
        else:
            print(f"{Colors.YELLOW}Отмена{Colors.END}")

        input("\nEnter для продолжения...")

    # ===== ГЛАВНЫЙ ЦИКЛ =====
    def run(self):
        while True:
            self.header()
            self.menu()

            print(f"\nТекущие: {self.difficulty}, {self.duration} сек")
            choice = input("\nВыбор: ")

            if choice == '1':
                self.run_test()
            elif choice == '2':
                self.set_difficulty()
            elif choice == '3':
                self.set_time()
            elif choice == '4':
                self.show_stats()
            elif choice == '5':
                self.add_text()
            elif choice == '6':
                self.show_records()
            elif choice == '7':
                self.reset_stats()
            elif choice == '0':
                print(f"\n{Colors.GREEN}До свидания!{Colors.END}")
                break


if __name__ == "__main__":
    trainer = TypingTrainer()
    trainer.run()