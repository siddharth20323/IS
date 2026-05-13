def create_matrix(key):

    key=key.upper().replace("J","I")
    alphabet= "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    matrix_char=[]
    for char in key + alphabet :
        if char not in matrix_char and char.isalpha():
            matrix_char.append(char)

    return [matrix_char[i:i+5] for i in range (0,25,5)]

def find_pos(matrix,char):
    for r,row in enumerate(matrix):
        if char in row:
            return r,row.index(char)
    return None

def encrypt_pair(matrix,pair):
    r1,c1=find_pos(matrix,pair[0])
    r2,c2=find_pos(matrix,pair[1])

    if r1==r2:
        return matrix[r1][(c1+1)%5]+ matrix[r2][(c2 + 1) % 5]
    elif c1==c2:
        return matrix[(r1+1)%5][c1]+ matrix[(r2+1)% 5] [c2]
    else:
        return matrix[r1][c2]+ matrix[r2][c1]
    
key = "MONARCHY"
matrix = create_matrix(key)
pair = "HE" 
result = encrypt_pair(matrix, pair)

print(f"Matrix: {matrix}")
print(f"Encrypted '{pair}': {result}")


# Matrix: [['M', 'O', 'N', 'A', 'R'], 
#          ['C', 'H', 'Y', 'B', 'D'], 
#          ['E', 'F', 'G', 'I', 'K'], 
#          ['L', 'P', 'Q', 'S', 'T'], 
#          ['U', 'V', 'W', 'X', 'Z']]
# Encrypted 'HE': CF