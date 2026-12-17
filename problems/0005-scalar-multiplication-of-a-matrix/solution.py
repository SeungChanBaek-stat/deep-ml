import numpy as np

def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    pass
    matrix = np.array(matrix)
    matrix = matrix * scalar

    return matrix