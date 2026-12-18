import numpy as np

def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    X = np.array(vectors)
    X_mean = np.mean(X, axis = 1)
    X_mean = X_mean[:, None]
    N = X.shape[1]
    # print(X_mean)
    # print(X - X_mean)
    cov = (X - X_mean) @ (X - X_mean).T / (N-1)
    # print(cov)


    return cov