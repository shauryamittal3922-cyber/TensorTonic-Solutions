from collections import Counter
import statistics
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.asarray(x, dtype = float)

    return{"mean": float(np.mean(x)), "median": float(np.median(x)), "mode": float(statistics.mode(x))}
    pass