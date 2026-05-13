text = input("Enter plaintext: ").upper()

cols = 4

while len(text) % cols != 0:
    text += "X"

rows = len(text) // cols

matrix = []

k = 0

for i in range(rows):
    row = []
    
    for j in range(cols):
        row.append(text[k])
        k += 1

    matrix.append(row)

cipher = ""

order = [1, 3, 0, 2]

for c in order:
    for r in range(rows):
        cipher += matrix[r][c]

print("Encrypted Text:", cipher)

# Enter plaintext: HELLOWORLD
# Encrypted Text: EWDLRXHOLLOX