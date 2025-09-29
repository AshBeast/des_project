# DES Cipher Implementation

A Python implementation of the **Data Encryption Standard (DES)** using a Feistel network.  
This program can **encrypt and decrypt a single 64-bit block (16 hex characters)** using a 64-bit key (16 hex characters).  

---

## Features

- Full DES encryption and decryption:
  - Initial and final permutations (IP and IP⁻¹)
  - 16 Feistel rounds with expansion, subkeys, S-boxes, and P-box
  - Key schedule for generating 16 round subkeys
- Symmetric: decryption is the reverse of encryption with subkeys applied in reverse order
- Interactive input for plaintext block and key

---

## Project Structure

```
des_project/
├─ des/
│ ├─ tables.py # DES tables (E, PC1, PC2, IP, IP-1, P-box, etc.)
│ ├─ sboxes.py # All 8 S-box definitions
│ ├─ bitutils.py # Helper functions for hex <-> binary and permutations
│ ├─ key_schedule.py # Round key generation
│ ├─ feistel.py # f-function and one-round logic
│ └─ core.py # Top-level DES encrypt/decrypt functions
├─ main.py # User interface (asks for block and key)
```


---

## Prerequisites

- Python **3.13.7** (or later) installed on your system

---

## How to Run

1. Open a terminal and navigate to the `des_project` directory.
2. Run the program:
   ```bash
   python3 main.py
   ```
3. Enter a 64-bit block (16 hex characters) when prompted.  
   Example: `02468aceeca86420`  
4. Enter a 64-bit key (16 hex characters) when prompted.  
   Example: `0f1571c947d9e859`  
5. The program will display:
   - The plaintext block
   - The ciphertext after encryption
   - The decrypted text (should match the original plaintext)

---

## Sample Run

## ![Image](/screenshots/task1.png "")


---
# Credit

This project was developed as part of COMP 7402 - Cryptology at the British Columbia Institute of Technology, based on course material by **Ashkan Jangodaz**.  

Additionally, I used **[FIPS PUB 46-3: Data Encryption Standard (DES)](https://csrc.nist.gov/files/pubs/fips/46-3/final/docs/fips46-3.pdf)**, published by NIST, which defines the DES algorithm, permutations, key schedule, and S-boxes.

