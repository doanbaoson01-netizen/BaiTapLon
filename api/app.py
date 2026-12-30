
from flask import Flask, request, jsonify

from classic.caesar import CaesarCipher
from classic.vigenere import VigenereCipher
from classic.rail_fence import RailFenceCipher
from classic.playfair import PlayfairCipher
from classic.transposition import TranspositionCipher


app = Flask(__name__)

ciphers = {
    "caesar": CaesarCipher(),
    "vigenere": VigenereCipher(),
    "rail_fence": RailFenceCipher(),
    "playfair": PlayfairCipher(),
    "transposition": TranspositionCipher()
}


def process_request(algo, operation):
    if algo not in ciphers:
        return jsonify({
            "error": f"Unknown algorithm: {algo}"
        }), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON."
        }), 400

    if "text" not in data or "key" not in data:
        return jsonify({
            "error": "Both 'text' and 'key' are required."
        }), 400

    text = data["text"]
    key = data["key"]

    if not isinstance(text, str):
        return jsonify({
            "error": "'text' must be a string."
        }), 400

    try:
        cipher = ciphers[algo]

        if operation == "encrypt":
            result = cipher.encrypt(text, key)
        else:
            result = cipher.decrypt(text, key)

        return jsonify({
            "algorithm": algo,
            "operation": operation,
            "input": text,
            "key": key,
            "result": result
        }), 200

    except (ValueError, TypeError) as error:
        return jsonify({
            "error": str(error)
        }), 400


@app.route("/api/<algo>/encrypt", methods=["POST"])
def encrypt(algo):
    return process_request(algo, "encrypt")


@app.route("/api/<algo>/decrypt", methods=["POST"])
def decrypt(algo):
    return process_request(algo, "decrypt")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Classical Cipher API",
        "algorithms": list(ciphers.keys()),
        "endpoints": [
            "/api/<algo>/encrypt",
            "/api/<algo>/decrypt"
        ]
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
