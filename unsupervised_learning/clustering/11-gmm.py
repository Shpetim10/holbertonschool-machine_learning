#!/usr/bin/env python3
"""Gaussian Mixture Model with scikit-learn"""
import sklearn.mixture


def gmm(X, k):
    """Calculate a GMM from a dataset.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        k (int): the number of clusters.

    Returns:
        tuple: (pi, m, S, clss, bic)
            pi (numpy.ndarray of shape (k,)): the cluster priors.
            m (numpy.ndarray of shape (k, d)): the centroid means.
            S (numpy.ndarray of shape (k, d, d)): the covariance
                matrices.
            clss (numpy.ndarray of shape (n,)): the cluster index of
                each data point.
            bic (float): the BIC value of the model.
    """
    model = sklearn.mixture.GaussianMixture(n_components=k).fit(X)
    pi = model.weights_
    m = model.means_
    S = model.covariances_
    clss = model.predict(X)
    bic = model.bic(X)
    return pi, m, S, clss, bic
