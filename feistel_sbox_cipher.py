text = "КУЧЕРАНДЕ"
keys = ["11001010", "10101010", "10101110", "01010100"]

S_block_1 = [2, 4, 5, 3, 6, 7, 8, 9, 11, 10, 13, 12, 14, 15, 0, 1]
S_block_2 = [5, 7, 4, 10, 6, 8, 0, 9, 1, 3, 13, 14, 2, 15, 11, 12]

print(f"Сообщение: {text}")
print(f"Размер сообщения: {len(text)}")

letter_to_bin = {
    "А": "00000",
    "Б": "00001",
    "В": "00010",
    "Г": "00011",
    "Д": "00100",
    "Е": "00101",
    "Ж": "00110",
    "З": "00111",
    "И": "01000",
    "Й": "01001",
    "К": "01010",
    "Л": "01011",
    "М": "01100",
    "Н": "01101",
    "О": "01110",
    "П": "01111",
    "Р": "10000",
    "С": "10001",
    "Т": "10010",
    "У": "10011",
    "Ф": "10100",
    "Х": "10101",
    "Ц": "10110",
    "Ч": "10111",
    "Ш": "11000",
    "Щ": "11001",
    "Ь": "11010",
    "Ы": "11011",
    "Ъ": "11100",
    "Э": "11101",
    "Ю": "11110",
    "Я": "11111",
}

bin_to_letter = {v: k for k, v in letter_to_bin.items()}


def encode(text):
    return "".join(letter_to_bin[char] for char in text)


binary = encode(text)

print("Бинарный код:", binary)


def split_and_pad(s):
    parts = [s[i : i + 16] for i in range(0, len(s), 16)]
    last = parts[-1]
    if len(last) < 16:
        pad_len = 16 - len(last) - 1  # учтём '1' в конце
        last = last + "1" + "0" * pad_len
        parts[-1] = last
    return parts


print("Блоки:")
blocks = split_and_pad(binary)
for part in blocks:
    print(part)

for i, key in enumerate(keys, start=1):
    print(f"Подключ №{i}: {key}")


def xor_binaries(*args):
    result = int(args[0], 2)

    for binary_str in args[1:]:
        result ^= int(binary_str, 2)

    max_length = max(len(binary_str) for binary_str in args)

    result_str = bin(result)[2:].zfill(max_length)

    return result_str


def split_block(bl):
    return [bl[: len(bl) // 2], bl[len(bl) // 2 :]]


def bin_to_dec(binary_str):
    return int(binary_str, 2)


def dec_to_bin(decimal_num):
    return bin(decimal_num)[2:].zfill(4)


def shift_string(s, shift_by):
    shift_by = shift_by % len(s)
    return s[-shift_by:] + s[:-shift_by] if shift_by else s


encrypted_blocks = []
print("\n\n")
print("Шифрование")
print("")
for i, block in enumerate(blocks, start=1):
    print(f"Бдок №{i}")
    print("")
    block_split = split_block(block)

    for j in range(1, 5):
        print(f"Раунд {j}")
        print(f"Данные  = {block_split[0]} {block_split[1]}")
        xor = xor_binaries(block_split[1], keys[j - 1])
        xor_split = split_block(xor)
        print(f"Ключ =  {keys[j-1]}")
        print(f"XOR = {xor_split[0]} {xor_split[1]}")
        S = [
            dec_to_bin(S_block_1[bin_to_dec(xor_split[0])]),
            dec_to_bin(S_block_2[bin_to_dec(xor_split[1])]),
        ]
        print(f"S = {S[0]} {S[1]}")

        shifted = shift_string(S[0] + S[1], 4)

        print(f"Сдвиг = {shifted}")

        if j == 4:
            block_split[0] = xor_binaries(shifted, block_split[0])
            continue

        temp = block_split[1]
        block_split[1] = xor_binaries(shifted, block_split[0])
        block_split[0] = temp
        print()

    print(f"\n\nРезультат шифрования №{i} = {block_split[0]} {block_split[1]}\n\n")
    encrypted_blocks.append(block_split[0] + block_split[1])

print("\n\n")
decrypted_blocks = []
print("Дешифрование")
print("")

for i, block in enumerate(encrypted_blocks, start=1):
    print(f"Бдок №{i}")
    print("")
    block_split = split_block(block)

    for j in range(1, 5):
        print(f"Раунд {j}")
        print(f"Данные  = {block_split[0]} {block_split[1]}")
        xor = xor_binaries(block_split[1], keys[-j])
        xor_split = split_block(xor)
        print(f"Ключ =  {keys[-j]}")
        print(f"XOR = {xor_split[0]} {xor_split[1]}")
        S = [
            dec_to_bin(S_block_1[bin_to_dec(xor_split[0])]),
            dec_to_bin(S_block_2[bin_to_dec(xor_split[1])]),
        ]
        print(f"S = {S[0]} {S[1]}")

        shifted = shift_string(S[0] + S[1], 4)

        print(f"Сдвиг = {shifted}")

        if j == 4:
            block_split[0] = xor_binaries(shifted, block_split[0])
            continue

        temp = block_split[1]
        block_split[1] = xor_binaries(shifted, block_split[0])
        block_split[0] = temp
        print()

    print(f"\n\nРезультат дешифрования №{i} = {block_split[0]} {block_split[1]}\n\n")
    decrypted_blocks.append(block_split[0] + block_split[1])
