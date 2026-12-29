import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    X = np.asarray(x, dtype=float)
    P = np.asarray(p, dtype=float)
    
    sum = 0
    for i in range(X.size):
        sum += (X[i]*P[i])

    return sum
    pass