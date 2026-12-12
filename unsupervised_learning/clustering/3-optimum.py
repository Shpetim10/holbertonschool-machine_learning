#!/usr/bin/env python3
"""Test for the optimum number of K-means clusters by variance"""
import numpy as np
kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """Run K-means for every cluster count from kmin to kmax.

    For each cluster count k, K-means is run on X and the total
    intra-cluster variance of the result is compared with that of kmin
    clusters. Plotting these differences against k shows where adding
    more clusters stops reducing the variance much (the elbow).

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset, where n is the
            number of data points and d the number of dimensions.
        kmin (int): the smallest number of clusters to check, inclusive.
        kmax (int): the largest number of clusters to check, inclusive.
            Defaults to n, the number of data points.
        iterations (int): the maximum number of K-means iterations.

    Returns:
        tuple: (results, d_vars), or (None, None) on failure.
            results (list): the (C, clss) output of K-means for each
                cluster count, from kmin to kmax.
            d_vars (list): for each cluster count, the variance with
                kmin clusters minus the variance with that count.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.shape[0] == 0:
        return None, None
    if kmax is None:
        kmax = X.shape[0]
    for value in (kmin, kmax, iterations):
        if not isinstance(value, int) or isinstance(value, bool):
            return None, None
        if value <= 0:
            return None, None
    if kmax <= kmin or kmax > X.shape[0]:
        return None, None

    results = []
    d_vars = []
    for k in range(kmin, kmax + 1):
        C, clss = kmeans(X, k, iterations)
        if C is None:
            return None, None
        var = variance(X, C)
        if k == kmin:
            base = var
        results.append((C, clss))
        d_vars.append(base - var)

    return results, d_vars
