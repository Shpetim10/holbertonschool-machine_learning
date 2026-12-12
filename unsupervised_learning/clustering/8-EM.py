#!/usr/bin/env python3
"""Expectation maximization for a Gaussian Mixture Model"""
import numpy as np
initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5,
                             verbose=False):
    """Fit a GMM to a dataset with the expectation maximization algorithm.

    The algorithm alternates maximization and expectation steps until the
    log likelihood changes by at most tol, or until it has run the
    maximum number of iterations.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        k (int): the number of clusters.
        iterations (int): the maximum number of iterations.
        tol (float): the largest change in log likelihood between two
            iterations at which the algorithm stops early.
        verbose (bool): whether to print the log likelihood every 10
            iterations and after the last one.

    Returns:
        tuple: (pi, m, S, g, l), or (None, None, None, None, None) on
            failure.
            pi (numpy.ndarray of shape (k,)): the prior of each cluster.
            m (numpy.ndarray of shape (k, d)): the mean of each cluster.
            S (numpy.ndarray of shape (k, d, d)): the covariance matrix
                of each cluster.
            g (numpy.ndarray of shape (k, n)): the posterior probability
                of each data point belonging to each cluster.
            l (float): the log likelihood of the model.
    """
    failure = (None, None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return failure
    if not isinstance(k, int) or k <= 0 or k > X.shape[0]:
        return failure
    if not isinstance(iterations, int) or iterations <= 0:
        return failure
    if not isinstance(tol, (int, float)) or tol < 0:
        return failure
    if not isinstance(verbose, bool):
        return failure

    pi, m, S = initialize(X, k)
    if pi is None:
        return failure
    g, log_likelihood = expectation(X, pi, m, S)
    if g is None:
        return failure

    done = 0
    for i in range(iterations):
        if verbose and i % 10 == 0:
            print('Log Likelihood after {} iterations: {}'.format(
                i, round(log_likelihood, 5)))
        pi, m, S = maximization(X, g)
        if pi is None:
            return failure
        previous = log_likelihood
        g, log_likelihood = expectation(X, pi, m, S)
        if g is None:
            return failure
        done = i + 1
        if abs(log_likelihood - previous) <= tol:
            break

    if verbose:
        print('Log Likelihood after {} iterations: {}'.format(
            done, round(log_likelihood, 5)))

    return pi, m, S, g, log_likelihood
