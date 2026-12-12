#!/usr/bin/env python3
"""Agglomerative clustering with Ward linkage"""
import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """Perform agglomerative clustering on a dataset with Ward linkage.

    The dendrogram of the clustering is displayed, with each cluster
    drawn in a different color.

    Args:
        X (numpy.ndarray of shape (n, d)): the dataset.
        dist (float): the maximum cophenetic distance for all clusters.

    Returns:
        numpy.ndarray of shape (n,): the cluster index of each data point.
    """
    linkage = scipy.cluster.hierarchy.linkage(X, method='ward')
    clss = scipy.cluster.hierarchy.fcluster(linkage, t=dist,
                                            criterion='distance')
    scipy.cluster.hierarchy.dendrogram(linkage, color_threshold=dist)
    plt.show()
    return clss
