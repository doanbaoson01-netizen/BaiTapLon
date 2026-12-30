
from classic.base_cipher import BaseCipher


class TranspositionCipher(BaseCipher):

    def _validate_key(self, key):
        if isinstance(key, str):
            try:
                key = [
                    int(item.strip())
                    for item in key.split(",")
                ]
            except ValueError:
                raise ValueError(
                    "Transposition key must be comma-separated integers, e.g. 2,3,1."
                )

        if not isinstance(key, (list, tuple)):
            raise ValueError("Transposition key must be a list or comma-separated string.")

        if not key or any(not isinstance(item, int) for item in key):
            raise ValueError("Transposition key must contain integers.")

        if sorted(key) != list(range(1, len(key) + 1)):
            raise ValueError("Transposition key must be a permutation starting from 1.")

        return list(key)

    def encrypt(self, plaintext: str, key) -> str:
        key = self._validate_key(key)
        columns = len(key)

        result = ""

        for column in key:
            for position in range(column - 1, len(plaintext), columns):
                result += plaintext[position]

        return result

    def decrypt(self, ciphertext: str, key) -> str:
        key = self._validate_key(key)
        columns = len(key)
        length = len(ciphertext)

        if length == 0:
            return ""

        rows = (length + columns - 1) // columns
        remainder = length % columns

        column_lengths = [
            rows if remainder == 0 or column < remainder else rows - 1
            for column in range(columns)
        ]

        grid = [""] * length
        position = 0

        for column in key:
            index = column - 1
            count = column_lengths[index]

            column_text = ciphertext[position:position + count]
            position += count

            for row, char in enumerate(column_text):
                grid[row * columns + index] = char

        return "".join(grid)
