import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    # Your code here
    N = len(seqs)

    if max_len is None:
        L = max((len(seq) for seq in seqs), default = 0)
    else:
        L = max_len

    result = np.full((N, L), pad_value)
    
    for i, seq in enumerate(seqs):
        seq = seq[:L]
        result[i, :len(seq)] = seq

    return result
    pass