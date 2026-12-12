#!/usr/bin/env python3
"""Maximization step of the EM algorithm for a Gaussian Mixture Model"""
import numpy as np


def maximization(X, g):
    """Calculate the maximization step of the EM algorithm for a GMM.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        g (numpy.ndarray of shape (k, n)): the posterior probability of
            each data point belonging to each cluster.

    Returns:
        tuple: (pi, m, S), or (None, None, None) on failure.
            pi (numpy.ndarray of shape (k,)): the updated prior of each
                cluster.
            m (numpy.ndarray of shape (k, d)): the updated mean of each
                cluster.
            S (numpy.ndarray of shape (k, d, d)): the updated covariance
                matrix of each cluster.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    n, d = X.shape
    if not isinstance(g, np.ndarray) or g.ndim != 2 or g.shape[1] != n:
        return None, None, None
    if not np.allclose(np.sum(g, axis=0), 1):
        return None, None, None
    k = g.shape[0]

    weights = np.sum(g, axis=1)
    pi = weights / n
    m = (g @ X) / weights[:, np.newaxis]

    S = np.zeros((k, d, d))
    for i in range(k):
        diff = X - m[i]
        S[i] = (g[i] * diff.T) @ diff / weights[i]

    return pi, m, S
