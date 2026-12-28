import numpy as np
from itertools import chain

def create_array(data: list) -> np.ndarray:
    rows, cols = len(data), len(data[0])
    return np.fromiter(
        chain.from_iterable(data),
        dtype=np.float64,
        count=rows * cols
    ).reshape(rows, cols)