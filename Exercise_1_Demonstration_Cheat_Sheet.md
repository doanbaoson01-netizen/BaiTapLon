# Exercise 1 Demonstration Cheat Sheet

## Classical Cipher Library and Flask API

This guide gives you a step-by-step order for demonstrating Exercise 1
in a Windows PowerShell terminal.

## 1. Open the project

Open PowerShell or the VS Code terminal and go to the project folder:

``` powershell
cd C:\Users\Admin\Github\BaiTapLon
```

Activate the virtual environment:

``` powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run this once in the current
terminal, then activate again:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

You should see `(venv)` at the beginning of the terminal prompt.

## 2. Demonstrate the OOP cipher classes

Briefly show the `classic` folder and explain:

-   `base_cipher.py` defines the abstract `BaseCipher` class.
-   `caesar.py`, `vigenere.py`, `rail_fence.py`, `playfair.py`, and
    `transposition.py` implement the five algorithms.
-   Each cipher class provides `encrypt(plaintext, key)` and
    `decrypt(ciphertext, key)`.

You do not need to explain every line of code. Show the base class and
one or two implementations, then point out that the other classes follow
the same structure.

## 3. Run the unit tests

From the project root, run:

``` powershell
py -m unittest discover -s tests -v
```

Expected result: all 24 tests pass.

Explain that the tests cover cipher encryption/decryption, key
validation, supported character handling, and API responses/errors.

## 4. Start the Flask API

In **Terminal 1**, run:

``` powershell
py -m api.app
```

Expected message indicates that Flask is running at:

``` text
http://127.0.0.1:5000
```

Keep this terminal open while demonstrating the API.

Open a **second PowerShell terminal** for the API requests. Activate the
virtual environment there too, if it is not already active:

``` powershell
cd C:\Users\Admin\Github\BaiTapLon
.\venv\Scripts\Activate.ps1
```

## 5. Demonstrate the five API encryption endpoints

Run each command in **Terminal 2**. The expected `result` is shown after
each command.

### 5.1 Caesar Cipher

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/caesar/encrypt" -Method Post -ContentType "application/json" -Body '{"text":"HELLO WORLD","key":3}'
```

Expected result:

``` text
KHOOR ZRUOG
```

Demonstrate decryption:

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/caesar/decrypt" -Method Post -ContentType "application/json" -Body '{"text":"KHOOR ZRUOG","key":3}'
```

Expected result:

``` text
HELLO WORLD
```

### 5.2 Vigenère Cipher

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/vigenere/encrypt" -Method Post -ContentType "application/json" -Body '{"text":"HELLO WORLD","key":"KEY"}'
```

Expected result:

``` text
RIJVS UYVJN
```

### 5.3 Rail Fence Cipher

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/rail_fence/encrypt" -Method Post -ContentType "application/json" -Body '{"text":"WEAREDISCOVEREDFLEEATONCE","key":3}'
```

Expected result:

``` text
WECRLTEERDSOEEFEAOCAIVDEN
```

### 5.4 Playfair Cipher

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/playfair/encrypt" -Method Post -ContentType "application/json" -Body '{"text":"HELLOWORLD","key":"MONARCHY"}'
```

Expected result:

``` text
CFSUPMVNMTBZ
```

If demonstrating decryption, remember that Playfair prepares the
plaintext by inserting filler letters and padding an odd-length message.
For this example, the decrypted prepared text is:

``` text
HELXLOWORLDX
```

### 5.5 Transposition Cipher

``` powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/transposition/encrypt" -Method Post -ContentType "application/json" -Body '{"text":"BAOMAT","key":"2,3,1"}'
```

Expected result:

``` text
AAOTBM
```

## 6. Demonstrate the Caesar brute-force cracker

Run:

``` powershell
py -m cracking.caesar_cracker
```

When prompted, enter:

``` text
KHOOR WORLD
```

The program displays all 26 possible shifts. Point out this candidate:

``` text
Shift  3: HELLO WORLD
```

Explain that the program tries every possible Caesar shift because the
key space contains only 26 possibilities.

## 7. Demonstrate the Vigenère frequency-analysis cracker

Run:

``` powershell
py -m cracking.vigenere_cracker
```

Paste this ciphertext when prompted:

``` text
ELQ EHTGW PEZAZ TBI NGACD SHSE ELQ ZNKC PCT. ELUG ZPWEOTP ME ZBYK QBBFKT HB EIEH ITKQBRCI RFRBYQBPJ EZOYJWUG. JP AMBG ES OVRNO IVRELQF GSI BFBRVMA PLR DSPZZQF GSI ESPCIF YRJ EZR EPWFCEP XTS BCMSWALP QBTWMEV ZPWEOTP. JDSDFIZQL LRMZLDME KBCOE PREXQF JSIZ HUP QQGFLKQ QBYXMWAD QMBL WIFHRCW.
```

At the key-length prompt, **press Enter without typing anything**. This
demonstrates automatic key-length estimation.

Expected result:

``` text
Estimated key: LEMON
Key length: 5
Plaintext: THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG. THIS MESSAGE IS LONG ENOUGH TO TEST VIGENERE FREQUENCY ANALYSIS. WE WANT TO CHECK WHETHER THE PROGRAM CAN RECOVER THE SECRET KEY AND RESTORE THE ORIGINAL ENGLISH MESSAGE. FREQUENCY ANALYSIS WORKS BETTER WHEN THE MESSAGE CONTAINS MANY LETTERS.
```

Explain briefly:

-   The Index of Coincidence is used to estimate the likely key length.
-   English letter frequencies and chi-squared scores are used to
    estimate each key character.
-   Frequency analysis works better with longer ciphertexts.

## 8. Explain the security evaluation

Summarize the weaknesses of the five algorithms:

  -----------------------------------------------------------------------
  Cipher                              Main weakness
  ----------------------------------- -----------------------------------
  Caesar                              Only 26 possible shifts; easy to
                                      brute-force.

  Vigenère                            Vulnerable to frequency analysis
                                      and key-length attacks.

  Rail Fence                          Only rearranges character
                                      positions.

  Playfair                            Digraph patterns can be analyzed
                                      statistically.

  Transposition                       Preserves the original characters
                                      and only changes their positions.
  -----------------------------------------------------------------------

Conclude:

> Classical ciphers are useful for learning cryptographic concepts, but
> they are not secure enough for protecting sensitive information in
> modern communication systems.

## 9. Finish the demonstration

1.  Point out the project folders: `classic`, `api`, `tests`, and
    `cracking`.
2.  Show the successful unit-test output.
3.  Confirm that the API and both cracking programs ran successfully.
4.  Stop the Flask server in Terminal 1 by pressing **Ctrl + C**.

## Quick checklist

-   [ ] Show the project structure and abstract base class.
-   [ ] Run the unit tests and show all 24 passing.
-   [ ] Start the Flask API.
-   [ ] Demonstrate Caesar encryption and decryption.
-   [ ] Demonstrate Vigenère encryption.
-   [ ] Demonstrate Rail Fence encryption.
-   [ ] Demonstrate Playfair encryption.
-   [ ] Demonstrate Transposition encryption.
-   [ ] Run the C[text](../../Downloads/gitignore)aesar brute-force cracker.
-   [ ] Run the Vigenère cracker with automatic key-length estimation.
-   [ ] Explain the security weaknesses.
-   [ ] Stop the Flask server.
