# Multiplicative Cipher with Custom Hash Function

import math

# Function to check coprime
def is_coprime(a, b):
    return math.gcd(a, b) == 1

# Modular inverse using Extended Euclidean Algorithm
def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# Custom uncommon hash function
def custom_hash(text):
    h = 0
    for i, char in enumerate(text):
        h += (ord(char) ** 2 + i ** 3)
    return h % 26

# Adjust key using hash
def get_valid_key(base_key, text):
    h = custom_hash(text)
    new_key = (base_key + h) % 26

    # Ensure key is valid (coprime with 26)
    while not is_coprime(new_key, 26):
        new_key = (new_key + 1) % 26

    return new_key

# Encryption
def encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            x = ord(char) - base
            enc = (x * key) % 26
            result += chr(enc + base)
        else:
            result += char
    return result

# Decryption
def decrypt(cipher, key):
    result = ""
    inv = mod_inverse(key, 26)

    if inv is None:
        return "Invalid Key! No modular inverse."

    for char in cipher:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            y = ord(char) - base
            dec = (y * inv) % 26
            result += chr(dec + base)
        else:
            result += char
    return result


# ===================== MAIN =====================

plaintext = "HELLO WORLD"
base_key = 5

# Generate final key using hash
final_key = get_valid_key(base_key, plaintext)

print("Final Key Used:", final_key)

cipher = encrypt(plaintext, final_key)
print("Encrypted:", cipher)

decrypted = decrypt(cipher, final_key)
print("Decrypted:", decrypted)