matrix = [
    [1, 2, 3],
    [4, 5, 6], 
    [7, 8, 9]
]
matrix[0][1] = 20 # Modifying the element at row 0, column 1
print(matrix[0][1])  # Accessing the element or index at row 0, column 1

for row in matrix:
    for element in row:
        print(element, end='-')
    print()  # New line after each row