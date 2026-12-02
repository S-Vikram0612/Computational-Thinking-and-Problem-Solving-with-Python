'''
Given the following 3 × 2 matrix, write a Python program to find and display its transpose using
list comprehension. The program should display both the original matrix and the resultant
transpose.
matrix = [ [1, 2], [3, 4], [5, 6] ]
Expected Output: [1, 3, 5] [2, 4, 6]
'''

matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]
transpose = [[row[column] for row in matrix]
                    for column in range(len(matrix[0]))]
print("Original matrix:")
for row in matrix:
    print(row)
print("Transpose:")
for row in transpose:
    print(row)
