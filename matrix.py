import random

matrix = []

for i in range (10):
    row = []
    for j in range(1,11):
        row.append(random.randint(1,10))
    matrix.append(row)
print(matrix)
def minor_matrix(A, j):
    result = []                          
    for row in A[1:]:                    
        new_row = row[:j] + row[j+1:]    
        result.append(new_row)           
    return result

def det(A):
    n = len(A)
    if n == 2:
        return A[0][0]*A[1][1]-A[0][1]*A[1][0]   
    total = 0
    for j in range(n):
        m = minor_matrix(A, j)
        total += A[0][j] * (-1)**j * det(m)
    return total
print(det(matrix))