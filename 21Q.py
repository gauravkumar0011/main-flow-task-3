def add_matrices(A, B):
    rows = len(A)
    cols = len(A[0])
    
    # result matrix with zeros
    result = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for i in range(rows):
        for j in range(cols):
            result[i][j] = A[i][j] + B[i][j]
    
    return result

# Example Input
A = [[1, 2, 3],
     [4, 5, 6]]

B = [[7, 8, 9],
     [1, 2, 3]]

# Output
print("Matrix A + Matrix B =")
for row in add_matrices(A, B):
    print(row)
