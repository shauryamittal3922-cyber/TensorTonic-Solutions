import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    n = len(A)

    if n == 1:
        return None if abs(A[0][0]) < 1e-12 else np.array([[1.0 / A[0][0]]])
    def minor(mat, r, c):
        return [row[:c] + row[c+1 : ] for i, row in enumerate(mat) if i != r]

    def det(mat):
        m = len(mat)
        if m == 1:
            return mat[0][0]
        if m == 2:
            return mat[0][0]*mat[1][1] - mat[1][0]*mat[0][1]
        return sum(((-1)**c) * mat[0][c] * det(minor(mat, 0, c)) for c in range(m))

    d = float(det(A))

    if d == 0 or abs(d) < 1e-12:
        return None
    
    cofactor = [
        [((-1) ** (r+c)) * det(minor(A, r, c)) / d for c in range(n)]
        for r in range(n)
    ]

    return np.array(cofactor, dtype=float).T