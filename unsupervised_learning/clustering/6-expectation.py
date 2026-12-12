#!/usr/bin/env python3
"""Expectation step of the EM algorithm for a Gaussian Mixture Model"""
import numpy as np
pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Calculate the expectation step of the EM algorithm for a GMM.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        pi (numpy.ndarray of shape (k,)): the prior of each cluster.
        m (numpy.ndarray of shape (k, d)): the mean of each cluster.
        S (numpy.ndarray of shape (k, d, d)): the covariance matrix of
            each cluster.

    Returns:
        tuple: (g, l), or (None, None) on failure.
            g (numpy.ndarray of shape (k, n)): the posterior probability
                of each data point belonging to each cluster.
            l (float): the total log likelihood.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    n, d = X.shape
    if not isinstance(pi, np.ndarray) or pi.ndim != 1:
        return None, None
    k = pi.shape[0]
    if not isinstance(m, np.ndarray) or m.shape != (k, d):
        return None, None
    if not isinstance(S, np.ndarray) or S.shape != (k, d, d):
        return None, None
    if not np.isclose(np.sum(pi), 1):
        return None, None

    weighted = np.zeros((k, n))
    for i in range(k):
        P = pdf(X, m[i], S[i])
        if P is None:
            return None, None
        weighted[i] = pi[i] * P

    total = np.sum(weighted, axis=0)
    g = weighted / total
    log_likelihood = np.sum(np.log(total))

    return g, log_likelihood
