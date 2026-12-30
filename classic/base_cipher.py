
from abc import ABC, abstractmethod


class BaseCipher(ABC):

    @abstractmethod
    def encrypt(self, plaintext: str, key) -> str:
        pass

    @abstractmethod
    def decrypt(self, ciphertext: str, key) -> str:
        pass
