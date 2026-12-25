import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    def comp_pmf(n: int, p: float, k: int):
        return p**k * (1-p)**(n-k) * math.comb(n, k)

    pmf = comp_pmf(n, p, k)

    cdf = 0
    for i in range(k+1):
        cdf += comp_pmf(n, p, i)

    return {"pmf": pmf, "cdf": cdf}
    pass