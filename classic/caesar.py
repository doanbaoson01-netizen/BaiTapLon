
from classic.base_cipher import BaseCipher


class CaesarCipher(BaseCipher):

    def encrypt(self, plaintext: str, key: int) -> str:
        if not isinstance(key, int):
            raise ValueError("Caesar key must be an integer.")

        result = ""

        for char in plaintext:
            if char.isascii() and char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base + key) % 26
                result += chr(shifted + base)
            else:
                result += char

        return result

    def decrypt(self, ciphertext: str, key: int) -> str:
        return self.encrypt(ciphertext, -key)
