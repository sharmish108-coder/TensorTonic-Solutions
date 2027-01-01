import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    X = np.array(x)
    P = np.array(p, dtype=float)
    
    return {
        "pmf": np.where(X == 1, P, 1.0 - P),
        "mean": p,
        "variance": P*(1.0-P),
    }
    pass