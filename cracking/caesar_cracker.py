
from classic.caesar import CaesarCipher


class CaesarCracker:

    def __init__(self):
        self.cipher = CaesarCipher()

    def crack(self, ciphertext: str):
        results = []

        for shift in range(26):
            plaintext = self.cipher.decrypt(ciphertext, shift)

            results.append({
                "key": shift,
                "plaintext": plaintext
            })

        return results


if __name__ == "__main__":
    cracker = CaesarCracker()

    encrypted = input("Enter Caesar ciphertext: ")

    results = cracker.crack(encrypted)

    print("\nPossible plaintexts:")

    for result in results:
        print(
            f"Shift {result['key']:2}: "
            f"{result['plaintext']}"
        )
