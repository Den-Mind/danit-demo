import random


def get_user_guess(attempt_number: int, max_attempts: int) -> int:
    #Отримує від користувача коректне ціле число від 1 до 100.
    while True:
        raw_input = input(
            f"Спроба {attempt_number}/{max_attempts}. Введіть число від 1 до 100: "
        ).strip()
        try:
            guess = int(raw_input)
            if 1 <= guess <= 100:
                return guess
            print("Число має бути в межах від 1 до 100. Спробуйте ще раз.")
        except ValueError:
            print("Будь ласка, введіть коректне ціле число.")


def play_guessing_game(max_attempts: int = 5) -> None:
    #Генерує випадкове число від 1 до 100 і запускає цикл гри
    secret_number = random.randint(1, 100)

    for attempt in range(1, max_attempts + 1):
        guess = get_user_guess(attempt, max_attempts)

        if guess == secret_number:
            print("Вітаємо! Ви вгадали правильне число.")
            return
        elif guess > secret_number:
            print("Занадто високо")
        else:
            print("Занадто низько")

    print(
        f"Вибачте, у вас закінчилися спроби. Правильний номер був {secret_number}"
    )


if __name__ == "__main__":
    play_guessing_game()