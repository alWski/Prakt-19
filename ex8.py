class MorseMsg:
    """The class of a message encoded in Morse code"""

    ENG_MORSE = {
        '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
        '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
        '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
        '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
        '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
        '--..': 'Z'
    }

    RU_MORSE = {
        '.-': 'А', '-...': 'Б', '.--': 'В', '--.': 'Г', '-..': 'Д',
        '.': 'Е', '...-': 'Ж', '--..': 'З', '..': 'И', '.---': 'Й',
        '-.-': 'К', '.-..': 'Л', '--': 'М', '-.': 'Н', '---': 'О',
        '.--.': 'П', '.-.': 'Р', '...': 'С', '-': 'Т', '..-': 'У',
        '..-.': 'Ф', '....': 'Х', '-.-.': 'Ц', '---.': 'Ч', '----': 'Ш',
        '--.-': 'Щ', '--.--': 'Ъ', '-.--': 'Ы', '-..-': 'Ь', '..-..': 'Э',
        '..--': 'Ю', '.-.-': 'Я'
    }

    ENG_VOWELS = 'AEIOUY'
    RU_VOWELS = 'АЕЁИОУЫЭЮЯ'

    def __init__(self, message: str) -> None:
        self.message = message

    def __str__(self) -> str:
        return self.message

    def __repr__(self) -> str:
        return self.__str__()

    def eng_decode(self) -> str:
        letters = self.message.split()
        return ''.join(self.ENG_MORSE[letter] for letter in letters)

    def ru_decode(self) -> str:
        letters = self.message.split()
        return ''.join(self.RU_MORSE[letter] for letter in letters)

    def get_vowels(self, lang: str) -> list[str]:
        if lang == 'eng':
            decoded = self.eng_decode()
            vowels = self.ENG_VOWELS
        else:
            decoded = self.ru_decode()
            vowels = self.RU_VOWELS
        return [letter for letter in decoded if letter in vowels]

    def get_consonants(self, lang: str) -> list[str]:
        if lang == 'eng':
            decoded = self.eng_decode()
            vowels = self.ENG_VOWELS
        else:
            decoded = self.ru_decode()
            vowels = self.RU_VOWELS
        return [letter for letter in decoded if letter not in vowels]
