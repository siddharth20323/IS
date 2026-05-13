text = input("Enter plaintext: ").upper()
shift = 3

substitute = ""


for char in text:
    substitute += chr((ord(char) - 65 + shift) % 26 + 65)

print("After Substitution:", substitute)

rail1 = ""
rail2 = ""

for i in range(len(substitute)):

    if i % 2 == 0:
        rail1 += substitute[i]
    else:
        rail2 += substitute[i]

cipher = rail1 + rail2

print("Final Cipher Text:", cipher)

# Enter plaintext: HELLO
# After Substitution: KHOOR
# Final Cipher Text: KORHO