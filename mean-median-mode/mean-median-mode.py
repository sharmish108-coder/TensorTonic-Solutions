from collections import Counter
import statistics
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    MEAN = float(np.mean(x))
    MEDIAN = float(np.median(x))

    counts = Counter(x)
    max_counts = max(counts.values())
    MODE = min(k for k, v in counts.items() if v==max_counts)

    return {
        "mean" : MEAN,
        "median" : MEDIAN,
        "mode" : MODE
    }
    pass