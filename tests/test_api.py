
import unittest

from api.app import app


class TestCipherAPI(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_caesar_encrypt(self):
        response = self.client.post(
            "/api/caesar/encrypt",
            json={
                "text": "HELLO",
                "key": 3
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["result"], "KHOOR")

    def test_caesar_decrypt(self):
        response = self.client.post(
            "/api/caesar/decrypt",
            json={
                "text": "KHOOR",
                "key": 3
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["result"], "HELLO")

    def test_vigenere_encrypt(self):
        response = self.client.post(
            "/api/vigenere/encrypt",
            json={
                "text": "HELLO",
                "key": "KEY"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["result"], "RIJVS")

    def test_rail_fence_encrypt(self):
        response = self.client.post(
            "/api/rail_fence/encrypt",
            json={
                "text": "HELLO",
                "key": 3
            }
        )

        self.assertEqual(response.status_code, 200)

    def test_playfair_encrypt(self):
        response = self.client.post(
            "/api/playfair/encrypt",
            json={
                "text": "HELLO",
                "key": "MONARCHY"
            }
        )

        self.assertEqual(response.status_code, 200)

    def test_transposition_encrypt(self):
        response = self.client.post(
            "/api/transposition/encrypt",
            json={
                "text": "BAOMAT",
                "key": "2,3,1"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["result"], "AAOTBM")

    def test_missing_data(self):
        response = self.client.post(
            "/api/caesar/encrypt",
            json={
                "text": "HELLO"
            }
        )

        self.assertEqual(response.status_code, 400)

    def test_unknown_algorithm(self):
        response = self.client.post(
            "/api/unknown/encrypt",
            json={
                "text": "HELLO",
                "key": 3
            }
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
