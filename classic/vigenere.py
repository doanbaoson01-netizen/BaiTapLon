
from classic.base_cipher import BaseCipher


class VigenereCipher(BaseCipher):

    def _validate_key(self, key: str):
        if not isinstance(key, str) or not key.isalpha() or not key.isascii():
            raise ValueError("Vigenere key must contain English letters only.")

    def _process(self, text: str, key: str, decrypt: bool = False) -> str:
        self._validate_key(key)

        result = ""
        key = key.upper()
        key_index = 0

        for char in text:
            if char.isascii() and char.isalpha():
                base = ord('A') if char.isupper() else ord('a')

                shift = ord(key[key_index % len(key)]) - ord('A')

                if decrypt:
                    shift = -shift

                new_position = (ord(char) - base + shift) % 26
                result += chr(new_position + base)

                key_index += 1
            else:
                result += char

        return result

    def encrypt(self, plaintext: str, key: str) -> str:
        return self._process(plaintext, key)

    def decrypt(self, ciphertext: str, key: str) -> str:
        return self._process(ciphertext, key, decrypt=True)
