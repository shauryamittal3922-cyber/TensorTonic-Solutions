import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    e = 0.0
    for a, b in zip(x, p):
        e += a*b
    return e
    pass