#!/usr/bin/env python3
"""Group a dataset into k clusters with K-Means"""
from sklearn import cluster


def K_Means(X, n_clusters, random_state):
    """Fit a K-Means model that splits X into n_clusters clusters.

    K-Means places n_clusters centroids, assigns every sample to its
    nearest centroid, moves each centroid to the mean of its samples, and
    repeats until the assignments stop changing. It minimizes the inertia,
    the sum of squared distances from each sample to its centroid. X should
    be standardized first, otherwise features with large units dominate
    the distances.

    Args:
        X (array-like of shape (n_samples, n_features)): the data to
            cluster.
        n_clusters (int): number of clusters to form (at most n_samples).
        random_state (int): seed for the initial centroids, so the same
            seed gives the same clusters.

    Returns:
        sklearn.cluster.KMeans: the fitted model. Its labels_ attribute
            holds the cluster of each sample, cluster_centers_ the
            centroids and inertia_ the final inertia.
    """
    kmeans = cluster.KMeans(n_clusters=n_clusters, random_state=random_state)
    return kmeans.fit(X)
