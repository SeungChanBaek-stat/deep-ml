import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    X, y = np.array(X), np.array(y)
    beta_hat = np.linalg.inv(X.T @ X) @ X.T @ y
    beta_hat_rounded = beta_hat.round(4)
    beta_hat_rounded = beta_hat_rounded.tolist()
    # print(beta_hat_rounded)
    return beta_hat_rounded