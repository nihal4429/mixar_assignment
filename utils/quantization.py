import numpy as np

def quantize(norm_vertices, n_bins=1024):
    # Expect norm_vertices in [0,1] for minmax; for unit sphere we map [-1,1] -> [0,1] first
    q = np.floor(norm_vertices * (n_bins - 1)).astype(int)
    q = np.clip(q, 0, n_bins - 1)
    return q

def dequantize(q_vertices, n_bins=1024):
    return q_vertices.astype(float) / (n_bins - 1)

def map_unitsphere_to_01(norm_vertices):
    # norm_vertices in [-1,1] -> map to [0,1]
    return (norm_vertices + 1.0) / 2.0

def map_01_to_unitsphere(mapped):
    return mapped * 2.0 - 1.0
