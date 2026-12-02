'''
Write a Python program to read two matrices from the user and perform matrix addition and
matrix multiplication. Write separate user-defined functions to read a matrix, display a matrix,
add two matrices, and multiply two matrices. Display the two input matrices and the
corresponding resultant matrices for both addition and multiplication. The program should check
whether the given matrices are suitable for the required operation before performing it.
'''

def read_matrix(rows, columns, name):
    matrix = []
    for i in range(rows):
            row = []
            for j in range(columns):
                    value = int(input(name + "[" + str(i + 1) + "," + str(j + 1) + "]: "))
                    row.append(value)
            matrix.append(row)
    return matrix
def display_matrix(matrix):
    for row in matrix:
            print(row)
def add_matrices(a, b):
    if len(a) != len(b):
            return None
    if len(a[0]) != len(b[0]):
            return None
    result = []
    for i in range(len(a)):
            row = []
            for j in range(len(a[0])):
                    value = a[i][j] + b[i][j]
                    row.append(value)
            result.append(row)
    return result
def multiply_matrices(a, b):
    if len(a[0]) != len(b):
            return None
    result = []
    for i in range(len(a)):
            row = []
            for j in range(len(b[0])):
                    value = 0
                    for k in range(len(b)):
                            value = value + a[i][k] * b[k][j]
                    row.append(value)
            result.append(row)
    return result
rows_a = int(input("Number of rows in A: "))
columns_a = int(input("Number of columns in A: "))
A = read_matrix(rows_a, columns_a, "A")
rows_b = int(input("Number of rows in B: "))
columns_b = int(input("Number of columns in B: "))
B = read_matrix(rows_b, columns_b, "B")
print("Matrix A:")
display_matrix(A)
print("Matrix B:")
display_matrix(B)
sum_matrix = add_matrices(A, B)
if sum_matrix is None:
    print("Addition is not possible. The matrix dimensions must be equal.")
else:
    print("A + B:")
    display_matrix(sum_matrix)
product_matrix = multiply_matrices(A, B)
if product_matrix is None:
    print("Multiplication is not possible. Columns of A must equal rows of B.")
else:
    print("A x B:")
    display_matrix(product_matrix)
