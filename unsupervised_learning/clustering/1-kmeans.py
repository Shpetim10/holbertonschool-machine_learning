#!/usr/bin/env python3
"""Perform K-means clustering on a dataset"""
import numpy as np


def kmeans(X, k, iterations=1000):
    """Group the points of X into k clusters with K-means.

    The centroids start at random positions inside the bounding box of
    X, with every position equally likely. Each iteration assigns every
    point to its nearest centroid, then moves each centroid to the mean
    of its points. A centroid left with no points is redrawn at random.
    The loop stops early once an iteration leaves the centroids
    unchanged.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset, where n is the
            number of data points and d the number of dimensions.
        k (int): the number of clusters, a positive integer.
        iterations (int): the maximum number of iterations, a positive
            integer.

    Returns:
        tuple: (C, clss), or (None, None) on failure.
            C (numpy.ndarray of shape (k, d)): the centroid of each
                cluster.
            clss (numpy.ndarray of shape (n,)): the index in C of the
                cluster each data point belongs to.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.shape[0] == 0:
        return None, None
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None, None
    if (not isinstance(iterations, int) or isinstance(iterations, bool)
            or iterations <= 0):
        return None, None

    d = X.shape[1]
    low = np.min(X, axis=0)
    high = np.max(X, axis=0)
    C = np.random.uniform(low, high, size=(k, d))

    for _ in range(iterations):
        prev = C.copy()
        dist = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
        clss = np.argmin(dist, axis=1)
        for j in range(k):
            members = X[clss == j]
            if members.shape[0] == 0:
                C[j] = np.random.uniform(low, high, size=d)
            else:
                C[j] = members.mean(axis=0)
        if np.array_equal(C, prev):
            break

    dist = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
    clss = np.argmin(dist, axis=1)
    return C, clss
