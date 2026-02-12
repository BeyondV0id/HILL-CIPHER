def mod_inverse(d):
    for i in range(1,26):
        if(d*i)%26 == 1:
            return i
    return None

def determinant(key_matrix):
    return (key_matrix[0][0]*key_matrix[1][1] - key_matrix[0][1]*key_matrix[1][0])%26

def adjoint(key_matrix):
    adjoint_matrix = []
    adjoint_matrix.append([key_matrix[1][1]%26, (-key_matrix[0][1])%26])
    adjoint_matrix.append([(-key_matrix[1][0])%26, key_matrix[0][0]%26 ])

    return adjoint_matrix


def decrpyt(cipher,key):
    nums = []
    decrypted = ""
    for c in cipher:
        nums.append(ord(c)-65)
    
    adjoint_matrix = adjoint(key)
    det = determinant(key)
    det_inverse = mod_inverse(det)
    inverse = []
    for i in range(2):
        row = []
        for j in range(2):
            val = (det_inverse*adjoint_matrix[i][j])%26
            row.append(val)
        inverse.append(row)
    i = 0
    while(i < len(nums)):
        c1 = nums[i]
        c2 = nums[i+1]
        i += 2
        p1 = (inverse[0][0]*c1 + inverse[0][1]*c2)%26
        p2 = (inverse[1][0]*c1 + inverse[1][1]*c2)%26
        decrypted += chr(p1+65)
        decrypted += chr(p2+65)

    return decrypted

def main():
    key = [[2,3],[3,6]]
    cipher = "DEPGCLLQTMIJ"
    decrypt = decrpyt(cipher,key)
    print("CipherText:",cipher)
    print("decrypt:",decrypt)

main()

