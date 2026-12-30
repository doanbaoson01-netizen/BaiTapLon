
from classic.base_cipher import BaseCipher


class PlayfairCipher(BaseCipher):

    def _create_matrix(self, key: str):
        if not isinstance(key, str) or not key.isalpha() or not key.isascii():
            raise ValueError("Playfair key must contain English letters only.")

        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

        characters = []

        for char in key + alphabet:
            if char not in characters:
                characters.append(char)

        return [
            characters[i:i + 5]
            for i in range(0, 25, 5)
        ]

    def _prepare_text(self, text: str):
        text = "".join(
            char.upper()
            for char in text
            if char.isascii() and char.isalpha()
        ).replace("J", "I")

        pairs = []
        i = 0

        while i < len(text):
            first = text[i]

            if i + 1 >= len(text):
                second = "X"
                i += 1
            elif first == text[i + 1]:
                second = "X"
                i += 1
            else:
                second = text[i + 1]
                i += 2

            pairs.append(first + second)

        return pairs

    def _find_position(self, matrix, char):
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == char:
                    return row, col

        raise ValueError(f"Character {char} not found in Playfair matrix.")

    def _process_pair(self, matrix, pair, decrypt=False):
        row1, col1 = self._find_position(matrix, pair[0])
        row2, col2 = self._find_position(matrix, pair[1])

        direction = -1 if decrypt else 1

        if row1 == row2:
            return (
                matrix[row1][(col1 + direction) % 5]
                + matrix[row2][(col2 + direction) % 5]
            )

        if col1 == col2:
            return (
                matrix[(row1 + direction) % 5][col1]
                + matrix[(row2 + direction) % 5][col2]
            )

        return matrix[row1][col2] + matrix[row2][col1]

    def encrypt(self, plaintext: str, key: str) -> str:
        matrix = self._create_matrix(key)
        pairs = self._prepare_text(plaintext)

        return "".join(
            self._process_pair(matrix, pair)
            for pair in pairs
        )

    def decrypt(self, ciphertext: str, key: str) -> str:
        matrix = self._create_matrix(key)

        text = "".join(
            char.upper()
            for char in ciphertext
            if char.isascii() and char.isalpha()
        ).replace("J", "I")

        if len(text) % 2 != 0:
            raise ValueError("Playfair ciphertext must contain an even number of letters.")

        result = ""

        for i in range(0, len(text), 2):
            pair = text[i:i + 2]
            result += self._process_pair(matrix, pair, decrypt=True)

        return result
