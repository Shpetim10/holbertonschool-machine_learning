#!/usr/bin/env python3
"""Initialize the variables of a Gaussian Mixture Model"""
import numpy as np
kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Set the starting priors, means and covariances of a GMM.

    Every cluster starts with the same prior, 1 / k. The means start at
    the centroids K-means finds on X, and every covariance matrix starts
    as the d x d identity matrix.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset, where n is the
            number of data points and d the number of dimensions.
        k (int): the number of clusters, a positive integer.

    Returns:
        tuple: (pi, m, S), or (None, None, None) on failure.
            pi (numpy.ndarray of shape (k,)): the prior of each cluster.
            m (numpy.ndarray of shape (k, d)): the mean of each cluster.
            S (numpy.ndarray of shape (k, d, d)): the covariance matrix
                of each cluster.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.shape[0] == 0:
        return None, None, None
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        return None, None, None

    m, _ = kmeans(X, k)
    if m is None:
        return None, None, None
    d = X.shape[1]
    pi = np.full((k,), 1 / k)
    S = np.tile(np.identity(d), (k, 1, 1))
    return pi, m, S
