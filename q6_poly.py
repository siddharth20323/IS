def poly_encrypt(text, key):  #polyaphabetic cipher
    result=""
    key=key.lower()
    key_index=0

    for char in text:
        if char.isalpha():
             shift=ord(key[key_index %len(key)]) -97
             result += chr((ord(char) - 97 + shift) % 26 + 97)
             key_index+=1
        else:
            result += char

    return result


def poly_decrypt(text, key):
    result=""
    key=key.lower()
    key_index=0

    for char in text:
        if char.isalpha():
             shift=ord(key[key_index %len(key)]) -97
             result += chr((ord(char) - 97 - shift) % 26 + 97)
             key_index+=1
        else:
            result += char

    return result

text=input("enter plaintext:").lower()
key=input("enter the key ").lower()

encrypted=poly_encrypt(text,key)
print("Encrypted Text:", encrypted)

decrypted = poly_decrypt(encrypted, key)
print("Decrypted Text:", decrypted)

# enter plaintext:hello
# enter the key key
# Encrypted Text: rijvs
# Decrypted Text: hello

#C  =(P+K)mod26