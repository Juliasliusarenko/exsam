def read_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Рядок {i+1}: ").split()))
        if len(row) != cols:
            raise ValueError("Потрібно ввести 5 чисел!")
        matrix.append(row)
    return matrix

def swap_row_with_max(matrix):
    max_val = matrix[0][0]
    max_row = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_row = i

    # міняємо з першим рядком
    matrix[0], matrix[max_row] = matrix[max_row], matrix[0]

print("Матриця A")
A = read_matrix(4, 5)

print("Матриця B")
B = read_matrix(4, 5)

swap_row_with_max(A)
swap_row_with_max(B)

print("Матриця A після обміну:", A)
print("Матриця B після обміну:", B)
