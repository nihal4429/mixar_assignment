import numpy as np

def mse(a, b):
    return np.mean((a - b) ** 2, axis=0)

def mae(a, b):
    return np.mean(np.abs(a - b), axis=0)
