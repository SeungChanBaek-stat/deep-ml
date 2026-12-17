import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)
    if mode == 'column':
        means = matrix.mean(axis=0)
    elif mode == 'row':
        means = matrix.mean(axis=1)
    return means