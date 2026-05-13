def caesar_encrypt(text, shift):
    result=""

    for char in text:
        if char.isalpha():
            if char.isupper():

                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result+=char
    return result


def caesar_decrypt(text, shift):
    result=""
    for char in text:
        if char.isalpha():
            if char.isupper():

                result += chr((ord(char) - 65 - shift) % 26 + 65)
            else:
                
                result += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result+=char
    return result

text=input("enter plaintext:")
shift=int(input("enter the shift value"))

encrypted=caesar_encrypt(text,shift)
print("Encrypted Text:", encrypted)

decrypted = caesar_decrypt(encrypted, shift)
print("Decrypted Text:", decrypted)

# enter plaintext: siddharth
# enter the shift value 3
# Encrypted Text:  vlggkduwk
# Decrypted Text:  siddharth
        



            