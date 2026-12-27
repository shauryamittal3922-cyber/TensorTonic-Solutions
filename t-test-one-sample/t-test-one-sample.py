import numpy as np
import math

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    n = len(x)

    mean = math.fsum(x) / n

    ss = math.fsum((a-mean)**2 for a in x)
    sd = math.sqrt(ss / (n-1))
    if sd == 0:
        if mean == mu0:
            return 0.0
        return float('inf') if mean > mu0 else float('-inf')
        
    return (mean - mu0) * math.sqrt(n) / sd