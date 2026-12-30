
import unittest

from classic.caesar import CaesarCipher
from classic.vigenere import VigenereCipher
from classic.rail_fence import RailFenceCipher
from classic.playfair import PlayfairCipher
from classic.transposition import TranspositionCipher


class TestCaesarCipher(unittest.TestCase):

    def setUp(self):
        self.cipher = CaesarCipher()

    def test_encrypt(self):
        self.assertEqual(self.cipher.encrypt("HELLO", 3), "KHOOR")

    def test_decrypt(self):
        self.assertEqual(self.cipher.decrypt("KHOOR", 3), "HELLO")

    def test_preserve_case_and_symbols(self):
        self.assertEqual(
            self.cipher.encrypt("Hello World!", 3),
            "Khoor Zruog!"
        )


class TestVigenereCipher(unittest.TestCase):

    def setUp(self):
        self.cipher = VigenereCipher()

    def test_encrypt(self):
        self.assertEqual(
            self.cipher.encrypt("HELLO", "KEY"),
            "RIJVS"
        )

    def test_decrypt(self):
        self.assertEqual(
            self.cipher.decrypt("RIJVS", "KEY"),
            "HELLO"
        )

    def test_preserve_symbols(self):
        self.assertEqual(
            self.cipher.encrypt("HELLO WORLD!", "KEY"),
            "RIJVS UYVJN!"
        )

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            self.cipher.encrypt("HELLO", "KEY123")


class TestRailFenceCipher(unittest.TestCase):

    def setUp(self):
        self.cipher = RailFenceCipher()

    def test_encrypt(self):
        self.assertEqual(
            self.cipher.encrypt("WEAREDISCOVEREDFLEEATONCE", 3),
            "WECRLTEERDSOEEFEAOCAIVDEN"
        )

    def test_decrypt(self):
        encrypted = self.cipher.encrypt("WEAREDISCOVEREDFLEEATONCE", 3)

        self.assertEqual(
            self.cipher.decrypt(encrypted, 3),
            "WEAREDISCOVEREDFLEEATONCE"
        )

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            self.cipher.encrypt("HELLO", 1)



class TestPlayfairCipher(unittest.TestCase):

    def setUp(self):
        self.cipher = PlayfairCipher()

    def test_encrypt(self):
        self.assertEqual(
            self.cipher.encrypt("HELLOWORLD", "MONARCHY"),
            "CFSUPMVNMTBZ"
        )

    def test_decrypt(self):
        encrypted = self.cipher.encrypt("HELLOWORLD", "MONARCHY")

        self.assertEqual(
            self.cipher.decrypt(encrypted, "MONARCHY"),
            "HELXLOWORLDX"
        )

    def test_odd_ciphertext_length(self):
        with self.assertRaises(ValueError):
            self.cipher.decrypt("ABC", "MONARCHY")



class TestTranspositionCipher(unittest.TestCase):

    def setUp(self):
        self.cipher = TranspositionCipher()

    def test_encrypt(self):
        self.assertEqual(
            self.cipher.encrypt("BAOMAT", "2,3,1"),
            "AAOTBM"
        )

    def test_decrypt(self):
        self.assertEqual(
            self.cipher.decrypt("AAOTBM", "2,3,1"),
            "BAOMAT"
        )

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            self.cipher.encrypt("HELLO", "1,1,2")


if __name__ == "__main__":
    unittest.main()
