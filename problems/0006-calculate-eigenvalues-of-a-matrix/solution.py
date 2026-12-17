import torch

def calculate_eigenvalues(matrix: torch.Tensor) -> torch.Tensor:
    """
    Compute eigenvalues of a 2x2 matrix using PyTorch.
    Input: 2x2 tensor; Output: 1-D tensor with the two eigenvalues in descending order (highest to lowest).
    """
    # Your implementation here
    pass
    a, b, c = 1, -(matrix[0,0] + matrix[1,1]), (matrix[0,0] * matrix[1,1] - matrix[0,1] * matrix[1,0])
    lambda_1 = (-b + torch.sqrt( torch.pow(b,2) - 4 * a * c)) / (2 * a)
    lambda_2 = (-b - torch.sqrt( torch.pow(b,2) - 4 * a * c)) / (2 * a)
    res = torch.tensor([lambda_1, lambda_2])
    return res
    
