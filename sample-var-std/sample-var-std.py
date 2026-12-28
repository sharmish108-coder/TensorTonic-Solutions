import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    m = np.asarray(x, dtype=float)
    VAR = float(np.var(m, ddof=1))
    STD_VAR = float(np.std(m, ddof=1))

    return{
        "variance" : VAR,
        "standard_deviation" : STD_VAR,
    }
    pass