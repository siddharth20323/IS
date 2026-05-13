key=[[3,3],
     [2,5]] #hillcipher

text=input("enter plaintext: ").upper()



p1=ord(text[0])-65
p2=ord(text[1])-65



c1=(key[0][0]*p1 +key[0][1]*p2)% 26
c2=(key[1][0]*p1+ key[1][1]*p2) %26

cipher_1=chr(c1+65)
cipher_2=chr(c2+65)

print("encrypted text: ",cipher_1+cipher_2)

# enter plaintext: si
# encrypted text:  AY

# key = [[3,3],[2,5]]

# text = input("Enter plaintext: ").upper()

# if len(text) % 2 != 0:
#     text += "X"

# cipher = ""

# for i in range(0, len(text), 2):

#     p1 = ord(text[i]) - 65
#     p2 = ord(text[i+1]) - 65

#     c1 = (key[0][0]*p1 + key[0][1]*p2) % 26
#     c2 = (key[1][0]*p1 + key[1][1]*p2) % 26

#     cipher += chr(c1 + 65)
#     cipher += chr(c2 + 65)

# print("Encrypted Text:", cipher)

# Enter plaintext: SIDDHARTH
# Encrypted Text: AYNIFLQCHG