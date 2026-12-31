
# Assignment De 1 - Exercise 1
## Classical Cipher Library and Flask API

This project implements five classical encryption algorithms using
Object-Oriented Programming (OOP).

## 1. Implemented Algorithms

- Caesar Cipher
- Vigenere Cipher
- Rail Fence Cipher
- Playfair Cipher
- Transposition Cipher

All cipher classes inherit from the abstract BaseCipher class.

Each cipher provides:
- encrypt(plaintext, key)
- decrypt(ciphertext, key)

## 2. Installation

Create and activate a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 3. Run the Flask API

From the project root directory:

```bash
python -m api.app
```

The API runs at:

http://127.0.0.1:5000

## 4. API Endpoints

Each algorithm provides two POST endpoints:

- /api/<algo>/encrypt
- /api/<algo>/decrypt

Supported algorithm names:

- caesar
- vigenere
- rail_fence
- playfair
- transposition

### Example: Caesar Encryption

POST:

http://127.0.0.1:5000/api/caesar/encrypt

JSON body:

```json
{
    "text": "HELLO",
    "key": 3
}
```

Expected result:

```json
{
    "algorithm": "caesar",
    "operation": "encrypt",
    "input": "HELLO",
    "key": 3,
    "result": "KHOOR"
}
```

### Example: Vigenere Encryption

```json
{
    "text": "HELLO",
    "key": "KEY"
}
```

### Example: Rail Fence Encryption

```json
{
    "text": "HELLOWORLD",
    "key": 3
}
```

### Example: Playfair Encryption

```json
{
    "text": "HELLOWORLD",
    "key": "MONARCHY"
}
```

### Example: Transposition Encryption

```json
{
    "text": "BAOMAT",
    "key": "2,3,1"
}
```

Expected ciphertext:

```text
AAOTBM
```

## 5. Unit Testing

Run all unit tests from the project root:

```bash
python -m unittest discover -s tests -v
```

The test suite checks:
- Encryption and decryption.
- Key validation.
- Special character handling where supported.
- Flask API responses.
- Invalid requests.

## 6. Classical Cipher Cracking

### Caesar Brute Force

Run:

```bash
python -m cracking.caesar_cracker
```

The program tries all 26 possible shifts.

### Vigenere Frequency Analysis

Run:

```bash
python -m cracking.vigenere_cracker
```

The program estimates the key length using the Index of Coincidence
and estimates key characters using English letter frequencies.

## 7. Security Evaluation

Classical ciphers are not suitable for protecting sensitive information
in modern communication systems.

- Caesar Cipher: Extremely weak because it has only 26 possible shifts.
- Vigenere Cipher: Vulnerable to frequency analysis and key-length attacks.
- Rail Fence Cipher: Weak because it only rearranges character positions.
- Playfair Cipher: Stronger than simple monoalphabetic substitution but
  vulnerable to digraph frequency analysis.
- Transposition Cipher: Preserves the original characters and only changes
  their positions, making it vulnerable to statistical and structural analysis.

These algorithms are useful for understanding cryptographic concepts,
but should not be used for real-world secure communication.
