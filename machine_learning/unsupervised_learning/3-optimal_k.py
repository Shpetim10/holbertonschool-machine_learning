#!/usr/bin/env python3
"""Evaluate K-Means for several numbers of clusters"""
from sklearn import metrics
K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Fit K-Means for every k from 2 to max_clusters and score each fit.

    Two measures help pick the number of clusters:
    - the inertia is the sum of squared distances from each sample to its
      centroid. It always decreases as k grows, so look for the "elbow"
      where adding a cluster stops helping much.
    - the silhouette score, between -1 and 1, compares how close each
      sample is to its own cluster with how close it is to the nearest
      other cluster. Higher is better. It needs at least 2 clusters, which
      is why k starts at 2.

    Args:
        X (numpy.ndarray of shape (n_samples, n_features)): the data,
            ideally standardized.
        max_clusters (int): the largest k to evaluate (>= 2). It must be
            smaller than n_samples for the silhouette score.
        random_state (int): seed for reproducibility.

    Returns:
        tuple of three lists, in the same order:
            list[int]: the evaluated numbers of clusters, 2 to max_clusters.
            list[float]: the inertia of each fit.
            list[float]: the silhouette score of each fit.
    """
    ks = list(range(2, max_clusters + 1))
    inertias = []
    silhouettes = []
    for k in ks:
        model = K_Means(X, n_clusters=k, random_state=random_state)
        inertias.append(float(model.inertia_))
        silhouettes.append(float(metrics.silhouette_score(X,
                                                          model.labels_)))
    return ks, inertias, silhouettes
