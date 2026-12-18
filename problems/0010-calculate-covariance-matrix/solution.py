import torch

def calculate_covariance_matrix(vectors) -> torch.Tensor:
    """
    Calculate the covariance matrix for given feature vectors using PyTorch.
    Input: 2D array-like of shape (n_features, n_observations).
    Returns a tensor of shape (n_features, n_features).
    """
    v_t = torch.as_tensor(vectors, dtype=torch.float)
    # Your implementation here
    pass
    v_t_mean = torch.mean(v_t, axis = 1)
    v_t_mean = v_t_mean.unsqueeze(-1)
    N = v_t.shape[1]
    cov = (v_t - v_t_mean) @ (v_t - v_t_mean).T / (N - 1)
    return cov