import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    m = 0.0
    for k in x:
        m += k
    m = m / len(x)
    
    var = 0.0
    for k in x:
        var += (k - m)**2
    var = var / (len(x) - 1)
    sd = math.sqrt(var)
    return {"variance": var, "standard_deviation": sd}
    pass