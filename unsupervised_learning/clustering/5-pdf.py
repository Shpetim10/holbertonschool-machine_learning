#!/usr/bin/env python3
"""Probability density function of a Gaussian distribution"""
import numpy as np


def pdf(X, m, S):
    """Calculate the PDF of a multivariate Gaussian distribution.

    Args:
        X (numpy.ndarray of shape (n, d)): the data points whose PDF
            should be evaluated.
        m (numpy.ndarray of shape (d,)): the mean of the distribution.
        S (numpy.ndarray of shape (d, d)): the covariance of the
            distribution.

    Returns:
        numpy.ndarray of shape (n,): the PDF value of each data point,
            each at least 1e-300, or None on failure.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    d = X.shape[1]
    if not isinstance(m, np.ndarray) or m.shape != (d,):
        return None
    if not isinstance(S, np.ndarray) or S.shape != (d, d):
        return None

    try:
        S_inv = np.linalg.inv(S)
        det = np.linalg.det(S)
    except np.linalg.LinAlgError:
        return None
    if det <= 0:
        return None

    diff = X - m
    mahalanobis = np.sum((diff @ S_inv) * diff, axis=1)
    norm = np.sqrt(((2 * np.pi) ** d) * det)
    P = np.exp(-0.5 * mahalanobis) / norm

    return np.maximum(P, 1e-300)
