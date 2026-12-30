
from collections import Counter
import string

from classic.vigenere import VigenereCipher


class VigenereCracker:

    ENGLISH_FREQUENCIES = [
        0.08167, 0.01492, 0.02782, 0.04253, 0.12702,
        0.02228, 0.02015, 0.06094, 0.06966, 0.00153,
        0.00772, 0.04025, 0.02406, 0.06749, 0.07507,
        0.01929, 0.00095, 0.05987, 0.06327, 0.09056,
        0.02758, 0.00978, 0.02360, 0.00150, 0.01974,
        0.00074
    ]

    def __init__(self):
        self.cipher = VigenereCipher()

    def _clean_text(self, text):
        return "".join(
            char.upper()
            for char in text
            if char.isascii() and char.isalpha()
        )

    def _index_of_coincidence(self, text):
        length = len(text)

        if length < 2:
            return 0

        counts = Counter(text)

        numerator = sum(
            count * (count - 1)
            for count in counts.values()
        )

        return numerator / (length * (length - 1))

    def _estimate_key_length(self, ciphertext, max_key_length=12):
        best_length = 1
        best_score = float("-inf")

        for key_length in range(1, max_key_length + 1):
            columns = [
                ciphertext[i::key_length]
                for i in range(key_length)
            ]

            valid_columns = [
                column for column in columns
                if len(column) >= 2
            ]

            if not valid_columns:
                continue

            average_ic = sum(
                self._index_of_coincidence(column)
                for column in valid_columns
            ) / len(valid_columns)

            # English plaintext usually has an IC around 0.066.
            score = average_ic

            if score > best_score:
                best_score = score
                best_length = key_length

        return best_length

    def _calculate_chi_squared(self, text, shift):
        decrypted = ""

        for char in text:
            position = (ord(char) - ord('A') - shift) % 26
            decrypted += chr(position + ord('A'))

        counts = Counter(decrypted)
        length = len(decrypted)

        if length == 0:
            return float("inf")

        score = 0

        for i in range(26):
            observed = counts.get(string.ascii_uppercase[i], 0)
            expected = self.ENGLISH_FREQUENCIES[i] * length

            if expected > 0:
                score += ((observed - expected) ** 2) / expected

        return score

    def _find_key_character(self, column):
        best_shift = 0
        best_score = float("inf")

        for shift in range(26):
            score = self._calculate_chi_squared(column, shift)

            if score < best_score:
                best_score = score
                best_shift = shift

        return chr(best_shift + ord('A'))

    def crack(self, ciphertext, key_length=None, max_key_length=12):
        clean_text = self._clean_text(ciphertext)

        if len(clean_text) < 2:
            raise ValueError("Ciphertext must contain at least two letters.")

        if key_length is None:
            key_length = self._estimate_key_length(
                clean_text,
                max_key_length
            )

        if not isinstance(key_length, int) or key_length < 1:
            raise ValueError("Key length must be a positive integer.")

        key = ""

        for i in range(key_length):
            column = clean_text[i::key_length]
            key += self._find_key_character(column)

        plaintext = self.cipher.decrypt(ciphertext, key)

        return {
            "key": key,
            "key_length": key_length,
            "plaintext": plaintext
        }


if __name__ == "__main__":
    cracker = VigenereCracker()

    encrypted = input("Enter Vigenere ciphertext: ")

    key_length_input = input(
        "Enter known key length (press Enter to estimate): "
    )

    if key_length_input.strip():
        result = cracker.crack(
            encrypted,
            key_length=int(key_length_input)
        )
    else:
        result = cracker.crack(encrypted)

    print("\nCracking result:")
    print("Estimated key:", result["key"])
    print("Key length:", result["key_length"])
    print("Plaintext:", result["plaintext"])
