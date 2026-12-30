import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    region = np.random.default_rng(seed)
    ori_mean = np.mean(x)

    sample_mean = []
    for i in range(n_bootstrap):
        sample = region.choice(x, size = x.shape, replace = True)
        mean = np.mean(sample)
        sample_mean.append(mean)

    sample_mean.sort()
    lower_percentile = ((1 - ci) / 2) * 100
    higher_percentile = ((1 + ci) / 2) * 100

    lower_bound = np.percentile(sample_mean, lower_percentile)
    higher_bound = np.percentile(sample_mean, higher_percentile)

    return {"bootstrap_mean": np.mean(np.asarray(sample_mean)), "lower": lower_bound, "upper": higher_bound}