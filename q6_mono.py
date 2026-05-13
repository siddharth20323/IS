def mono_encrypt(text, shift):
    result=""

    for char in text:
        if char.isalpha():
             result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char

    return result


def mono_decrypt(text, shift):
    result=""
    for char in text:

        if char.isalpha():
             result += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result += char

    return result

text=input("enter plaintext:").lower()
shift=int(input("enter the shift value"))

encrypted=mono_encrypt(text,shift)
print("Encrypted Text:", encrypted)

decrypted = mono_decrypt(encrypted, shift)
print("Decrypted Text:", decrypted)

# enter plaintext:siddharth
# enter the shift value 3
# Encrypted Text: vlggkduwk
# Decrypted Text: siddharth