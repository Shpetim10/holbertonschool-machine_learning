#!/usr/bin/env python3
"""Calculate the total intra-cluster variance of a dataset"""
import numpy as np


def variance(X, C):
    """Sum the squared distances from each point to its nearest centroid.

    Every point belongs to the cluster of its closest centroid, so the
    total intra-cluster variance is the sum over all points of the squared
    distance to that centroid. Lower values mean tighter clusters.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset, where n is the
            number of data points and d the number of dimensions.
        C (numpy.ndarray of shape (k, d)): the centroid of each cluster.

    Returns:
        float: the total variance, or None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.shape[0] == 0:
        return None
    if not isinstance(C, np.ndarray) or C.ndim != 2 or C.shape[0] == 0:
        return None
    if X.shape[1] != C.shape[1]:
        return None

    sq_dist = np.sum((X[:, np.newaxis] - C) ** 2, axis=2)
    return np.sum(np.min(sq_dist, axis=1))
