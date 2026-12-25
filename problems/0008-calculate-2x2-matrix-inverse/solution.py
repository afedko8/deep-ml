import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    g = np.array(matrix)
    b = np.linalg.det(g)
    if b == 0: return None
    r = np.linalg.inv(g)
    return r.tolist()    
    pass