import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = np.mean(np.array(matrix),0 if mode == 'column' else 1)    
    return means