import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X, dtype=float)

    m, n = X.shape

    mean = []
    for j in range(n):
        temp = 0
        for i in range(m):
            temp += X[i][j]
        mean.append(temp / m)

    cov = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            temp = 0
            for k in range(m):
                temp += (X[k][i] - mean[i]) * (X[k][j] - mean[j])
            cov[i][j] = temp / (m-1)
            
    return cov
    pass