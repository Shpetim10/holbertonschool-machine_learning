#!/usr/bin/env python3
"""K-means clustering with scikit-learn"""
import sklearn.cluster


def kmeans(X, k):
    """Perform K-means on a dataset.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        k (int): the number of clusters.

    Returns:
        tuple: (C, clss)
            C (numpy.ndarray of shape (k, d)): the centroid mean of each
                cluster.
            clss (numpy.ndarray of shape (n,)): the index of the cluster
                in C that each data point belongs to.
    """
    model = sklearn.cluster.KMeans(n_clusters=k).fit(X)
    return model.cluster_centers_, model.labels_
