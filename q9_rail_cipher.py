text = input("Enter plaintext: ").upper()

rail1 = ""
rail2 = ""
rail3 = ""

for i in range(len(text)):

    if i % 4 == 0:
        rail1 += text[i]

    elif i % 2 == 1:
        rail2 += text[i]

    else:
        rail3 += text[i]

cipher = rail1 + rail2 + rail3

print("Encrypted Text:", cipher)

# Enter plaintext: siddharth
# encrypted text: SDHRHIDAT

# Enter plaintext: HELLO
# encrypted text: HLOEL

# text = input("Enter plaintext: ").upper()
# rails = int(input("Enter number of rails: "))

# rail = [""] * rails

# row = 0
# direction = 1

# for char in text:

#     rail[row] += char

#     row += direction

#     if row == 0 or row == rails - 1:
#         direction *= -1

# cipher = ""

# for r in rail:
#     cipher += r

# print("Encrypted Text:", cipher)

# Enter plaintext: HELLO
# Enter number of rails: 3

# Encrypted Text: HOELL

# text = input("Enter plaintext: ").upper()

# text = input("Enter plaintext: ").upper()

# rail1 = ""
# rail2 = ""

# for i in range(len(text)):

#     if i % 2 == 0:
#         rail1 += text[i]
#     else:
#         rail2 += text[i]

# cipher = rail1 + rail2

# print("Encrypted Text:", cipher)