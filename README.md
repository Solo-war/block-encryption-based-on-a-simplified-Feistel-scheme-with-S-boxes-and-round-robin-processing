# Block Encryption Demo (Feistel + S-boxes)

Educational Python script that demonstrates a toy block cipher based on a simplified Feistel scheme with S-box substitutions and 4 rounds. Intended for learning purposes only — not cryptographically secure.

## What It Does
- Encodes input text into a custom 5-bit alphabet (letter-to-bits mapping).
- Splits the bitstream into 16-bit blocks with padding ("1" then zeros).
- Performs 4 Feistel rounds per block:
  - XOR with round key, split into two 4-bit nibbles
  - Substitute via two S-boxes
  - Concatenate and circularly rotate by 4 bits
  - Feistel swap (except the last round)
- Prints a detailed step-by-step trace for both encryption and decryption.

## Files
- `feistel_sbox_cipher.py` — main demo script.

## Requirements
- Python 3.10+ (tested with 3.12)
- No external dependencies

## How to Run (Windows PowerShell)
```powershell
cd C:\Users\kingl\PycharmProjects\PythonProject5
.venv\Scripts\python.exe .\feistel_sbox_cipher.py
```

If you do not use a venv, you can run with your system Python:
```powershell
python .\feistel_sbox_cipher.py
```

## Notes and Tips
- Console encoding: if you see garbled characters in output, ensure your console uses UTF-8 (e.g., `chcp 65001` in legacy cmd) and the file is saved as UTF-8.
- Alphabet mapping: the demo uses a custom 5-bit alphabet (`letter_to_bin`). Adapt it to your text if needed.
- Keys and S-boxes: for experimentation, change the `keys`, `S_block_1`, and `S_block_2` constants, then rerun.
- Security: this is a didactic toy; do not use it to protect real data.

## License
Public educational example; use at your own risk.

