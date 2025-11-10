import numpy as np

def minmax_normalize(vertices):
    v_min = vertices.min(axis=0)
    v_max = vertices.max(axis=0)
    denom = v_max - v_min
    # avoid division by zero
    denom[denom == 0] = 1.0
    normalized = (vertices - v_min) / denom
    return normalized, v_min, v_max

def minmax_denormalize(norm_vertices, v_min, v_max):
    return norm_vertices * (v_max - v_min) + v_min

def unitsphere_normalize(vertices):
    # center at mean and scale so max distance from origin is 1
    centroid = vertices.mean(axis=0)
    centered = vertices - centroid
    max_dist = np.linalg.norm(centered, axis=1).max()
    if max_dist == 0:
        max_dist = 1.0
    normalized = centered / max_dist
    return normalized, centroid, max_dist

def unitsphere_denormalize(norm_vertices, centroid, max_dist):
    return norm_vertices * max_dist + centroid
