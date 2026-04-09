🔐 Overview

This project implements a Multiplicative Cipher, a classical encryption technique, enhanced with a custom-designed hashing function to dynamically modify the encryption key.

The goal is to improve security by introducing key variability based on input text, making the cipher less predictable compared to traditional implementations.

⚙️ How It Works
1. Multiplicative Cipher

The Multiplicative Cipher encrypts each alphabet using:


C=(P×K)mod26
P → plaintext letter (0–25)
K → encryption key (must be coprime with 26)
C → ciphertext letter


🔓 Decryption:

 
 P=(C×K^−1)mod26
 is the modular inverse of K under modulo 26
🧠 Custom Hash Function (Key Innovation)

Instead of using standard hashing algorithms like SHA or MD5, this project uses a custom polynomial-based hash function:


H=∑(ord(char)^2+i3)mod26

🔍 Explanation:

ord(char)^2 → adds weight based on ASCII value
i^3 → introduces positional variation (index-based randomness)
Final result is reduced modulo 26


🔑 Dynamic Key Generation

The base key is modified using the hash:

𝐾′=(𝐾+𝐻)mod26

✔ Key Validation:
The key must be coprime with 26
If not, it is incremented until a valid key is found


🔄 Workflow
1)Input plaintext
2)Compute custom hash
3)Generate dynamic key
4)Encrypt plaintext using multiplicative cipher
5)Decrypt using modular inverse





🚀 Features
✅ Classical cipher implementation
✅ Custom non-standard hashing function
✅ Dynamic key generation
✅ Valid key enforcement (coprime check)
✅ Full encryption + decryption cycle


📚 Applications
Educational cryptography projects
Understanding modular arithmetic
Demonstrating hybrid cryptographic techniques


⚠️ Limitations
Not secure for real-world cryptographic use
Vulnerable to advanced cryptanalysis
Designed for academic learning purposes only