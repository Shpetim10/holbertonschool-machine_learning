#!/usr/bin/env python3
"""Best number of GMM clusters by the Bayesian Information Criterion"""
import numpy as np
expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Find the best number of clusters for a GMM using the BIC.

    A GMM is fitted with expectation maximization for every cluster
    count from kmin to kmax, and the BIC of each fit is computed as
    p * ln(n) - 2 * l, where p is the number of parameters of the model,
    n the number of data points and l the log likelihood. The best
    cluster count is the one with the lowest BIC.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        kmin (int): the smallest number of clusters to check, inclusive.
        kmax (int): the largest number of clusters to check, inclusive.
            Defaults to n, the number of data points.
        iterations (int): the maximum number of EM iterations.
        tol (float): the tolerance of the EM algorithm.
        verbose (bool): whether the EM algorithm prints its progress.

    Returns:
        tuple: (best_k, best_result, l, b), or (None, None, None, None)
            on failure.
            best_k (int): the cluster count with the lowest BIC.
            best_result (tuple): (pi, m, S) of the model with best_k
                clusters.
            l (numpy.ndarray of shape (kmax - kmin + 1,)): the log
                likelihood for each cluster count tested.
            b (numpy.ndarray of shape (kmax - kmin + 1,)): the BIC for
                each cluster count tested.
    """
    failure = (None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return failure
    n, d = X.shape
    if kmax is None:
        kmax = n
    if not isinstance(kmin, int) or not isinstance(kmax, int):
        return failure
    if kmin <= 0 or kmax > n or kmin >= kmax:
        return failure
    if not isinstance(iterations, int) or iterations <= 0:
        return failure
    if not isinstance(tol, (int, float)) or tol < 0:
        return failure
    if not isinstance(verbose, bool):
        return failure

    log_likelihoods = []
    bics = []
    best_k = None
    best_result = None
    for k in range(kmin, kmax + 1):
        pi, m, S, _, log_likelihood = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None:
            return failure
        p = (k - 1) + k * d + k * d * (d + 1) // 2
        bic = p * np.log(n) - 2 * log_likelihood
        if best_k is None or bic < min(bics):
            best_k = k
            best_result = (pi, m, S)
        log_likelihoods.append(log_likelihood)
        bics.append(bic)

    return best_k, best_result, np.array(log_likelihoods), np.array(bics)
