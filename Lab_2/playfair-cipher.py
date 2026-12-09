# Playfair Cipher - Encryption and Decryption

def generate_matrix(key):
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    matrix_letters = ""

    for char in key + alphabet:
        if char.isalpha() and char not in matrix_letters:
            matrix_letters += char

    matrix = [list(matrix_letters[i:i+5]) for i in range(0, 25, 5)]

    return matrix


# Find the position of a character
def find_position(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j


# Prepare plaintext into pairs
def prepare_text(text):
    text = ''.join(c for c in text.upper() if c.isalpha())
    text = text.replace("J", "I")

    pairs = []
    i = 0

    while i < len(text):
        a = text[i]

        if i + 1 < len(text):
            b = text[i + 1]

            if a == b:
                filler = 'X' if a != 'X' else 'Q'
                pairs.append(a + filler)
                i += 1
            else:
                pairs.append(a + b)
                i += 2
        else:
            filler = 'X' if a != 'X' else 'Q'
            pairs.append(a + filler)
            i += 1

    return pairs


# Encryption
def encrypt(text, matrix):
    pairs = prepare_text(text)
    ciphertext = ""

    for a, b in pairs:
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            ciphertext += matrix[r1][(c1 + 1) % 5]
            ciphertext += matrix[r2][(c2 + 1) % 5]

        elif c1 == c2:
            ciphertext += matrix[(r1 + 1) % 5][c1]
            ciphertext += matrix[(r2 + 1) % 5][c2]

        else:
            ciphertext += matrix[r1][c2]
            ciphertext += matrix[r2][c1]

    return ciphertext


# Decryption
def decrypt(text, matrix):
    text = ''.join(c for c in text.upper() if c.isalpha())
    text = text.replace("J", "I")

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext must contain an even number of letters.")

    plaintext = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            plaintext += matrix[r1][(c1 - 1) % 5]
            plaintext += matrix[r2][(c2 - 1) % 5]

        elif c1 == c2:
            plaintext += matrix[(r1 - 1) % 5][c1]
            plaintext += matrix[(r2 - 1) % 5][c2]

        else:
            plaintext += matrix[r1][c2]
            plaintext += matrix[r2][c1]

    return plaintext


# Main Program
print("===== PLAYFAIR CIPHER =====")

key = input("Enter the key: ")
message = input("Enter the plaintext: ")

if not key.isalpha() or not message.isalpha():
    print("Please enter alphabets only.")
else:
    matrix = generate_matrix(key)

    print("\n5 x 5 Key Matrix:")
    for row in matrix:
        print(" ".join(row))

    encrypted = encrypt(message, matrix)
    print("\nEncrypted Text:", encrypted)

    decrypted = decrypt(encrypted, matrix)
    print("Decrypted Text:", decrypted)

