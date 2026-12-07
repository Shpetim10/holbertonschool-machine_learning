#!/usr/bin/env python3
"""Standardize features to zero mean and unit variance"""
from sklearn import preprocessing


def Standardize(X):
    """Scale every feature (column) of X to mean 0 and standard deviation 1.

    Each value becomes (x - mean) / std, computed per column. Distance-based
    methods such as PCA, K-Means and agglomerative clustering need this, so
    that a feature with a large range does not outweigh the others.

    The standard deviation is the population one (divides by n, not n - 1).
    A constant column has a standard deviation of 0: it is left unscaled and
    becomes a column of zeros.

    Args:
        X (array-like of shape (n_samples, n_features)): the data to scale.

    Returns:
        numpy.ndarray of shape (n_samples, n_features): the standardized
            data, as floats.
    """
    scaler = preprocessing.StandardScaler()
    return scaler.fit_transform(X)
