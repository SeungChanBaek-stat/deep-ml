import numpy as np

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    matrix = np.array(matrix)
    a, b, c = 1, -(matrix[0,0] + matrix[1,1]), (matrix[0,0] * matrix[1,1] - matrix[0,1] * matrix[1,0])
    lambda_1 = (-b + np.sqrt( np.power(b,2) - 4 * a * c)) / (2 * a)
    lambda_2 = (-b - np.sqrt( np.power(b,2) - 4 * a * c)) / (2 * a)
    res = [lambda_1, lambda_2]
    return res