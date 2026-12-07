import string



class Alphabet:
#Базовий клас, що описує алфавіт.

    def __init__(self, lang: str, letters: list[str] | str):
        self.lang = lang
        self.letters = list(letters)

    def print(self) -> None:
        """Виводить усі літери алфавіту на екран."""
        print(" ".join(self.letters))

    def letters_num(self) -> int:
        """Повертає кількість літер у алфавіті."""
        return len(self.letters)



class EngAlphabet(Alphabet):
#Клас англійського алфавіту, що успадковує Alphabet.

    _letters_num: int = 26

    def __init__(self):
        super().__init__("En", list(string.ascii_uppercase))

    def s_en_letter(self, letter: str) -> bool:
    #Визначає, чи належить літера англійському алфавіту
        if not isinstance(letter, str) or len(letter) != 1:
            return False
        return letter.upper() in self.letters

    def letters_num(self) -> int:
    #Повертає значення статичного атрибута _letters_num.
        return self._letters_num

    @staticmethod
    def example() -> str:
    #Повертає приклад тексту англійською мовою.
        return "Hello ,its ABC homework."



if __name__ == "__main__":
    # 1. Створення об'єкта класу EngAlphabet
    eng_alphabet = EngAlphabet()

    # 2. Виведення літер алфавіту
    print("Літери англійського алфавіту:")
    eng_alphabet.print()

    # 3. Виведення кількості літер у алфавіті
    print("Кількість літер:", eng_alphabet.letters_num())

    # 4. Перевірка літери 'F'
    print("Чи належить 'F' англійському алфавіту?", eng_alphabet.s_en_letter("F"))

    # 5. Перевірка літери 'Щ'
    print("Чи належить 'Щ' англійському алфавіту?", eng_alphabet.s_en_letter("Щ"))

    # 6. Виведення прикладу тексту англійською мовою
    print("Приклад тексту:", EngAlphabet.example())