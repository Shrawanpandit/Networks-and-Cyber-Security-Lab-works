# Polyalphabetic Cipher (Vigenere Cipher)

def encrypt(plaintext, key):
    ciphertext = ""
    key = key.upper()
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')

            if char.isupper():
                encrypted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                encrypted_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

            ciphertext += encrypted_char
            key_index += 1
        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')

            if char.isupper():
                decrypted_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                decrypted_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))

            plaintext += decrypted_char
            key_index += 1
        else:
            plaintext += char

    return plaintext


# Main Program
print("POLYALPHABETIC CIPHER")

message = input("Enter the message: ")
key = input("Enter the encryption key: ")

if not key.isalpha():
    print("Error: Key must contain only alphabetic characters.")
else:
    encrypted = encrypt(message, key)
    print("\nEncrypted Message:", encrypted)

    decrypted = decrypt(encrypted, key)
    print("Decrypted Message:", decrypted)


def vigenere(text, key, decrypt=False):
    key = key.upper()
    res, ki = [], 0
    for char in text:
        if char.isalpha():
            shift = (ord(key[ki % len(key)]) - 65) * (-1 if decrypt else 1)
            base = 65 if char.isupper() else 97
            res.append(chr((ord(char) - base + shift) % 26 + base))
            ki += 1
        else:
            res.append(char)
    return "".join(res)

# Main Program
message = input("Enter message: ")
key = input("Enter key: ")
if key.isalpha():
    enc = vigenere(message, key)
    print("\nEncrypted:", enc)
    print("Decrypted:", vigenere(enc, key, decrypt=True))
else:
    print("Error: Key must be alphabetic.")
