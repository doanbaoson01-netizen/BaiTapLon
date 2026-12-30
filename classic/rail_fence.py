
from classic.base_cipher import BaseCipher


class RailFenceCipher(BaseCipher):

    def _validate_key(self, key):
        if not isinstance(key, int) or key < 2:
            raise ValueError("Rail Fence key must be an integer greater than or equal to 2.")

    def encrypt(self, plaintext: str, key: int) -> str:
        self._validate_key(key)

        if not plaintext:
            return ""

        rails = [""] * key
        row = 0
        direction = 1

        for char in plaintext:
            rails[row] += char

            if row == 0:
                direction = 1
            elif row == key - 1:
                direction = -1

            row += direction

        return "".join(rails)

    def decrypt(self, ciphertext: str, key: int) -> str:
        self._validate_key(key)

        if not ciphertext:
            return ""

        pattern = []
        row = 0
        direction = 1

        for _ in ciphertext:
            pattern.append(row)

            if row == 0:
                direction = 1
            elif row == key - 1:
                direction = -1

            row += direction

        rail_counts = [pattern.count(i) for i in range(key)]

        rails = []
        position = 0

        for count in rail_counts:
            rails.append(list(ciphertext[position:position + count]))
            position += count

        rail_positions = [0] * key
        result = []

        for rail in pattern:
            result.append(rails[rail][rail_positions[rail]])
            rail_positions[rail] += 1

        return "".join(result)
