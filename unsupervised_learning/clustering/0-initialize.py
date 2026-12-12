#!/usr/bin/env python3
"""Initialize the cluster centroids for K-means"""
import numpy as np


def initialize(X, k):
    """Pick k random centroids inside the bounding box of X.

    Each coordinate of each centroid is drawn at random, every value
    equally likely, between the minimum and maximum of X along that
    dimension, so every centroid lies within the range covered by the
    data.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset to cluster, where n
            is the number of data points and d the number of dimensions.
        k (int): the number of clusters, a positive integer.

    Returns:
        numpy.ndarray of shape (k, d): the initialized centroid of each
            cluster, or None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.shape[0] == 0:
        return None
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None

    low = np.min(X, axis=0)
    high = np.max(X, axis=0)
    return np.random.uniform(low, high, size=(k, X.shape[1]))
