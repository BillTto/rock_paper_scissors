# Игра "Камень–Ножницы–Бумага"
# Основной файл с логикой игры
# Здесь реализована игровая логика:
#  - выбор компьютера
#  - ввод пользователя (c валидацией)
#  - определение победителя
#  - подсчёт очков
#  - основной игровой цикл

import random


def computer_choice():
    """Возвращает случайный ход компьютера."""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)


def user_choice():
    """
    Запрашивает ход у игрока и валидирует ввод.
    Возвращает 'rock' | 'paper' | 'scissors'
    """
    valid = {"rock", "paper", "scissors"}
    while True:
        user_input = input("Введите ваш ход (rock / paper / scissors): ").lower().strip()
        if user_input in valid:
            return user_input
        print("Неверный ввод. Допустимые варианты: rock, paper, scissors. Попробуйте ещё раз.")


def winner(user, computer):
    """
    Определяем победителя по ходу user/computer:
    возвращает 'user' / 'computer' / 'draw'
    """
    if user == computer:
        return "draw"

    # Варианты, когда выигрывает игрок
    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "user"

    # Иначе выигрывает компьютер
    return "computer"


# --- Система подсчёта очков ---
class ScoreBoard:
    def __init__(self):
        self.user_wins = 0
        self.computer_wins = 0
        self.draws = 0

    def update(self, result: str):
        """result: 'user' | 'computer' | 'draw'"""
        if result == 'user':
            self.user_wins += 1
        elif result == 'computer':
            self.computer_wins += 1
        else:
            self.draws += 1

    def show(self):
        print(f"\nСчёт: Игрок {self.user_wins} — Компьютер {self.computer_wins} (ничьи: {self.draws})\n")

    def save(self, path="scores.json"):
        """Сохраняем счёт в файл JSON (опционально по заданию)."""
        import json, os
        data = {
            "user_wins": self.user_wins,
            "computer_wins": self.computer_wins,
            "draws": self.draws,
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        # просто чтоб было видно, куда сохранили
        print(f"(Счёт сохранён в {os.path.abspath(path)})")


def main():
    sb = ScoreBoard()
    try:
        while True:
            user = user_choice()               # ход игрока
            computer = computer_choice()        # ход компьютера
            print(f"Компьютер выбрал: {computer}")

            result = winner(user, computer)     # кто победил?
            if result == "draw":
                print("Ничья!")
            elif result == "user":
                print("Ты выиграл!")
            else:
                print("Компьютер выиграл!")

            sb.update(result)
            sb.show()

            # спрашиваем, хочет ли игрок продолжать (валидация yes/no)
            while True:
                again = input("Сыграем ещё? (yes/no): ").lower().strip()
                if again in {"yes", "no"}:
                    break
                print('Введи "yes" или "no".')
            if again != "yes":
                break

        # опционально — сохраним счёт перед выходом
        try:
            sb.save("scores.json")
        except Exception:
            pass

    except KeyboardInterrupt:
        print("\nВыход из игры. Пока!")


if __name__ == "__main__":
    main()